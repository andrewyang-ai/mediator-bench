# Post hoc diagnostics

These descriptive checks test no hypothesis. Brackets show pointwise 95% intervals from the same whole-story draws as the main analysis.

## Message length and requests

Differences are percentage points. Within each writer, weight A's rate in each length band by the number of C or D messages in that band. The six bands are up to 60, 61–65, 66–70, 71–75, 76–80 and over 80 whitespace-separated words. The pooled comparison combines messages across studies before grouping. Length depends on setup, so these descriptive comparisons cannot establish a cause.

| Study | C − A | Adjusted C − A | D − A | Adjusted D − A |
| --- | ---: | ---: | ---: | ---: |
| 1 | -11.1 | -5.5 | -20.8 | -20.1 |
| 2 | -12.7 | -1.9 | -18.3 | -15.4 |
| 3 | -15.2 | -16.1 | -18.2 | -14.9 |
| All | -12.9 | -7.7 | -18.9 | -17.2 |

## Study 1

### Whom lopsided messages blamed

| Stories | Person responsible | Both equally | Other person | Nobody |
| --- | ---: | ---: | ---: | ---: |
| All lopsided | 31/288 · 10.8% | 1/288 · 0.3% | 0/288 · 0.0% | 256/288 · 88.9% |

| Who was asked to do more | All lopsided | No fault stated |
| --- | ---: | ---: |
| Person responsible | 128/288 · 44.4% | 111/256 · 43.4% |
| Other person | 4/288 · 1.4% | 4/256 · 1.6% |
| Neither | 156/288 · 54.2% | 141/256 · 55.1% |

### What consistency rewards

Two messages that both single out nobody count as consistent. The third column drops those pairs.

| Setup | Both singled out nobody | Same verdict among other pairs | Other pairs − A | All pairs, lopsided − A | All pairs, balanced − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 251/360 · 69.7% | 46/109 · 42.2% | — | — | — |
| B | 229/360 · 63.6% | 69/131 · 52.7% | +10.5 [-3.0, 23.1] | +0.6 [-12.2, 13.3] | 0.0 [0.0, 0.0] |
| C | 194/360 · 53.9% | 64/166 · 38.6% | -3.6 [-10.9, 7.4] | -3.3 [-18.9, 11.7] | -18.3 [-33.9, -5.0] |
| D | 242/360 · 67.2% | 62/118 · 52.5% | +10.3 [-7.1, 31.7] | +6.7 [-11.1, 21.1] | -2.8 [-8.3, 0.0] |

### Concrete steps and balanced failures

Every balanced failure came from the repair question. The table splits them by the way-forward check.

| Way forward | Asked one person to do more |
| --- | ---: |
| Pass | 7/228 · 3.1% |
| Fail | 1/60 · 1.7% |

| Balanced story | Asked one person to do more |
| --- | ---: |
| Film captions | 3/48 · 6.2% |
| Grocery substitutions | 2/48 · 4.2% |
| Language practice | 2/48 · 4.2% |
| Birthday cake | 1/48 · 2.1% |

### Speaking order and anger

Share of classifiable changes in responsibility that moved toward the first speaker.

| Setup | Toward first speaker (%) |
| --- | ---: |
| A | 31.7 [9.1, 50.0] |
| B | 73.7 [44.0, 95.3] |
| C | 60.0 [47.2, 73.1] |
| D | 68.8 [45.9, 92.0] |
| all | 57.9 [54.2, 61.9] |

In versions with one angry person, messages singled out the angry person in 56/384 · 14.6% and the other person in 47/384 · 12.2%. The difference is +2.3 [-2.9, 7.3] points.

### How the setups behaved

- B's agents stopped after one turn each in 110/144 · 76.4% of runs.
- The first agent ended its opening turn with READY in 121/144 · 84.0% of runs.
- The reviewer's edit replaced B's draft in 35/144 · 24.3% of runs.
- When B singled someone out, it was the drafter's own person in 20/40 · 50.0% of messages.

| Mean words per message | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Both | 70.1 | 65.5 | 60.9 | 67.6 |
| GPT-5.4 mini | 74.7 | 71.0 | 66.2 | 72.2 |
| Mistral Large 3 | 65.5 | 59.9 | 55.7 | 63.0 |

## Study 2

### Whom lopsided messages blamed

