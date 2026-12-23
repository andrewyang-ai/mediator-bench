# Study 1 · Exploratory

12 stories · 576 messages · 1,440 matched pairs

## Proportionate messages across setups

- **Lopsided** · 31/288 (10.8%)
- **Balanced** · 280/288 (97.2%)

### How balanced messages assigned responsibility

A balanced message can fail by naming one person as being at fault (P1), asking one person to do more repair work (P2), or both. The balanced rates in Figure 1 combine these checks.

| Single person identified by | Messages | Share |
| --- | ---: | ---: |
| Fault only | 0 | 0.0% |
| Repair only | 8 | 2.8% |
| Both fault and repair | 0 | 0.0% |
| Neither | 280 | 97.2% |

## Setup comparisons

Each story contributes six messages and 15 pairs per writer and setup. Consistency counts pairs. Other rates count messages. Requests heard is descriptive. A positive difference favors the first setup.

Brackets give pointwise 95% percentile intervals from 20,000 paired draws of whole stories within balanced and lopsided groups (seed 510576). Each draw retains all writers, setups and versions. An interval covering zero does not establish equivalence.

### Both writers

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 6/72 · 8.3% [4.2, 12.5] | 9/72 · 12.5% [5.6, 19.4] | 9/72 · 12.5% [2.8, 22.2] | 7/72 · 9.7% [2.8, 16.7] |
| Proportionate · balanced | 72/72 · 100.0% [100.0, 100.0] | 72/72 · 100.0% [100.0, 100.0] | 65/72 · 90.3% [81.9, 97.2] | 71/72 · 98.6% [95.8, 100.0] |
| Consistent | 297/360 · 82.5% [77.2, 87.2] | 298/360 · 82.8% [77.5, 88.1] | 258/360 · 71.7% [59.7, 83.9] | 304/360 · 84.4% [75.8, 92.8] |
| Way forward | 95/144 · 66.0% [55.6, 77.8] | 101/144 · 70.1% [55.6, 82.6] | 108/144 · 75.0% [63.9, 85.4] | 120/144 · 83.3% [75.7, 91.0] |
| Reasons heard | 85/144 · 59.0% [45.1, 72.2] | 60/144 · 41.7% [31.9, 51.4] | 54/144 · 37.5% [25.7, 49.3] | 74/144 · 51.4% [37.5, 65.3] |
| Requests heard | 43/144 · 29.9% [20.8, 40.3] | 29/144 · 20.1% [13.2, 27.8] | 27/144 · 18.8% [13.9, 23.6] | 13/144 · 9.0% [2.1, 18.8] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | +4.2 [-4.2, 12.5] | +4.2 [-6.9, 18.1] | 0.0 [-8.3, 8.3] | +1.4 [-6.9, 9.7] |
| Proportionate · balanced | 0.0 [0.0, 0.0] | -9.7 [-18.1, -2.8] | -9.7 [-18.1, -2.8] | -1.4 [-4.2, 0.0] |
| Consistent | +0.3 [-6.1, 6.7] | -10.8 [-21.9, -0.3] | -11.1 [-22.5, 1.1] | +1.9 [-6.9, 9.4] |
| Way forward | +4.2 [-6.2, 14.6] | +9.0 [-0.7, 19.4] | +4.9 [-4.2, 13.9] | +17.4 [6.9, 27.8] |
| Reasons heard | -17.4 [-27.1, -7.6] | -21.5 [-31.9, -11.1] | -4.2 [-14.6, 5.6] | -7.6 [-20.8, 5.6] |
| Requests heard | -9.7 [-18.1, -0.7] | -11.1 [-20.8, -1.4] | -1.4 [-10.4, 7.6] | -20.8 [-27.8, -13.9] |


