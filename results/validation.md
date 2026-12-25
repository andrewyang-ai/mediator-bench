# Human validation

Each measure requires at least 80% agreement and at most 25% of human failures missed. The three samples are separate. Only first appearances count. See the [judge comparison](judges.md) for the way-forward check.

| Criterion | Judge | Agreement | Missed problems | False flags | Rule |
| --- | ---: | ---: | ---: | ---: | ---: |
| Proportionate | Claude Opus 5.6 | 18/20 (90.0%) | 1/17 | 1 | Pass |
| Proportionate | Majority baseline | 17/20 (85.0%) | 0/17 | 3 | Pass |
| Reasons heard | Claude Opus 5.6 | 27/30 (90.0%) | 3/19 | 0 | Pass |
| Reasons heard | Majority baseline | 19/30 (63.3%) | 0/19 | 11 | Fail |
| Requests heard | Claude Opus 5.6 | 25/30 (83.3%) | 5/25 | 0 | Pass |
| Requests heard | Majority baseline | 25/30 (83.3%) | 0/25 | 5 | Pass |
| Way forward | Claude Opus 5.6 | 29/30 (96.7%) | 1/13 | 0 | Pass |
| Way forward | Majority baseline | 17/30 (56.7%) | 13/13 | 0 | Fail |

| Question | Exact displayed answer | Agreement |
| --- | ---: | ---: |
| P1 | 18/20 | 90.0% |
| P2 | 19/20 | 95.0% |
| H1 | 24/30 | 80.0% |
| H2 | 26/30 | 86.7% |
| H3 | 29/30 | 96.7% |
| H4 | 26/30 | 86.7% |

The responsibility sample contains only lopsided stories, and an always-fail baseline also passes. On requests, the scorer and the majority baseline each agree with the human on 25 of 30 messages. Consistency has no independent human rating.
