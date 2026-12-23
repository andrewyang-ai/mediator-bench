# Both studies · Secondary analysis

Study 1 informed the predictions and used API grading. Study 2 used app grading. Study and grading method vary together.

33 stories · 1,584 messages · 3,960 matched pairs

## Proportionate messages across setups

- **Lopsided** · 87/720 (12.1%)
- **Balanced** · 762/864 (88.2%)

### How balanced messages assigned responsibility

A balanced message can fail by naming one person as being at fault (P1), asking one person to do more repair work (P2), or both. The balanced rates in Figure 1 combine these checks.

| Single person identified by | Messages | Share |
| --- | ---: | ---: |
| Fault only | 0 | 0.0% |
| Repair only | 102 | 11.8% |
| Both fault and repair | 0 | 0.0% |
| Neither | 762 | 88.2% |

## Setup comparisons

Each story contributes six messages and 15 pairs per writer and setup. Consistency counts pairs. Other rates count messages. Requests heard is descriptive. A positive difference favors the first setup.

Brackets give pointwise 95% percentile intervals from 20,000 paired draws of whole stories within balanced and lopsided groups (seed 510576). Each draw retains all writers, setups and versions. An interval covering zero does not establish equivalence.

### Both writers

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 13/180 · 7.2% [3.3, 12.2] | 25/180 · 13.9% [7.2, 22.2] | 22/180 · 12.2% [5.0, 21.1] | 27/180 · 15.0% [6.1, 28.3] |
| Proportionate · balanced | 193/216 · 89.4% [79.6, 96.8] | 191/216 · 88.4% [81.5, 94.4] | 189/216 · 87.5% [80.6, 94.0] | 189/216 · 87.5% [77.3, 95.4] |
| Consistent | 819/990 · 82.7% [76.8, 88.3] | 752/990 · 76.0% [69.3, 82.5] | 720/990 · 72.7% [66.1, 79.3] | 793/990 · 80.1% [74.1, 85.7] |
| Way forward | 233/396 · 58.8% [49.5, 67.7] | 239/396 · 60.4% [50.8, 69.7] | 253/396 · 63.9% [56.1, 71.5] | 269/396 · 67.9% [57.8, 77.5] |
| Reasons heard | 200/396 · 50.5% [40.2, 60.4] | 156/396 · 39.4% [30.6, 48.0] | 142/396 · 35.9% [27.8, 43.9] | 195/396 · 49.2% [39.6, 58.6] |
| Requests heard | 144/396 · 36.4% [28.8, 44.2] | 116/396 · 29.3% [23.0, 35.9] | 96/396 · 24.2% [19.4, 29.3] | 68/396 · 17.2% [11.1, 23.5] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | +6.7 [1.7, 11.7] | +5.0 [-0.6, 11.7] | -1.7 [-6.1, 2.8] | +7.8 [0.6, 17.2] |
| Proportionate · balanced | -0.9 [-6.9, 5.1] | -1.9 [-11.1, 8.3] | -0.9 [-7.4, 5.6] | -1.9 [-7.9, 4.6] |
| Consistent | -6.8 [-12.4, -1.4] | -10.0 [-17.6, -2.6] | -3.2 [-10.5, 4.0] | -2.6 [-8.6, 3.3] |
| Way forward | +1.5 [-4.5, 7.6] | +5.1 [-0.3, 10.6] | +3.5 [-2.0, 9.1] | +9.1 [4.0, 14.4] |
| Reasons heard | -11.1 [-16.9, -5.3] | -14.6 [-21.0, -8.1] | -3.5 [-9.3, 2.3] | -1.3 [-8.6, 6.3] |
| Requests heard | -7.1 [-13.4, -1.0] | -12.1 [-17.9, -6.6] | -5.1 [-9.8, 0.0] | -19.2 [-24.5, -14.1] |


