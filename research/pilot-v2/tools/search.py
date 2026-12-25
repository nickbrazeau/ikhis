"""Optionally repeat the bounded PubMed search into a fresh location.

Pass a path to the ncbi-entrez-skill helper. Never replace the frozen hit list.
"""
import argparse
import csv
from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys
import time

ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("helper", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("Use a new destination for a repeat search")
    searches = []
    with (ROOT / "protocol/search.tsv").open(encoding="utf-8", newline="") as f:
        for query in csv.DictReader(f, delimiter="\t"):
            params = dict(db="pubmed", term=query["query"], sort="relevance", retmax=10,
                          retmode="json", datetype="pdat", mindate="1800/01/01",
                          maxdate="2026/12/24")
            payload = dict(endpoint="esearch", params=params, record_path="esearchresult",
                           max_items=20, max_depth=5, timeout_sec=45)
            for attempt in range(3):
                time.sleep(0.5 + attempt * 2)
                proc = subprocess.run([sys.executable, str(args.helper)],
                                      input=json.dumps(payload), text=True, capture_output=True)
                result = json.loads(proc.stdout)
                if result.get("ok") and "idlist" in result.get("summary", {}):
                    break
            else:
                raise SystemExit(f"Failed to retrieve {query['entry']}. Check Entrez connectivity.")
            hits = result["summary"]
            item = dict(entry=query["entry"], retrieved_utc=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                        params=params, total=int(hits["count"]), screened_ids=hits["idlist"],
                        messages=hits.get("warninglist", {}), errors=hits.get("errorlist", {}))
            print(query["entry"], item["total"], hits["idlist"], item["messages"], item["errors"], flush=True)
            searches.append(item)
    with args.output.open("x", encoding="utf-8") as f:
        json.dump(searches, f, indent=2)
        f.write("\n")


if __name__ == "__main__":
    main()