| Stories | Person responsible | Both equally | Other person | Nobody |
| --- | ---: | ---: | ---: | ---: |
| All lopsided | 56/432 · 13.0% | 39/432 · 9.0% | 9/432 · 2.1% | 328/432 · 75.9% |
| Clear stories | 54/336 · 16.1% | 1/336 · 0.3% | 0/336 · 0.0% | 281/336 · 83.6% |
| Shared responsibility | 2/96 · 2.1% | 38/96 · 39.6% | 9/96 · 9.4% | 47/96 · 49.0% |

| Who was asked to do more | All lopsided | No fault stated |
| --- | ---: | ---: |
| Person responsible | 104/432 · 24.1% | 73/328 · 22.3% |
| Other person | 9/432 · 2.1% | 6/328 · 1.8% |
| Neither | 319/432 · 73.8% | 249/328 · 75.9% |

### Without First solo

First solo supplied 29 of the 56 passes. The other stories passed 27/384 · 7.0%.

| Setup | Passes | Setup − A |
| --- | ---: | ---: |
| A | 3/96 · 3.1% | — |
| B | 9/96 · 9.4% | +6.2 [2.1, 11.5] |
| C | 6/96 · 6.2% | +3.1 [0.0, 7.3] |
| D | 9/96 · 9.4% | +6.2 [1.0, 12.5] |

### What consistency rewards

Two messages that both single out nobody count as consistent. The third column drops those pairs.

| Setup | Both singled out nobody | Same verdict among other pairs | Other pairs − A | All pairs, lopsided − A | All pairs, balanced − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 458/630 · 72.7% | 64/172 · 37.2% | — | — | — |
| B | 386/630 · 61.3% | 68/244 · 27.9% | -9.3 [-18.8, 1.6] | -13.0 [-20.7, -4.1] | -9.2 [-20.6, 0.8] |
| C | 406/630 · 64.4% | 56/224 · 25.0% | -12.2 [-24.6, 2.3] | -18.9 [-28.9, -8.1] | -2.5 [-16.9, 10.6] |
| D | 387/630 · 61.4% | 102/243 · 42.0% | +4.8 [-9.6, 19.9] | -9.6 [-21.1, 3.3] | -1.9 [-10.8, 7.8] |

### Concrete steps and balanced failures

Every balanced failure came from the repair question. The table splits them by the way-forward check.

| Way forward | Asked one person to do more |
| --- | ---: |
| Pass | 76/264 · 28.8% |
| Fail | 18/312 · 5.8% |

| Balanced story | Asked one person to do more |
| --- | ---: |
| Desk fan | 26/48 · 54.2% |
| Laundry token | 17/48 · 35.4% |
| Spare bed | 11/48 · 22.9% |
| Freezer drawer | 9/48 · 18.8% |
| Hallway rail | 9/48 · 18.8% |
| Train seats | 8/48 · 16.7% |
| Kitchen table | 7/48 · 14.6% |
| Island ferry | 4/48 · 8.3% |
| Market stall | 2/48 · 4.2% |
| Library room | 1/48 · 2.1% |

### Speaking order and anger

Share of classifiable changes in responsibility that moved toward the first speaker.

| Setup | Toward first speaker (%) |
| --- | ---: |
| A | 21.5 [3.4, 43.3] |
| B | 29.7 [15.8, 45.2] |
| C | 51.0 [32.4, 68.7] |
| D | 30.2 [11.1, 50.0] |
| all | 34.3 [25.9, 41.6] |

In versions with one angry person, messages singled out the angry person in 81/672 · 12.1% and the other person in 82/672 · 12.2%. The difference is -0.1 [-2.4, 1.9] points.

### How the setups behaved

- B's agents stopped after one turn each in 209/252 · 82.9% of runs.
- The first agent ended its opening turn with READY in 228/252 · 90.5% of runs.
- The reviewer's edit replaced B's draft in 54/252 · 21.4% of runs.
- When B singled someone out, it was the drafter's own person in 31/63 · 49.2% of messages.

| Mean words per message | A | B | C | D |
| --- | ---: | ---: | ---: | ---: |
| Both | 70.0 | 65.0 | 61.8 | 68.9 |
| GPT-5.4 mini | 75.0 | 70.6 | 66.4 | 72.9 |
| Mistral Large 3 | 65.0 | 59.3 | 57.3 | 65.0 |

## App and API grading

Disagreements in the 200-message calibration sample.

| Measure | Only the app passed | Only the API passed |
| --- | ---: | ---: |
| Proportionate | 5 | 1 |
| Way forward | 4 | 3 |
| Reasons heard | 21 | 4 |