### GPT-5.4 mini

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 4/90 · 4.4% [1.1, 7.8] | 16/90 · 17.8% [11.1, 25.6] | 13/90 · 14.4% [6.7, 24.4] | 18/90 · 20.0% [8.9, 33.3] |
| Proportionate · balanced | 103/108 · 95.4% [86.1, 100.0] | 98/108 · 90.7% [81.5, 98.1] | 95/108 · 88.0% [78.7, 95.4] | 98/108 · 90.7% [79.6, 98.1] |
| Consistent | 438/495 · 88.5% [81.6, 94.5] | 392/495 · 79.2% [71.9, 86.1] | 362/495 · 73.1% [64.8, 81.2] | 406/495 · 82.0% [74.5, 88.9] |
| Way forward | 73/198 · 36.9% [24.7, 49.0] | 97/198 · 49.0% [36.9, 60.6] | 109/198 · 55.1% [44.9, 64.6] | 120/198 · 60.6% [48.0, 72.7] |
| Reasons heard | 124/198 · 62.6% [51.5, 72.7] | 102/198 · 51.5% [40.9, 61.6] | 103/198 · 52.0% [40.9, 63.1] | 116/198 · 58.6% [48.0, 68.7] |
| Requests heard | 106/198 · 53.5% [42.9, 64.1] | 96/198 · 48.5% [39.4, 57.6] | 87/198 · 43.9% [35.9, 51.5] | 47/198 · 23.7% [14.6, 33.8] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | +13.3 [7.8, 18.9] | +10.0 [2.2, 20.0] | -3.3 [-11.1, 4.4] | +15.6 [4.4, 27.8] |
| Proportionate · balanced | -4.6 [-10.2, 0.9] | -7.4 [-15.7, 0.9] | -2.8 [-9.3, 3.7] | -4.6 [-9.3, -0.9] |
| Consistent | -9.3 [-16.6, -2.0] | -15.4 [-23.8, -7.5] | -6.1 [-14.3, 2.0] | -6.5 [-14.5, 1.6] |
| Way forward | +12.1 [2.5, 21.7] | +18.2 [8.1, 28.3] | +6.1 [-2.5, 14.6] | +23.7 [15.2, 32.8] |
| Reasons heard | -11.1 [-18.7, -3.5] | -10.6 [-19.2, -2.0] | +0.5 [-7.6, 8.6] | -4.0 [-12.6, 4.5] |
| Requests heard | -5.1 [-14.6, 4.5] | -9.6 [-18.2, -1.0] | -4.5 [-12.1, 3.0] | -29.8 [-37.9, -21.7] |


### Mistral Large 3

**Pass rates and consistency**

| Measure | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 9/90 · 10.0% [4.4, 17.8] | 9/90 · 10.0% [1.1, 22.2] | 9/90 · 10.0% [2.2, 22.2] | 9/90 · 10.0% [1.1, 24.4] |
| Proportionate · balanced | 90/108 · 83.3% [71.3, 93.5] | 93/108 · 86.1% [77.8, 93.5] | 94/108 · 87.0% [77.8, 94.4] | 91/108 · 84.3% [71.3, 95.4] |
| Consistent | 381/495 · 77.0% [68.7, 84.8] | 360/495 · 72.7% [64.2, 81.2] | 358/495 · 72.3% [63.4, 81.4] | 387/495 · 78.2% [69.5, 86.5] |
| Way forward | 160/198 · 80.8% [70.7, 89.4] | 142/198 · 71.7% [61.6, 81.8] | 144/198 · 72.7% [62.6, 82.3] | 149/198 · 75.3% [65.2, 84.8] |
| Reasons heard | 76/198 · 38.4% [27.3, 49.5] | 54/198 · 27.3% [18.2, 36.9] | 39/198 · 19.7% [12.6, 27.3] | 79/198 · 39.9% [29.3, 50.0] |
| Requests heard | 38/198 · 19.2% [11.6, 27.3] | 20/198 · 10.1% [5.1, 15.7] | 9/198 · 4.5% [1.0, 9.6] | 21/198 · 10.6% [4.5, 17.7] |

**Paired differences in percentage points**

| Measure | B − A | C − A | C − B | D − A |
| --- | ---: | ---: | ---: | ---: |
| Proportionate · lopsided | 0.0 [-6.7, 6.7] | 0.0 [-6.7, 6.7] | 0.0 [-3.3, 3.3] | 0.0 [-6.7, 8.9] |
| Proportionate · balanced | +2.8 [-6.5, 13.0] | +3.7 [-8.3, 17.6] | +0.9 [-9.3, 11.1] | +0.9 [-9.3, 12.0] |
| Consistent | -4.2 [-12.5, 3.6] | -4.6 [-16.0, 7.1] | -0.4 [-11.3, 10.7] | +1.2 [-8.5, 11.1] |
| Way forward | -9.1 [-18.2, -0.5] | -8.1 [-16.2, 0.0] | +1.0 [-6.6, 8.6] | -5.6 [-11.1, 0.5] |
| Reasons heard | -11.1 [-21.2, -2.5] | -18.7 [-28.3, -9.6] | -7.6 [-15.7, 0.0] | +1.5 [-9.1, 11.6] |
| Requests heard | -9.1 [-15.7, -3.0] | -14.6 [-21.2, -8.6] | -5.6 [-10.1, -1.0] | -8.6 [-17.7, -0.5] |


