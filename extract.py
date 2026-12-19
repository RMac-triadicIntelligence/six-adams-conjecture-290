"""Optional conversion from the original compressed lab log to team first visits.

Readers can skip this step. The public CSV is sufficient for the analysis.
The source log stays private. Pass a fresh output path instead of data/first_visits.csv.
"""
import argparse
import csv
import gzip
import hashlib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from counts import check, load_counts, tables

DIGEST = "b4316c6d16f76229f2b90ff7debd39bbf53220e98f7cd59c8fe37c94b4a7c641"
START = (3, 2, 2, 2, 2)


def extract(log, output):
    with log.open("rb") as f:
        check(hashlib.file_digest(f, "sha256").hexdigest() == DIGEST, "Unexpected input log")
    states = list(tables(load_counts()))
    lookup = {b",".join(str(x).encode() for x in tup): i for i, tup in enumerate(states)}
    start = states.index(START)
    records = {}
    previous = None
    count = 0
    with gzip.open(log, "rb") as source:
        header = next(source).decode().strip().split(",")
        check(header[:4] == ["suite", "history", "arm", "tick"], "Unexpected trial columns")
        check(header[14:20] == ["x0", "x1", "x2", "x3", "x4", "target"], "Unexpected counts")
        check(header[23:25] == ["global_new", "coverage"], "Unexpected output columns")
        for line in source:
            count += 1
            v = line.split(b",", 25)
            key = v[0], v[1], v[2]
            if key != previous:
                check(key not in records, "Noncontiguous trial")
                times = [-1] * len(states)
                times[start] = 0
                records[key] = times
                tick, coverage = 0, 1
                previous = key
            tick += 1
            check(tick == int(v[3]) and coverage < len(states), "Bad tick")
            i = lookup[b",".join(v[14:19])]
            check(2 - states[i][3] == int(v[19]), "Wrong target")
            is_new = times[i] < 0
            if is_new:
                coverage += 1
                times[i] = tick
            check(int(v[23]) == is_new and int(v[24]) == coverage, "Inconsistent first visit")
    check(len(records) == 1728 and count == 4238435, "Incomplete log")
    check(all(min(x) == 0 for x in records.values()), "Incomplete coverage")
    with output.open("x", encoding="utf-8", newline="") as fout:
        w = csv.writer(fout, lineterminator="\n")
        w.writerow(["suite", "history", "arm", *(f"t{i}" for i in range(len(states)))])
        for key, times in records.items():
            w.writerow([*(v.decode() for v in key), *times])
    print(f"Checked {count:,} proposals across {len(records):,} trials")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("log", type=Path)
    ap.add_argument("output", type=Path)
    args = ap.parse_args()
    extract(args.log, args.output)
