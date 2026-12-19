"""Rebuild the arithmetic, rescore the search and verify this public snapshot."""
import argparse
import csv
import hashlib
import sys
import tempfile
from itertools import combinations
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from counts import ROOT, RESULTS, check, load_counts, tables, write_counts
from search_audit import write_search
from chart import write_chart
from check_replay import check_replay


def brute(info, use_floor):
    """Independently place four bars among eleven identical items."""
    n = info["overlap"]
    margins = info["totals"]
    lower = info["outside_floor"] if use_floor else [0] * 5
    for bars in combinations(range(n + 4), 4):
        edges = (-1, *bars, n + 4)
        row = tuple(b - a - 1 for a, b in zip(edges, edges[1:]))
        if all(total - x >= floor for x, total, floor in zip(row, margins, lower)):
            yield row


def audit(target):
    info = load_counts()
    rows = write_counts(target)
    write_chart(target)
    check(rows == list(brute(info, True)) and len(rows) == 192, "Base enumeration")
    check(list(tables(info, use_floor=False)) == list(brute(info, False)), "Relaxed enumeration")
    for u in range(12):
        values = [2 - d for a, b, c, d, unassigned in rows if unassigned == u]
        check(set(values) == set(range(max(0, u-9), min(2, u)+1)), f"Bound fails for u={u}")
    check(all(sum(row[3] == d for row in rows) == 64 for d in (0, 1, 2)), "Conditional counts")
    print("PASS   192 tables by two methods, all 12 bounds, and relaxed assumptions")
    trials = write_search(target, rows)
    moves = sum(t["first_full"] for arm in trials.values() for t in arm.values())
    check(moves == 4238435, "Trial lengths disagree")
    with (target / "paired.csv").open(encoding="utf-8", newline="") as f:
        contrasts = {(r["metric"], r["comparator"]): r for r in csv.DictReader(f)}
    check(len(contrasts) == 24, "Missing comparisons")
    for metric, wins, ties, losses in (("tables", 93, 7, 92), ("first_full", 164, 0, 28)):
        row = contrasts[metric, "solo"]
        check(tuple(int(row[k]) for k in ("shared_wins", "ties", "shared_losses")) ==
              (wins, ties, losses), "Unexpected matched counts")
    print(f"PASS   1,728 team histories covering {moves:,} proposals, 24 comparisons")


def verify():
    lines = (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines()
    expected_files = set()
    for line in lines:
        digest, name = line.split("  ", 1)
        path = (ROOT / name).resolve()
        check(path.is_relative_to(ROOT) and path.is_file(), f"Missing file {name}")
        check(hashlib.sha256(path.read_bytes()).hexdigest() == digest, f"Hash mismatch {name}")
        expected_files.add(name)
    print(f"PASS   {len(expected_files)} file hashes")
    with tempfile.TemporaryDirectory() as d:
        target = Path(d)
        audit(target)
        names = {p.name for p in target.iterdir()}
        check(names == {p.name for p in RESULTS.iterdir() if p.suffix in (".csv", ".svg")}, "Result list")
        for name in sorted(names):
            check("results/" + name in expected_files, f"Missing checksum {name}")
            check((target / name).read_bytes() == (RESULTS / name).read_bytes(), f"Mismatch {name}")
        print(f"PASS   Reproduced all {len(names)} result files exactly")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", type=Path, help="write results into a new directory")
    args = parser.parse_args()
    if args.write is None:
        verify()
        check_replay()
    else:
        args.write.mkdir(parents=True, exist_ok=False)
        audit(args.write)