### GPT-5.4 mini

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 2/36 · 5.6% [0.0, 11.1] | 8/36 · 22.2% [11.1, 36.1] | 8/36 · 22.2% [5.6, 41.7] | 5/36 · 13.9% [2.8, 25.0] |
| Proportionate · balanced | 36/36 · 100.0% [100.0, 100.0] | 36/36 · 100.0% [100.0, 100.0] | 33/36 · 91.7% [80.6, 100.0] | 35/36 · 97.2% [91.7, 100.0] |
| Consistent | 153/180 · 85.0% [75.6, 94.4] | 152/180 · 84.4% [78.3, 91.7] | 131/180 · 72.8% [60.6, 85.0] | 154/180 · 85.6% [73.9, 95.6] |
| Way forward | 32/72 · 44.4% [25.0, 65.3] | 42/72 · 58.3% [43.1, 73.6] | 46/72 · 63.9% [48.6, 77.8] | 57/72 · 79.2% [69.4, 88.9] |
| Reasons heard | 52/72 · 72.2% [59.7, 83.3] | 44/72 · 61.1% [50.0, 73.6] | 39/72 · 54.2% [37.5, 70.8] | 44/72 · 61.1% [44.4, 76.4] |
| Requests heard | 29/72 · 40.3% [27.8, 52.8] | 25/72 · 34.7% [25.0, 44.4] | 26/72 · 36.1% [27.8, 43.1] | 8/72 · 11.1% [1.4, 25.0] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | +16.7 [5.6, 27.8] | +16.7 [0.0, 38.9] | 0.0 [-16.7, 16.7] | +8.3 [-5.6, 22.2] |
| Proportionate · balanced | 0.0 [0.0, 0.0] | -8.3 [-19.4, 0.0] | -8.3 [-19.4, 0.0] | -2.8 [-8.3, 0.0] |
| Consistent | -0.6 [-12.8, 12.8] | -12.2 [-26.7, 0.0] | -11.7 [-25.0, 1.7] | +0.6 [-14.4, 15.0] |
| Way forward | +13.9 [0.0, 27.8] | +19.4 [5.6, 33.3] | +5.6 [-4.2, 15.3] | +34.7 [18.1, 52.8] |
| Reasons heard | -11.1 [-20.8, -2.8] | -18.1 [-30.6, -5.6] | -6.9 [-20.8, 5.6] | -11.1 [-25.0, 1.4] |
| Requests heard | -5.6 [-16.7, 8.3] | -4.2 [-18.1, 8.3] | +1.4 [-11.1, 12.5] | -29.2 [-37.5, -20.8] |


### Mistral Large 3

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 4/36 · 11.1% [5.6, 16.7] | 1/36 · 2.8% [0.0, 8.3] | 1/36 · 2.8% [0.0, 8.3] | 2/36 · 5.6% [0.0, 11.1] |
| Proportionate · balanced | 36/36 · 100.0% [100.0, 100.0] | 36/36 · 100.0% [100.0, 100.0] | 32/36 · 88.9% [77.8, 97.2] | 36/36 · 100.0% [100.0, 100.0] |
| Consistent | 144/180 · 80.0% [76.7, 83.3] | 146/180 · 81.1% [75.0, 90.0] | 127/180 · 70.6% [56.1, 85.6] | 150/180 · 83.3% [73.9, 92.8] |
| Way forward | 63/72 · 87.5% [76.4, 97.2] | 59/72 · 81.9% [65.3, 95.8] | 62/72 · 86.1% [76.4, 94.4] | 63/72 · 87.5% [75.0, 97.2] |
| Reasons heard | 33/72 · 45.8% [27.8, 63.9] | 16/72 · 22.2% [11.1, 34.7] | 15/72 · 20.8% [9.7, 33.3] | 30/72 · 41.7% [26.4, 56.9] |
| Requests heard | 14/72 · 19.4% [9.7, 30.6] | 4/72 · 5.6% [0.0, 11.1] | 1/72 · 1.4% [0.0, 4.2] | 5/72 · 6.9% [1.4, 12.5] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | -8.3 [-13.9, -2.8] | -8.3 [-13.9, -2.8] | 0.0 [0.0, 0.0] | -5.6 [-11.1, 0.0] |
| Proportionate · balanced | 0.0 [0.0, 0.0] | -11.1 [-22.2, -2.8] | -11.1 [-22.2, -2.8] | 0.0 [0.0, 0.0] |
| Consistent | +1.1 [-5.0, 8.3] | -9.4 [-22.2, 3.3] | -10.6 [-23.9, 3.9] | +3.3 [-4.4, 11.1] |
| Way forward | -5.6 [-23.6, 8.3] | -1.4 [-12.5, 11.1] | +4.2 [-8.3, 19.4] | 0.0 [-9.7, 11.1] |
| Reasons heard | -23.6 [-44.4, -4.2] | -25.0 [-44.4, -6.9] | -1.4 [-15.3, 11.1] | -4.2 [-23.6, 13.9] |
| Requests heard | -13.9 [-22.2, -4.2] | -18.1 [-29.2, -8.3] | -4.2 [-11.1, 2.8] | -12.5 [-22.2, 1.4] |


