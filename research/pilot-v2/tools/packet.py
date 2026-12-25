"""Create an optional secondary review packet stripped of previous ratings."""
import csv
from pathlib import Path
import sys

PILOT = Path(__file__).resolve().parents[2] / "pilot/data"
EXTRA = [
    ("P06.1", "Baseline blood-cell response", "Later symptoms among infected volunteers",
     "P06-H1; P06-H2"),
    ("P06.2", "Baseline blood-cell response", "Naturally occurring symptomatic infection",
     "P06-H2; P06-P1; P06-P2; P06-P3"),
    ("P06.3", "Blood score at presentation", "Later severity in hospitalized influenza",
     "P06-C1; P06-C2; P06-P3"),
]


def read(name):
    with (PILOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def proposals():
    return [(row["Entry"] + "." + row["Link"], row["Host measurement"],
             row["Clinical event"], row["Records"]) for row in read("links.csv")] + EXTRA


def main():
    dest = Path(sys.argv[1])
    dest.mkdir(exist_ok=False, parents=True)
    with (dest / "proposals.csv").open("w", newline="", encoding="utf-8") as f:
        csv.writer(f).writerows([("proposal", "measurement", "event", "pointers")] + proposals())
    fields = ("obs_id", "study_family", "citation", "pmid", "registry_id", "doi", "access",
              "locator", "population", "n", "comparator", "timing", "measurement_or_case_definition",
              "result", "uncertainty")
    with (dest / "excerpts.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(read("observations.csv") + read("supplement/P06.observations.csv"))
    # The source amendments are evidence. Drop the previous disposition and rating.
    with (dest / "updates.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=("obs_id", "url", "access", "locator", "finding"),
                                extrasaction="ignore")
        writer.writeheader()
        writer.writerows(read("source_updates.csv"))


if __name__ == "__main__":
    main()
