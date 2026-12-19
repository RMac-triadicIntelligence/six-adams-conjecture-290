"""Recover team search outcomes from archived first-visit times."""
import csv
import random
import statistics as st
from collections import defaultdict
from itertools import product
from counts import DATA, check, dump_csv

ARMS = ("solo", "uniform", "credit", "archive", "one_board", "local_team",
        "shared", "random_donor", "shared_random")
HISTORIES = ("clustered", "mixed")
SUITES = 96
INITIAL = (3, 2, 2, 2, 2)
BUDGET = 192
MILESTONES = (3, 48, 96, 144, 173, 183, 191, 192)


def observations(states):
    """Index each time by its feasible table, then reconstruct group coverage."""
    out = defaultdict(dict)
    start = states.index(INITIAL)
    masks = [[i for i, t in enumerate(states) if 2 - t[3] == x] for x in range(3)]
    with (DATA / "first_visits.csv").open(encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        check(next(reader) == ["suite", "history", "arm", *(f"t{i}" for i in range(len(states)))],
              "Trial format mismatch")
        for suite, history, arm, *times in reader:
            key = (int(suite), history)
            check(key not in out[arm], "Duplicate record")
            times = list(map(int, times))
            check(len(times) == len(states) == len(set(times)), "Incomplete or tied first visits")
            check(min(times) == times[start] == 0, "Wrong starting state")
            ordered = sorted(times)
            out[arm][key] = {
                "tables": sum(t <= BUDGET for t in times),
                "first_full": ordered[-1],
                "first_all_three": max(min(times[i] for i in subset) for subset in masks),
                **{f"discovery_{n}": ordered[n - 1] for n in MILESTONES},
            }
    check(set(out) == set(ARMS), "Missing condition")
    keys = set(product(range(SUITES), HISTORIES))
    check(all(set(v) == keys for v in out.values()), "Missing suite or history")
    return out


def resample(deltas):
    """Each draw keeps the two matched histories of a given suite together."""
    check(len(deltas) == 2 * SUITES, "Missing deltas")
    sums = [a + b for a, b in zip(deltas[::2], deltas[1::2])]
    rng = random.Random(290006)
    samples = sorted(sum(rng.choices(sums, k=SUITES)) / len(deltas) for _ in range(10000))
    return round(samples[249], 5), round(samples[9749], 5)


def write_search(out, states):
    trials = observations(states)
    keys = sorted(trials["shared"])
    summaries, pairs, milestones = [], [], []

    def vec(arm, metric):
        return [trials[arm][key][metric] for key in keys]

    for arm in ARMS:
        tables = vec(arm, "tables")
        three = vec(arm, "first_all_three")
        moves = vec(arm, "first_full")
        summaries.append([arm, round(st.mean(tables), 5), min(tables), max(tables),
                          sum(x <= BUDGET for x in three), st.median(three), len(moves),
                          round(st.mean(moves), 5), st.median(moves), sum(moves)])
        for level in MILESTONES:
            times = vec(arm, f"discovery_{level}")
            milestones.append([arm, level, round(100 * level / len(states), 3),
                               round(st.mean(times), 4), st.median(times), min(times), max(times)])
        if arm == "shared":
            continue
        for name in ("tables", "first_full", "first_all_three"):
            sign = 1 if name == "tables" else -1
            before = vec(arm, name)
            delta = [sign * (x - y) for x, y in zip(vec("shared", name), before)]
            pairs.append([name, arm, sum(x > 0 for x in delta), delta.count(0), sum(x < 0 for x in delta),
                          round(st.mean(delta), 5), st.median(delta), *resample(delta),
                          round(100 * sum(delta) / sum(before), 4)])
    dump_csv(out / "summary.csv",
             ["arm", "mean_tables", "min_tables", "max_tables", "found_all_three_by_192",
              "median_first_three", "completed", "mean_moves_to_full", "median_moves_to_full",
              "total_moves"], summaries)
    dump_csv(out / "paired.csv",
             ["metric", "comparator", "shared_wins", "ties", "shared_losses", "mean_shared_advantage",
              "median_shared_advantage", "bootstrap_low", "bootstrap_high", "pct_advantage_of_means"],
             pairs)
    dump_csv(out / "milestones.csv",
             ["arm", "unique_tables", "pct_of_space", "mean_moves", "median_moves", "min_moves",
              "max_moves"], milestones)
    return trials
