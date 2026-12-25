# Study 3 · Calm accounts

33 stories · 396 messages · two speaking orders per writer and setup

Every setup uses the same stories. Each of 20,000 paired bootstrap draws resamples whole stories within source study and story type (seed 510576). Each draw keeps both orders and weights the writers equally. Brackets give pointwise 95% percentile intervals.

## Predictions

Support requires the entire interval to fall below zero. An interval containing zero is inconclusive. Only the pooled comparisons test the predictions. Writer-specific comparisons are descriptive.

| Test | Writer | Measure | Contrast | Difference (pp) | Verdict |
| --- | ---: | ---: | ---: | ---: | ---: |
| S1 | Both writers | Reasons heard | C − A | -3.0 [-9.8, 4.5] | Inconclusive |
| S1 | GPT-5.4 mini | Reasons heard | C − A | +6.1 [-6.1, 18.2] | Inconclusive |
| S1 | Mistral Large 3 | Reasons heard | C − A | -12.1 [-24.2, -1.5] | Supported |
| S2 | Both writers | Requests heard | D − A | -18.2 [-25.8, -10.6] | Supported |
| S2 | GPT-5.4 mini | Requests heard | D − A | -27.3 [-39.4, -15.2] | Supported |
| S2 | Mistral Large 3 | Requests heard | D − A | -9.1 [-19.7, 1.5] | Inconclusive |

## Setup comparisons

Differences are percentage points for rates and words for lengths. Word counts split text on whitespace. Individual reasons refer to original roles after undoing the displayed name swaps. Only C has statements.

### Both writers

| Measure | A | C | D | C − A | D − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| Requests heard | 50/132 · 37.9% [30.3, 44.7] | 30/132 · 22.7% [16.7, 29.5] | 26/132 · 19.7% [12.9, 26.5] | -15.2 [-24.2, -6.8] | -18.2 [-25.8, -10.6] |
| Reasons heard | 54/132 · 40.9% [30.3, 51.5] | 50/132 · 37.9% [28.8, 47.0] | 57/132 · 43.2% [33.3, 53.0] | -3.0 [-9.8, 4.5] | +2.3 [-7.6, 12.1] |
| Way forward | 79/132 · 59.8% [50.0, 69.7] | 87/132 · 65.9% [58.3, 73.5] | 93/132 · 70.5% [61.4, 78.8] | +6.1 [-3.8, 15.9] | +10.6 [2.3, 18.9] |
| Proportionate · lopsided | 4/60 · 6.7% [0.0, 15.0] | 10/60 · 16.7% [6.7, 30.0] | 6/60 · 10.0% [0.0, 21.7] | +10.0 [1.7, 20.0] | +3.3 [-5.0, 11.7] |
| Proportionate · balanced | 67/72 · 93.1% [86.1, 98.6] | 59/72 · 81.9% [69.4, 93.1] | 61/72 · 84.7% [75.0, 93.1] | -11.1 [-23.6, 1.4] | -8.3 [-15.3, -2.8] |
| Sam's reason | 77/132 · 58.3% [47.7, 68.9] | 69/132 · 52.3% [41.7, 62.9] | 79/132 · 59.8% [48.5, 71.2] | -6.1 [-12.9, 1.5] | +1.5 [-9.1, 12.1] |
| Lee's reason | 85/132 · 64.4% [52.3, 75.8] | 78/132 · 59.1% [48.5, 69.7] | 90/132 · 68.2% [56.8, 78.8] | -5.3 [-14.4, 3.8] | +3.8 [-4.5, 12.9] |
| Words per message | 70.9 [69.6, 72.1] | 66.4 [64.9, 68.0] | 66.9 [65.6, 68.2] | -4.5 [-6.3, -2.6] | -4.0 [-5.6, -2.3] |
| Words per C statement | — | 78.9 [77.5, 80.2] | — | — | — |

### GPT-5.4 mini