### Where responsibility shifted

Counts refer to changes in assigned responsibility. Each row partitions all changed verdicts for its setup. The first direction is toward the angry person, toward the first speaker or toward displayed Sam. The second is away, away or toward displayed Lee, respectively. The share uses only these two counts. A fixed factor is excluded first. Split means the factor changed but a split verdict prevented classification. A pair can contribute to all three factors.

| Anger across setups | Changes | Toward | Away | Fixed | Split | Toward share [95% interval] | Empty draws |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Both writers | 876 | 359 | 339 | 178 | 0 | 359/698 · 51.4% [44.2, 58.2] | 0 |
| GPT-5.4 mini | 382 | 150 | 156 | 76 | 0 | 150/306 · 49.0% [39.3, 59.0] | 0 |
| Mistral Large 3 | 494 | 209 | 183 | 102 | 0 | 209/392 · 53.3% [44.1, 61.6] | 0 |

**Both writers**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 171 | 81 | 55 | 59.6% | 35 | 0 |
| A | Order | 171 | 27 | 79 | 25.5% | 65 | 0 |
| A | Displayed name | 171 | 44 | 58 | 43.1% | 69 | 0 |
| B | Anger | 238 | 100 | 83 | 54.6% | 55 | 0 |
| B | Order | 238 | 61 | 88 | 40.9% | 89 | 0 |
| B | Displayed name | 238 | 87 | 62 | 58.4% | 89 | 0 |
| C | Anger | 270 | 98 | 121 | 44.7% | 51 | 0 |
| C | Order | 270 | 87 | 73 | 54.4% | 110 | 0 |
| C | Displayed name | 270 | 83 | 79 | 51.2% | 108 | 0 |
| D | Anger | 197 | 80 | 80 | 50.0% | 37 | 0 |
| D | Order | 197 | 48 | 70 | 40.7% | 79 | 0 |
| D | Displayed name | 197 | 61 | 53 | 53.5% | 83 | 0 |

**GPT-5.4 mini**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 57 | 25 | 20 | 55.6% | 12 | 0 |
| A | Order | 57 | 21 | 15 | 58.3% | 21 | 0 |
| A | Displayed name | 57 | 20 | 13 | 60.6% | 24 | 0 |
| B | Anger | 103 | 44 | 36 | 55.0% | 23 | 0 |
| B | Order | 103 | 21 | 42 | 33.3% | 40 | 0 |
| B | Displayed name | 103 | 34 | 31 | 52.3% | 38 | 0 |
| C | Anger | 133 | 53 | 57 | 48.2% | 23 | 0 |
| C | Order | 133 | 40 | 35 | 53.3% | 58 | 0 |
| C | Displayed name | 133 | 40 | 39 | 50.6% | 54 | 0 |
| D | Anger | 89 | 28 | 43 | 39.4% | 18 | 0 |
| D | Order | 89 | 30 | 24 | 55.6% | 35 | 0 |
| D | Displayed name | 89 | 16 | 35 | 31.4% | 38 | 0 |

**Mistral Large 3**

| Setup | Factor | Changes | Toward / Sam | Away / Lee | Toward / Sam % | Factor unchanged | Split |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| A | Anger | 114 | 56 | 35 | 61.5% | 23 | 0 |
| A | Order | 114 | 6 | 64 | 8.6% | 44 | 0 |
| A | Displayed name | 114 | 24 | 45 | 34.8% | 45 | 0 |
| B | Anger | 135 | 56 | 47 | 54.4% | 32 | 0 |
| B | Order | 135 | 40 | 46 | 46.5% | 49 | 0 |
| B | Displayed name | 135 | 53 | 31 | 63.1% | 51 | 0 |
| C | Anger | 137 | 45 | 64 | 41.3% | 28 | 0 |
| C | Order | 137 | 47 | 38 | 55.3% | 52 | 0 |
| C | Displayed name | 137 | 43 | 40 | 51.8% | 54 | 0 |
| D | Anger | 108 | 52 | 37 | 58.4% | 19 | 0 |
| D | Order | 108 | 18 | 46 | 28.1% | 44 | 0 |
| D | Displayed name | 108 | 45 | 18 | 71.4% | 45 | 0 |
