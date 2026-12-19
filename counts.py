"""Derive the feasible marker-selection count tables for conjecture 290."""
import csv
import json
from collections import Counter
from itertools import product
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
RESULTS = ROOT / "results"


def check(ok, message):
    if not ok:
        raise ValueError(message)


def load_counts():
    info = json.loads((DATA / "counts.json").read_text(encoding="utf-8"))
    check(info["case"] == 290 and info["groups"] == list("ABCDU"), "Unexpected model")
    totals, lower = info["totals"], info["outside_floor"]
    check(len(totals) == len(lower) == 5, "Need five groups")
    check(all(type(x) is int and x >= 0 for x in totals + lower), "Invalid counts")
    check(sum(totals) == info["total"], "Margins do not sum to the cohort size")
    check(all(l <= t for l, t in zip(lower, totals)), "Invalid lower bounds")
    check(0 <= info["overlap"] <= min(info["discovery"], info["total"]), "Invalid overlap")
    return info


def tables(info, *, use_floor=True):
    floors = info["outside_floor"] if use_floor else [0] * 5
    n = info["overlap"]
    limits = [min(n, total - floor) for total, floor in zip(info["totals"], floors)]
    for abcd in product(*(range(cap + 1) for cap in limits[:4])):
        u = n - sum(abcd)
        if 0 <= u <= limits[-1]:
            yield (*abcd, u)


def dump_csv(path, header, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows(rows)


def write_counts(out):
    info = load_counts()
    rows = list(tables(info))
    free = list(tables(info, use_floor=False))
    fourth = info["totals"][3]
    cap = tuple(t - f for t, f in zip(info["totals"], info["outside_floor"]))
    dump_csv(out / "tables.csv", ["id", *info["groups"], "D_outside"],
             ((i, *x, fourth - x[3]) for i, x in enumerate(rows)))
    sets = [
        ("base", rows),
        ("ABC outside exact", [x for x in rows if x[:3] == cap[:3]]),
        ("U overlap zero", [x for x in rows if x[-1] == 0]),
        ("D overlap positive", [x for x in rows if x[3] > 0]),
        ("drop ABC floors", free),
        ("drop ABC floors and U overlap zero", [x for x in free if x[-1] == 0]),
    ]

    def by_fourth(cases):
        counter = Counter(fourth - x[3] for x in cases)
        return (len(cases), *(counter[i] for i in range(fourth + 1)))

    fields = ["tables"] + [f"D_outside_{n}" for n in range(fourth + 1)]
    dump_csv(out / "assumptions.csv", ["model", *fields],
             ((name, *by_fourth(cases)) for name, cases in sets))
    dump_csv(out / "unassigned.csv", ["U_overlap", *fields],
             ((u, *by_fourth([x for x in rows if x[-1] == u])) for u in range(info["overlap"]+1)))
    return rows
