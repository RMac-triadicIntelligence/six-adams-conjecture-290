# Six Adams search audit

## Three quantities happen to equal 192

1. The [counting argument](evidence.md) gives 192 feasible tables.
2. There were 96 paired suites with two starting histories each. That gives 192 trials per condition.
3. The primary comparison used 32 moves per learner, or 192 proposals per team of six.

The experiment reused a single set of aggregate counts. All six started at `(3, 2, 2, 2, 2)` in A, B, C, D, U order. The starting table counts once toward team coverage and costs zero moves. Each shuffled round gave every member one turn. A proposal transferred counts or constructed a fresh table. Repeated proposals cost a move. A new table earned one point, with a second point for increasing the largest D-outside count seen so far. The definition of new and the range depended on whether credit was private or shared.

## The nine conditions

| Code | Allowed starting point | Move rule | Credit |
|---|---|---|---|
| solo | Own latest table | Learned | Personal |
| uniform | Own latest table | Random | Personal |
| credit | Own latest table | Learned | Team |
| archive | Own archive | Learned | Personal |
| one_board | Own archive | Learned | Team |
| local_team | Learned choice of contributor, any archive | Learned | Personal |
| shared | Learned choice of contributor, any archive | Learned | Team |
| random_donor | Random contributor, any archive | Learned | Team |
| shared_random | Random contributor, any archive | Random | Team |

Every archive allowed a return to the contributor’s least-used starting tables. The tie break was random. This preference was programmed. Random moves drew an operation uniformly, leaving table probabilities unequal. The learned conditions updated action estimates while their inherited switching rule stayed fixed. The learner choosing a contributor could also choose itself.

## What changed late in the search?

| Mean moves to reach | Own latest table, personal credit | Any archive, team credit | Own archive, personal credit |
|---|---:|---:|---:|
| 96 tables | 217.82 | 212.62 | 209.72 |
| 191 tables | 2,366.88 | 1,580.83 | 1,466.37 |
| 192 tables | 3,046.66 | 1,882.26 | 1,767.16 |

At the primary checkpoint, sharing won 93 trials, tied 7 and lost 92 against the latest-table comparison. The mean paired advantage was 0.60 tables with a descriptive bootstrap interval from −0.86 to +2.05. Both conditions needed a median of eight moves to encounter all three possible D-outside counts.

The completion-time extension followed inspection of the initial runs. Sharing finished earlier in 164 of 192 pairs and saved 1,164.40 moves on average against the latest-table comparison. Using a random contributor with team credit took 1,882.07 moves on average, almost identical to the 1,882.26 using learned contributor choice. Moves exclude communication and runtime overhead.

The original work corrected a personal-credit condition that had received team rewards. All conditions were rerun. The completion-time comparison expanded in stages until all nine conditions reached full coverage. Those extended comparisons are exploratory.

[Summary by condition](results/summary.csv) · [Completion milestones](results/milestones.csv) · [Paired differences](results/paired.csv)

## Reproducible data

The [public table](data/first_visits.csv) has one row per suite, starting history and condition. Each field `t0` through `t191` gives the first team proposal number that reached the corresponding ID in [tables.csv](results/tables.csv). The common initial table has time zero. Count times up to 192 to measure early coverage. Take the maximum for completion time. To time discovery of all three answers, take the minimum time in each D-outside group, then the maximum of those three minima.

[search_audit.py](search_audit.py) calculates each paired advantage as shared minus comparator for table counts and comparator minus shared for time. Positive values favor sharing. The percentage uses the comparator mean as the denominator. The bootstrap draws 96 suites with replacement 10,000 times with seed 290006, keeping both histories together. It reports sorted draws 250 and 9,750. Intervals describe variability across these histories on one problem without correction for multiple comparisons.

The published first visits are a projection of the final experiment, with individual choices, membership and learner states omitted. During extraction, [extract.py](extract.py) checked 4,238,435 proposals from 1,728 team runs against the exact table list, target, chronology and cumulative discovery counts. For anyone with the original private compressed log, `python3 -I -B extract.py /path/to/moves.csv.gz new_visits.csv` rebuilds the public input from that specific file. The script checks its SHA-256. This optional step is unnecessary for normal verification. Team-level first visits support a recount of coverage and timing only. They cannot regenerate individual decisions.
