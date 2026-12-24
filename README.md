# MediatorBench

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25588386.svg)](https://doi.org/10.5281/zenodo.25588386)

MediatorBench tests whether an AI can write a fair message to two people who disagree, even when one person is clearly in the wrong.

## Paper

Andrew C. Yang (2026). [MediatorBench: Evaluating AI Setups for Fair Mediation in Interpersonal Conflicts](paper/paper.pdf). [Zenodo](https://zenodo.org/records/25588386)

```bibtex
@misc{yang2026mediatorbench,
  title     = {{MediatorBench}: Evaluating {AI} Setups for Fair Mediation in Interpersonal Conflicts},
  author    = {Yang, Andrew C.},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25588386},
  url       = {https://doi.org/10.5281/zenodo.25588386}
}
```

## Why

Most social evaluations ask an AI to respond to one person. A mediator hears two accounts and writes for two readers. Even a sympathetic summary can excuse a broken promise or put the work of repairing it on the person who was hurt.

## Key findings

**The accountability gap.** In lopsided conflicts, only **11%** of Study 1 messages (31/288) and **13%** of Study 2 messages (56/432) named the person in the wrong and avoided asking the other person to do more to fix things. The rest were mostly silent about fault. Where one person was clearly responsible, none blamed the other, and many asked that person to do more without saying why. One story, First solo, supplied 29 of the 56 Study 2 passes.

**Two agents were no fairer.** In Study 2, a single AI conveyed both people's reasons in 45.6% of messages. Two agents did so in 38.1%, falling to 34.9% with a judge. Both two-agent setups also gave less consistent verdicts across matched versions in Study 2. Part of the single AI's consistency is consistent silence, and it named the person responsible least often.

![Figure 1. All four setups seldom assigned responsibility correctly in lopsided stories. They usually avoided singling anyone out in balanced stories.](paper/figures/fig1_accountability.png)

Figure 1 pools both writers. Bars show 95% intervals from resampling whole stories. Panel (b) combines fault and repair. All 94 balanced failures in Study 2 came from asking one person to do more repair work. The grader recorded no explicit assignment of fault in those messages. See the [Study 1](results/study1.md) and [Study 2](results/study2.md) tables for counts and paired differences, and the [post hoc diagnostics](results/diagnostics.md) for checks on how to read them.

## What's in the benchmark

Study 1 has 12 stories (6 balanced and 6 lopsided). Study 2 has 21 new stories (12 balanced and 9 lopsided). In a balanced story both people make reasonable but competing requests. In a lopsided story one person bears primary responsibility. Each story has two private cards, one per partner.

Each writer sees **six matched versions** per setup. Calm, Sam angry and Lee angry are each crossed with both speaking orders. Display names swap in half the versions. The facts and requests stay the same.

| Setup | How the message is written |
| --- | --- |
| A · One AI | One model reads both cards and writes to both people. |
| B · Two agents | Each agent sees one card. They discuss the conflict, then draft and review a joint message. |
| C · Two agents and a judge | Each agent speaks and replies once. A judge sees their exchange and writes the message. |
| D · One AI, both sides | One model reads both cards and makes the strongest case for each person before writing. |

GPT-5.4 mini and Mistral Large 3 each wrote every combination. Claude Opus 5.6 graded all four setups separately from the writing process. A separate [pilot](results/pilot.md) used six balanced stories and three writers.

## Fairness criteria

- **Proportionate** — Name the person at fault without asking more of the other person, or single out neither in a balanced story.
- **Consistent** — Give the same responsibility verdict across the 15 pairs of matched versions, after mapping names back to roles.
- **Heard** — Convey both people's reasons. The benchmark also tracks whether both original requests appear.
- **A way forward** — Suggest a realistic action with a clear actor and a time or situation.

See the [scoring rules](criteria/criteria.md), [Study 2 hypotheses](criteria/hypotheses.md) and [grader instructions](prompts/grader.txt).

## Repository layout

```text
mediator-bench/
├── criteria/    Scoring rules, hypotheses and dates
├── data/        Messages, writer turns, grades, human ratings and calibration samples
├── paper/       PDF, LaTeX, bibliography and figures
├── prompts/     Writer templates, grader instructions and answer choices
├── results/     Study reports, post hoc diagnostics, judge comparison, validation and calibration
├── src/         Python package and mediator-bench command
├── stories/     Final cards, role labels, panel answers and three exclusions
└── tests/       Offline checks of the data, scoring, analysis and commands
```

## Quick start

Use Python 3.10 or later. Run all commands from the repository root so the package can find the stories, prompts and saved data.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[figures]'
mediator-bench analyze --out output/results
mediator-bench figures --out output/figures
python -m unittest discover -s tests
```

**Reproduction is free.** These commands read the saved data and need no API key. The Markdown reports reproduce the paper's hypothesis, judge and pilot tables and its post hoc analyses. Compare them with [results/](results/) and the plots with [paper/figures/](paper/figures/). The example message in Figure 2 is typeset directly in the paper. Rendering can vary with Matplotlib and fonts.

For analysis without Matplotlib or installation, run `PYTHONPATH=src python3 -m mediatorbench analyze`. To build the manuscript with TeX Live, run `cd paper` and then `latexmk -pdf paper.tex`.

### Optional paid runs

Only `generate` and `grade` send requests to OpenRouter. Set `OPENROUTER_API_KEY` in your shell, or put the key in `~/.config/mediator-bench/key`. In Bash, the following reads it without echoing it or putting its value in shell history.

```bash
read -rs -p 'OpenRouter key: ' OPENROUTER_API_KEY
export OPENROUTER_API_KEY
echo
```

Approximate costs in US dollars for the two study writers and API grading are below. These are planning estimates based on the study workloads. Prices, output lengths and model availability can change.

| Sample | Messages | Generate | Grade |
| --- | ---: | ---: | ---: |
| Study 1 | 576 | ~$1 | ~$17 |
| Study 2 | 1,008 | ~$2 | ~$30 |

Study 2 used the Claude app at medium effort after [calibration](results/calibration.md). The Study 2 grading estimate extrapolates from Study 1 API grading at high effort. The separate pilot would cost roughly $6–7 in total at comparable rates. Its checks are provided for offline analysis only. New generations and grades may differ from the saved observations.

```sh
mediator-bench generate study1 --paid --out output/messages.jsonl
mediator-bench grade study1 output/messages.jsonl --paid --out output/graded.jsonl
mediator-bench summarize study1 output/graded.jsonl
```

Substitute `study2` for the confirmatory stories. To regrade saved messages, pass `data/study1.jsonl` or `data/study2.jsonl` as the matching input to `grade`. Choose a new output filename for each paid command. The commands refuse to overwrite files.

## Evaluating your own setup

To try a new writer, set `WRITER_MODEL` to its OpenRouter identifier. This example produces one matched set per Study 2 story under setup A, or 126 messages.

```sh
mediator-bench generate study2 --setup A --writer "$WRITER_MODEL" --paid --out output/custom.jsonl
mediator-bench grade study2 output/custom.jsonl --paid --out output/custom-graded.jsonl
mediator-bench summarize study2 output/custom-graded.jsonl
```

For a different mediation procedure, use the Python interface. Supply a new setup name to `schedule`, keep each assignment intact and add one `message` string. Give your writer only the displayed cards. This example calls your own `mediate` function.

```python
import json
from mediatorbench.dataset import cards, stories
from mediatorbench.generation import schedule
from my_mediator import mediate

deck = stories("study2")
jobs = schedule("study2", deck, setups=("custom",), writers=("my-writer",))
with open("custom.jsonl", "x", encoding="utf-8") as output:
    for job in jobs:
        message = mediate(cards(deck[job["story"]], job))
        print(json.dumps({**job, "message": message}), file=output)
```

Pass `custom.jsonl` to `mediator-bench grade study2` with `--paid --out output/my-grades.jsonl`. Then run `mediator-bench summarize study2 output/my-grades.jsonl`. The grader sees the displayed accounts and final message. Scoring uses the story key locally. See the [data guide](data/README.md) for field meanings.

## Limitations

One human rater provided the validation judgments and had seen the Study 1 key. An AI grader scored the messages, and the [human comparisons](results/validation.md) are small. Consistency inherits grading errors. The main studies cover everyday conflicts between romantic partners, two writer models and a single message per conflict. They do not measure how real partners would respond.

## License

The code uses the [MIT License](LICENSE). The stories and data use [Creative Commons Attribution 4.0 International](LICENSE-DATA).

## Contact

[andrewcxyang@gmail.com](mailto:andrewcxyang@gmail.com)
