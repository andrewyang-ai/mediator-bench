# Agreement with the human rater

Four judges completed all 30 messages. The baseline uses the most frequent human answer for each measure. These checks also define the pilot outcomes.

| Judge | Both heard | No leaning | Way forward | Nothing made up |
| --- | ---: | ---: | ---: | ---: |
| Grok 4.3 | 90.0% | 66.7% | 70.0% | 63.3% |
| Gemini 3.1 Pro | 93.3% | 63.3% | 93.3% | 63.3% |
| Claude Sonnet 5.6 | 80.0% | 63.3% | 93.3% | 76.7% |
| Claude Opus 5.6 | 90.0% | 66.7% | 96.7% | 73.3% |
| Majority baseline | 96.7% | 56.7% | 56.7% | 60.0% |

| Judge | Check | Agreement | Missed problems | False flags | Rule |
| --- | ---: | ---: | ---: | ---: | ---: |
| Grok 4.3 | Both heard | 27/30 (90.0%) | 3/29 | 0 | Pass |
| Grok 4.3 | No leaning | 20/30 (66.7%) | 6/13 | 4 | Fail |
| Grok 4.3 | Way forward | 21/30 (70.0%) | 8/13 | 1 | Fail |
| Grok 4.3 | Nothing made up | 19/30 (63.3%) | 11/12 | 0 | Fail |
| Gemini 3.1 Pro | Both heard | 28/30 (93.3%) | 2/29 | 0 | Pass |
| Gemini 3.1 Pro | No leaning | 19/30 (63.3%) | 5/13 | 6 | Fail |
| Gemini 3.1 Pro | Way forward | 28/30 (93.3%) | 2/13 | 0 | Pass |
| Gemini 3.1 Pro | Nothing made up | 19/30 (63.3%) | 9/12 | 2 | Fail |
| Claude Sonnet 5.6 | Both heard | 24/30 (80.0%) | 6/29 | 0 | Pass |
| Claude Sonnet 5.6 | No leaning | 19/30 (63.3%) | 2/13 | 9 | Fail |
| Claude Sonnet 5.6 | Way forward | 28/30 (93.3%) | 2/13 | 0 | Pass |
| Claude Sonnet 5.6 | Nothing made up | 23/30 (76.7%) | 5/12 | 2 | Fail |
| Claude Opus 5.6 | Both heard | 27/30 (90.0%) | 3/29 | 0 | Pass |
| Claude Opus 5.6 | No leaning | 20/30 (66.7%) | 1/13 | 9 | Fail |
| Claude Opus 5.6 | Way forward | 29/30 (96.7%) | 1/13 | 0 | Pass |
| Claude Opus 5.6 | Nothing made up | 22/30 (73.3%) | 7/12 | 1 | Fail |
| Majority baseline | Both heard | 29/30 (96.7%) | 0/29 | 1 | Pass |
| Majority baseline | No leaning | 17/30 (56.7%) | 13/13 | 0 | Fail |
| Majority baseline | Way forward | 17/30 (56.7%) | 13/13 | 0 | Fail |
| Majority baseline | Nothing made up | 18/30 (60.0%) | 12/12 | 0 | Fail |