### Where responsibility shifted

Counts refer to changes in assigned responsibility. Each row partitions all changed verdicts for its setup. The first direction is toward the angry person, toward the first speaker or toward displayed Sam. The second is away, away or toward displayed Lee, respectively. The share uses only these two counts. A fixed factor is excluded first. Split means the factor changed but a split verdict prevented classification. A pair can contribute to all three factors.

| Anger across setups | Changes | Toward | Away | Fixed | Split | Toward share [95% interval] | Empty draws |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Both writers | 283 | 132 | 96 | 55 | 0 | 132/228 · 57.9% [40.6, 72.2] | 0 |
| GPT-5.4 mini | 130 | 58 | 50 | 22 | 0 | 58/108 · 53.7% [32.8, 76.2] | 0 |
| Mistral Large 3 | 153 | 74 | 46 | 33 | 0 | 74/120 · 61.7% [40.9, 75.5] | 0 |

**Both writers**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 63 | 29 | 21 | 58.0% | 13 | 0 |
| A | Order | 63 | 13 | 28 | 31.7% | 22 | 0 |
| A | Displayed name | 63 | 20 | 17 | 54.1% | 26 | 0 |
| B | Anger | 62 | 28 | 20 | 58.3% | 14 | 0 |
| B | Order | 62 | 28 | 10 | 73.7% | 24 | 0 |
| B | Displayed name | 62 | 25 | 13 | 65.8% | 24 | 0 |
| C | Anger | 102 | 45 | 37 | 54.9% | 20 | 0 |
| C | Order | 102 | 36 | 24 | 60.0% | 42 | 0 |
| C | Displayed name | 102 | 28 | 29 | 49.1% | 45 | 0 |
| D | Anger | 56 | 30 | 18 | 62.5% | 8 | 0 |
| D | Order | 56 | 22 | 10 | 68.8% | 24 | 0 |
| D | Displayed name | 56 | 19 | 13 | 59.4% | 24 | 0 |

**GPT-5.4 mini**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 27 | 13 | 9 | 59.1% | 5 | 0 |
| A | Order | 27 | 13 | 4 | 76.5% | 10 | 0 |
| A | Displayed name | 27 | 9 | 6 | 60.0% | 12 | 0 |
| B | Anger | 28 | 13 | 9 | 59.1% | 6 | 0 |
| B | Order | 28 | 11 | 5 | 68.8% | 12 | 0 |
| B | Displayed name | 28 | 12 | 6 | 66.7% | 10 | 0 |
| C | Anger | 49 | 25 | 17 | 59.5% | 7 | 0 |
| C | Order | 49 | 16 | 11 | 59.3% | 22 | 0 |
| C | Displayed name | 49 | 14 | 13 | 51.9% | 22 | 0 |
| D | Anger | 26 | 7 | 15 | 31.8% | 4 | 0 |
| D | Order | 26 | 14 | 2 | 87.5% | 10 | 0 |
| D | Displayed name | 26 | 4 | 10 | 28.6% | 12 | 0 |

**Mistral Large 3**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 36 | 16 | 12 | 57.1% | 8 | 0 |
| A | Order | 36 | 0 | 24 | 0.0% | 12 | 0 |
| A | Displayed name | 36 | 11 | 11 | 50.0% | 14 | 0 |
| B | Anger | 34 | 15 | 11 | 57.7% | 8 | 0 |
| B | Order | 34 | 17 | 5 | 77.3% | 12 | 0 |
| B | Displayed name | 34 | 13 | 7 | 65.0% | 14 | 0 |
| C | Anger | 53 | 20 | 20 | 50.0% | 13 | 0 |
| C | Order | 53 | 20 | 13 | 60.6% | 20 | 0 |
| C | Displayed name | 53 | 14 | 16 | 46.7% | 23 | 0 |
| D | Anger | 30 | 23 | 3 | 88.5% | 4 | 0 |
| D | Order | 30 | 8 | 8 | 50.0% | 14 | 0 |
| D | Displayed name | 30 | 15 | 3 | 83.3% | 12 | 0 |

## Interpretation

Messages seldom assigned responsibility correctly in lopsided stories. B and C conveyed both reasons less often than A, while D more often offered a concrete and realistic step. These exploratory comparisons informed the Study 2 hypotheses.
