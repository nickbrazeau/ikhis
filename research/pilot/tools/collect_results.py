#!/usr/bin/env python3
"""Collect the structured results of the pilot's workflow agents into one JSON file.

    python3 -I collect_results.py WORKFLOWS_DIR OUT_JSON [--replace OLD=NEW ...]

WORKFLOWS_DIR holds one folder per workflow run, each with journal.jsonl and
agent-<id>.jsonl transcripts. Results are grouped by stage (the label prefix:
extract, read, critic, audit, adjudicate, recheck, ...) and keyed by item id.
Runs are read oldest first, so a later result for the same stage and item
replaces an earlier one. The replaced result is kept under "earlier" with its
stage and item. Agents that ended without a result are listed under "stopped"
with the reason found in their transcript. Publish ordinal run labels in journal
order and omit provider request identifiers.

Agents report the files they touched by absolute path. Each --replace OLD=NEW
rewrites one path prefix in the output, so that the file kept in the repository
holds no path of the machine it was made on (for example the repository root
replaced by nothing, to leave repository-relative paths).
"""
import json
import pathlib
import re
import sys


def last_text(path: pathlib.Path) -> str:
    text = ""
    if not path.exists():
        return text
    for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
        try:
            row = json.loads(line)
        except json.JSONDecodeError:
            continue
        msg = row.get("message")
        if row.get("type") == "assistant" and isinstance(msg, dict):
            for part in msg.get("content", []) if isinstance(msg.get("content"), list) else []:
                if part.get("type") == "text":
                    text = part["text"]
    return text


def model_of(run: pathlib.Path, agent: str) -> str:
    meta = run / f"agent-{agent}.meta.json"
    try:
        return json.loads(meta.read_text()).get("model") or "fable (session model)"
    except (OSError, json.JSONDecodeError):
        return "unknown"


def main() -> int:
    root, out = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
    stages: dict[str, dict] = {}
    stopped = []
    earlier = []
    runs = []
    journals = sorted(root.glob("*/journal.jsonl"), key=lambda p: p.stat().st_mtime)
    for journal in journals:
        run = journal.parent
        public_run = f"run-{len(runs) + 1:02d}"
        labels, done = {}, set()
        rows = [json.loads(x) for x in journal.read_text().splitlines() if x.strip()]
        for row in rows:
            if row.get("type") == "started":
                labels[row["key"]] = (row.get("label", ""), row.get("agentId", ""))
        for row in rows:
            if row.get("type") != "result":
                continue
            label, agent = labels.get(row.get("key"), ("", row.get("agentId", "")))
            stage, _, item = label.partition(":")
            value = row.get("result")
            if isinstance(value, str):
                try:
                    value = json.loads(value)
                except json.JSONDecodeError:
                    value = {"text": value}
            if isinstance(value, dict):
                value["_run"] = public_run
                value["_model"] = model_of(run, agent)
            previous = stages.get(stage, {}).get(item)
            if previous is not None:
                earlier.append({"stage": stage, "item": item, "result": previous})
            stages.setdefault(stage, {})[item] = value
            done.add(row.get("key"))
        for key, (label, agent) in labels.items():
            if key in done:
                continue
            text = last_text(run / f"agent-{agent}.jsonl")
            if "safeguards flagged" in text:
                reason = "safeguards"
            elif re.search(r"hit your .{0,20}limit", text):
                reason = "usage limit"
            else:
                reason = "no result (still running, or ended for another reason)"
            stopped.append({
                "label": label, "run": public_run, "reason": reason, "model": model_of(run, agent),
            })
        runs.append(public_run)
    for item in stopped:
        stage, _, name = item["label"].partition(":")
        item["completed_in_a_later_run"] = name in stages.get(stage, {})
    payload = {"runs": runs, "stopped": stopped, "stages": stages, "earlier": earlier}
    text = json.dumps(payload, indent=1, ensure_ascii=False)
    args = sys.argv[3:]
    for i, arg in enumerate(args):
        if arg == "--replace" and i + 1 < len(args) and "=" in args[i + 1]:
            old, new = args[i + 1].split("=", 1)
            if old:
                text = text.replace(old, new)
    json.loads(text)  # still valid JSON after the replacements
    out.write_text(text, encoding="utf-8")
    print("stages:", {k: sorted(v) for k, v in stages.items()})
    print("earlier results kept:", [(e["stage"], e["item"], e["result"].get("_run") if isinstance(e["result"], dict) else "") for e in earlier])
    for s in stopped:
        print("stopped:", s["label"], "|", s["reason"], "|", s["model"], "|", s["run"], "| later completed:", s["completed_in_a_later_run"])
    return 0


if __name__ == "__main__":
    sys.exit(main())
