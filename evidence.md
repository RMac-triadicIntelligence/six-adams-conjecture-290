# What the counts establish

## Source and assumptions

The [catalog entry for #290](https://conjectures.claude.com/genome-gazing/290), version 1, supplies the aggregates transcribed into [counts.json](data/counts.json). The study is the counting unit. The analysis assumes each study appears in exactly one row category, including unassigned.

| Label | Figure 2a total | Minimum outside marker selection used here | Maximum in the overlap before imposing the sum |
|---|---:|---:|---:|
| A | 54 | 51 | 3 |
| B | 46 | 43 | 3 |
| C | 4 | 1 | 3 |
| D, fourth group | 2 | 0 | 2 |
| U, unassigned | 20 | 0 | 20 |
| Total | 126 | 95 | 31 |

Evidence 1 reports 13 studies used to select markers, 11 among the 126. It describes a reassessment outside marker selection with 51 in A, 43 in B and one in C. We assume those are subsets of the same cohort. Their counts supply lower bounds. Zero in the D and U minimum column means no positive lower bound was imposed. An omitted D count leaves the actual number outside selection unknown.

The two additional marker-selection studies outside this cohort contribute no entries to the table. We exclude the wider 734-study census, whose overlap with the primary cohort is uncertain. The catalog links [PRJNA698537](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA698537) and [PRJNA1378553](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1378553) to the fourth group. These are leads for matching the rows. Their presence among the 13 remains unresolved here.

## Counting proof

Let `(a,b,c,d,u)` be the numbers from the five categories among the eleven overlapping studies. Thus

```math
a+b+c+d+u=11,\quad 0\le a,b,c\le3,\quad 0\le d\le2.
```

The number of fourth-group studies outside selection is `f = 2 − d`. Rearranging gives

```math
u=(3-a)+(3-b)+(3-c)+f,\qquad \max(0,u-9)\le f\le\min(2,u).
```

Every integer in the interval is achievable. Choose such an `f`. The remaining `u − f` lies between zero and nine, so it can always be split across three bins of capacity three. Subtract each bin from three to recover `a,b,c`, and set `d = 2 − f`.

There are four choices each for `a,b,c` and three for `d`. Their sum never exceeds eleven. The remainder fixes `u` between zero and eleven, within the unassigned capacity. This gives 4 × 4 × 4 × 3 = 192 tables. Each value of `f` has 64 count tables. Equal counts supply no probability distribution over the actual studies.

## Three examples with the same unassigned count

| A | B | C | D | U | D outside |
|---:|---:|---:|---:|---:|---:|
| 1 | 3 | 3 | 2 | 2 | 0 |
| 2 | 3 | 3 | 1 | 2 | 1 |
| 3 | 3 | 3 | 0 | 2 | 2 |

These examples show why even knowing two studies were unassigned would leave the question unresolved. The [assumption checks](results/assumptions.csv) show which alternative readings change the answer. Their rows are separate conditional models. The row treating the A, B and C outside counts as exact leaves three tables, one for each possible answer.

The arithmetic concerns eligibility for a separate check. Even a project outside marker selection might share source material or data with a project inside it. This analysis makes no claim about the number of independent origins or the identity of a historical line.
