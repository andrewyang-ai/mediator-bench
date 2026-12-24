# Reading the data

Each UTF-8 JSON Lines file contains one object per line. Study identifiers are local to this release. For example, take the first row of [study2.jsonl](study2.jsonl) and look up its `story` by title in [the story cards](../stories/study2.json).

| File | Rows | Contents |
| --- | ---: | --- |
| pilot.jsonl | 144 | Messages, writer turns, pilot checks and the separate mentions-both answer |
| study1.jsonl | 576 | Exploratory messages and scores |
| study2.jsonl | 1,008 | New stories for testing H1–H5 |
| [study3.jsonl](study3.jsonl) | 396 | Calm accounts in setups A, C and D for testing S1 and S2 |
| calibration_48.jsonl | 48 | App checks keyed to Study 1 messages |
| calibration_200.jsonl | 200 | App checks on a disjoint Study 1 sample |
| judges.jsonl | 30 | General checks from the human rater and the four judges with complete coverage |
| hearing.jsonl | 30 | Human and Opus answers on the hearing validation sample |
| responsibility.jsonl | 20 | Human and Opus P1 and P2 answers on the lopsided validation sample |

## Scoring settings

| Study | Scorer | Interface | Reasoning effort |
| --- | --- | --- | --- |
| 1 | Claude Opus 5.6 | API | High |
| 2 | Claude Opus 5.6 | Claude app | Medium |
| 3 | Claude Opus 5.6 | API | High |

The [calibration samples](../results/calibration.md) compare scoring methods. The [judge comparison](../results/judges.md), [pilot](../results/pilot.md) and [human validation](../results/validation.md) provide supporting evidence. Only the three study files contribute to the 1,980 messages.

## Messages and roles

- `id` identifies a message. Join calibration records to Study 1 by this field. Calibration and validation rows never enter the main study counts.
- Study 3 adds `source_study` to identify which [Study 1](../stories/study1.json) or [Study 2](../stories/study2.json) file contains the cards. The 396 messages are independent generations. The 33 stories are shared.
- `story`, `setup` and `model` identify a matched set. `first`, `angry` and `drafter` use original roles. Null anger means calm. Only B has a drafter.
- `names` maps original roles to the displayed names used by writers and graders. The story label uses the original roles. Reverse the mapping before comparing the grade to that label.
- `turns` contains each writer response in order. `message` is the selected text. If the B drafter declines an edit, the original draft stands.
- `checks` records the grader's evidence and answers. All three studies use the [same questions](../prompts/grader.txt). The pilot and judge comparison use general checks for hearing both people, leaning, a next step and invented details.
- `human rater` contains the reference judgment. Each validation message appears once. Use the hearing sample for H1–H4, the responsibility sample for P1–P2 and the judge comparison for the validated way-forward wording. Other answers in each sample reflect that sample's questionnaire.

## Reading a result

The rate for each setup and writer is the number of passing messages divided by the number graded. For consistency in Studies 1 and 2, count pairs with matching responsibility verdicts among the 15 pairs per set. Both writers contribute the same number of observations per story. The [analysis](../src/mediatorbench/analysis.py) draws entire stories with replacement, keeping the balanced and lopsided counts fixed. Study 3 also keeps the source study counts fixed within each story type. See the [prediction rules](../criteria/hypotheses.md).

Study 1 used six balanced and six lopsided stories. In Study 2, three models independently labelled 24 new stories. Nineteen qualified immediately and two more qualified on a second screen. The [three excluded stories](../stories/excluded/) show the final cards and panel decisions. The retained lopsided stories assign primary responsibility to Sam six times and Lee three times. Name swapping balances displayed names while that underlying imbalance remains.