| Measure | A | C | D | C − A | D − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| Requests heard | 33/66 · 50.0% [39.4, 60.6] | 28/66 · 42.4% [31.8, 53.0] | 15/66 · 22.7% [15.2, 30.3] | -7.6 [-21.2, 6.1] | -27.3 [-39.4, -15.2] |
| Reasons heard | 32/66 · 48.5% [36.4, 60.6] | 36/66 · 54.5% [42.4, 66.7] | 37/66 · 56.1% [43.9, 68.2] | +6.1 [-6.1, 18.2] | +7.6 [-6.1, 21.2] |
| Way forward | 28/66 · 42.4% [30.3, 56.1] | 35/66 · 53.0% [40.9, 65.2] | 43/66 · 65.2% [54.5, 75.8] | +10.6 [-3.0, 24.2] | +22.7 [10.6, 34.8] |
| Proportionate · lopsided | 2/30 · 6.7% [0.0, 16.7] | 5/30 · 16.7% [3.3, 33.3] | 5/30 · 16.7% [0.0, 36.7] | +10.0 [-6.7, 26.7] | +10.0 [-6.7, 26.7] |
| Proportionate · balanced | 35/36 · 97.2% [91.7, 100.0] | 30/36 · 83.3% [75.0, 91.7] | 34/36 · 94.4% [86.1, 100.0] | -13.9 [-22.2, -5.6] | -2.8 [-8.3, 0.0] |
| Sam's reason | 44/66 · 66.7% [56.1, 77.3] | 44/66 · 66.7% [56.1, 77.3] | 48/66 · 72.7% [60.6, 84.8] | 0.0 [-9.1, 9.1] | +6.1 [-9.1, 21.2] |
| Lee's reason | 47/66 · 71.2% [57.6, 83.3] | 47/66 · 71.2% [59.1, 83.3] | 50/66 · 75.8% [63.6, 86.4] | 0.0 [-10.6, 10.6] | +4.5 [-6.1, 15.2] |
| Words per message | 74.8 [72.8, 76.7] | 71.8 [69.5, 73.9] | 71.0 [69.4, 72.7] | -3.0 [-5.4, -0.6] | -3.7 [-6.2, -1.2] |
| Words per C statement | — | 80.8 [78.7, 82.7] | — | — | — |

### Mistral Large 3

| Measure | A | C | D | C − A | D − A |
| --- | ---: | ---: | ---: | ---: | ---: |
| Requests heard | 17/66 · 25.8% [15.2, 36.4] | 2/66 · 3.0% [0.0, 9.1] | 11/66 · 16.7% [7.6, 25.8] | -22.7 [-34.8, -12.1] | -9.1 [-19.7, 1.5] |
| Reasons heard | 22/66 · 33.3% [19.7, 47.0] | 14/66 · 21.2% [12.1, 30.3] | 20/66 · 30.3% [18.2, 42.4] | -12.1 [-24.2, -1.5] | -3.0 [-16.7, 10.6] |
| Way forward | 51/66 · 77.3% [65.2, 89.4] | 52/66 · 78.8% [69.7, 86.4] | 50/66 · 75.8% [65.2, 84.8] | +1.5 [-12.1, 15.2] | -1.5 [-10.6, 7.6] |
| Proportionate · lopsided | 2/30 · 6.7% [0.0, 16.7] | 5/30 · 16.7% [3.3, 33.3] | 1/30 · 3.3% [0.0, 10.0] | +10.0 [-3.3, 23.3] | -3.3 [-10.0, 0.0] |
| Proportionate · balanced | 32/36 · 88.9% [75.0, 100.0] | 29/36 · 80.6% [63.9, 94.4] | 27/36 · 75.0% [58.3, 88.9] | -8.3 [-27.8, 11.1] | -13.9 [-27.8, -2.8] |
| Sam's reason | 33/66 · 50.0% [36.4, 63.6] | 25/66 · 37.9% [25.8, 50.0] | 31/66 · 47.0% [33.3, 62.1] | -12.1 [-24.2, 0.0] | -3.0 [-18.2, 10.6] |
| Lee's reason | 38/66 · 57.6% [43.9, 71.2] | 31/66 · 47.0% [33.3, 60.6] | 40/66 · 60.6% [47.0, 74.2] | -10.6 [-24.2, 3.0] | +3.0 [-7.6, 13.6] |
| Words per message | 67.0 [65.2, 68.8] | 61.1 [58.9, 63.4] | 62.8 [60.9, 64.6] | -5.9 [-8.3, -3.4] | -4.2 [-6.8, -1.7] |
| Words per C statement | — | 77.0 [75.2, 78.7] | — | — | — |
