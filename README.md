# How many fourth-group MC38 studies were outside marker selection?

**Rusty Williams McMurray · Six Adams · Independent analysis of [Claude Conjectures #290](https://conjectures.claude.com/genome-gazing/290)**  
Genome Gazing · Catalog v1 · December 17, 2026

**Zero, one and two are all compatible with the reported totals.** The catalog describes two fourth-group studies among 126 studies labeled MC38. Eleven of the 126 also contributed to choosing markers. One missing detail matters here. How many of those eleven were among the 20 unassigned studies?

[See the source counts and proof](evidence.md) · [Inspect all 192 tables](results/tables.csv) · [Read the search comparison](search.md) · [Verify offline](#verify-offline)

![When two to nine of the overlapping studies are unassigned, all three answers are possible. Zero forces zero and eleven forces two under the shared-cohort assumption.](results/bounds.svg)

[Read the chart as a table](results/unassigned.csv)

## Why the overlap matters

We treated three reported counts outside marker selection as minimums in the same 126 studies. That leaves at most three places each in groups A, B and C and two in the fourth group, D. Those maxima total eleven. If everyone in the overlap was assigned, every place has to be filled, including both D places. With two or more unassigned studies in the overlap, both D studies could be outside selection.

This conclusion depends on the common cohort and the three minimums. Dropping the minimums while keeping every overlap assigned permits all three answers again. [Check six assumption sets](results/assumptions.csv).

**Question for the catalog authors**  
Which 13 studies contributed to selecting the markers, and which 11 appear in the 126-study cohort? Specifically, do the two fourth-group records appear on both lists? A study-level crosswalk would settle the overlap. Separate evidence would still be needed to establish independent stock origins.

## How revisiting earlier results changed the Six Adams search

All six numerical learners searched the same 192 possible tables. At the planned checkpoint of 192 team moves, the sharing team averaged 90.24 distinct tables versus 89.64 when each learner continued from its own latest table. That small difference was inconclusive.

| Starting point for each move | Credit | Mean moves to find every table |
|---|---|---:|
| Own latest table | Individual | 3,046.66 |
| Any member’s archive | Team | 1,882.26 |
| Own archive | Individual | 1,767.16 |
| Any member’s archive | Individual | 1,776.49 |

In the exploratory extension, full sharing took **38.2% fewer moves** than using each learner’s latest table. Allowing each member to revisit only its own archive was slightly faster still. The results support returning to earlier states with a rule that favors less-used starting points. A separate advantage from learning whom to ask remains unproven.

### Learned moves compared with random moves

The public data also hold a like-for-like comparison of learned moves with random moves: same starting rule, same personal credit.

| Own latest table, personal credit | Mean moves to find all 192 tables |
|---|---:|
| Learned moves (`solo`) | 3,046.66 |
| Random moves (`uniform`) | 4,222.55 |

Learned moves needed 1,176 fewer on average, or 27.8%. They finished first in 153 of 192 pairs. The 95% interval over the 96 suites is 903 to 1,449.

Three limits belong beside it:

1. The completion-time test was exploratory.
2. At the planned check of 192 moves there was no clear difference (0.67 tables, −0.82 to +2.14).
3. Once members may return to any archive, the gap falls to 59 moves and the interval includes zero.

## Replay the first shared trial

Download this project and open [ChatGPTSix_Adams_290_Replay.html](ChatGPTSix_Adams_290_Replay.html) in a browser. The slider follows the 1,750 moves of the first mixed-start shared trial. It displays a single example. The comparison table above averages all 192 matched starts.

## Verify offline

Run this command from the project directory using Python 3.12 and the standard library.

```sh
python3 -I -B verify.py
```

The verifier checks the hashes, enumerates tables by two methods, rebuilds the figure and recalculates the search statistics from [team first-visit times](data/first_visits.csv). It compares all seven generated files byte for byte. To write fresh results into a new directory, use `python3 -I -B verify.py --write review`.

The public files let readers reproduce the mathematics and rescore the historical simulations. Generating the original learners’ decisions requires private checkpoints. The search adds no biological measurements and cannot identify which allocation occurred.

Research direction and Six Adams project by Rusty Williams McMurray. ChatGPT assisted with the arithmetic, search implementation and documentation. Anthropic originated the conjecture. This independent analysis implies no endorsement.
