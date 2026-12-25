"""Render the PubMed search records from Europe PMC into the ignored local cache."""
import argparse
import hashlib
import html
import json
from pathlib import Path
import re
import time
import urllib.parse
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
API = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"


def plain(s):
    # Preserve inequalities in text such as P < 0.05 or N > 10.
    stripped = re.sub(r"</?[a-zA-Z][\w:-]*(?:\s[^<>]*)?/?>", " ", s)
    return " ".join(html.unescape(stripped).split())


def fetch(ids):
    query = "SRC:MED AND (" + " OR ".join("EXT_ID:" + x for x in ids) + ")"
    params = dict(query=query, format="json", resultType="core", pageSize=50)
    url = API + "?" + urllib.parse.urlencode(params)
    with urllib.request.urlopen(url, timeout=60) as response:
        found = json.load(response)["resultList"]["result"]
    by_id = {row["id"]: row for row in found}
    for i in ids:
        if i not in by_id:
            print("No Europe PMC record", i)
            continue
        row = by_id[i]
        yield i, "\n".join([i, plain(row["title"]), row.get("pmcid", "-"),
                            row.get("doi", "-"), plain(row.get("abstractText", "(no abstract)"))]) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("destination", type=Path)
    parser.add_argument("--search", type=Path, default=ROOT / "inputs/search.json")
    args = parser.parse_args()
    args.destination.mkdir(exist_ok=True, parents=True)
    ids = list(dict.fromkeys(i for row in json.loads(args.search.read_text()) for i in row["screened_ids"]))
    for start in range(0, len(ids), 10):
        for i, rendered in fetch(ids[start:start+10]):
            path = args.destination / (i + ".txt")
            if path.exists() and path.read_text(encoding="utf-8") != rendered:
                raise SystemExit(f"Record {i} has changed. Select a new folder.")
            path.write_text(rendered, encoding="utf-8")
            print(i, hashlib.sha256(rendered.encode()).hexdigest(), rendered.splitlines()[1], flush=True)
        time.sleep(0.5)


if __name__ == "__main__":
    main()
