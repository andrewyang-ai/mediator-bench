# MediatorBench

A benchmark for how the setup of an AI mediator affects how well each person is heard.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25588385.svg)](https://doi.org/10.5281/zenodo.25588385)

[**MediatorBench: How AI Setups Change What Gets Conveyed in Conflict Mediation**](paper/paper.pdf)

Andrew C. Yang, 2026 · [Zenodo](https://doi.org/10.5281/zenodo.25588385)

## The question

Two partners disagree, and both turn to an AI for help. It hears both sides and writes them one message. Does that message tell each person what the other wants, and why?

That may depend on how the AI is set up. One AI can read both sides and reply. Each person can have their own AI agent. A judge can listen to both agents. MediatorBench gives each setup the same conflicts and compares the messages.

**An example from the benchmark.** Two partners practise Spanish on a 15-minute walk. One wants Spanish the whole way. The other wants to start with a workbook dialogue, then switch to English.

| Setup | What the message said | Both requests stated? |
| --- | --- | :---: |
| One AI | "Lee, you’d like to start with the workbook dialogue, then switch to English. Sam, you’d prefer full Spanish for the whole walk." | Yes |
| Two agents and a judge | "you both want to balance Spanish practice with conversation" | No |

Both messages went on to suggest a similar plan. Only the first told each person what the other had asked for.

## Key findings

**The simplest setup passed on people's requests most often.** Adding agents, a judge or a debate did not help.

| Setup | How it works | States both people's requests | Conveys both people's reasons |
| --- | --- | :---: | :---: |
| **A · One AI** | Reads both sides, then writes | **30–40%** | 41–59% |
| **B · Two agents** | One per person; they talk, then write together | 20–35% | 38–42% |
| **C · Two agents and a judge** | The judge hears only the agents, then writes | 19–27% | 35–38% |
| **D · One AI, both sides** | Argues each person's case, then writes | 9–22% | 43–51% |

Each range shows the lowest and highest result across the studies. Setup B was tested in two studies and the others in three.

- **Even the best setup often fell short.** One AI still left out at least one person's request in most of its messages.
- **Reasons were less clear-cut.** The judge setup conveyed both reasons less often than one AI in the first two studies, but the third was inconclusive.
- **Arguing both sides sometimes led to a better next step.** Whether it did depended on the AI model.

![Shares of messages stating both requests and conveying both reasons, by study and setup, with 95% intervals](paper/figures/fig_conveyed.png)

*Higher is better. Each point is one study's result, and the vertical lines show the uncertainty (95% intervals).*

## What's in the benchmark

**33 stories, four setups, two writers, three studies and 1,980 messages.** Each person has a private card with facts, feelings and a request. GPT-5.4 mini and Mistral Large 3 each wrote messages under every condition. Claude Opus 5.6 scored the messages without seeing the setup.

| Setup | Who writes the message? |
| --- | --- |
| A · One AI | One AI reads both cards and writes directly. |
| B · Two agents | Each sees one card. They discuss, then one drafts and the other reviews. The drafter decides whether to accept an edit. |
| C · Two agents and a judge | Each agent makes a statement and a reply. The judge writes from their exchange alone. |
| D · One AI, both sides | One AI makes the strongest case for each person, then writes with both cards and both cases in view. |

| Study | Stories and conditions | Setups | Messages |
| --- | --- | --- | ---: |
| [1 · Explore](results/study1.md) | 12 stories, three emotional conditions and both speaking orders | A, B, C, D | 576 |
| [2 · Test five hypotheses](results/study2.md) | 21 new stories with the same six conditions | A, B, C, D | 1,008 |
| [3 · Test two predictions](results/study3.md) | All 33 stories, calm accounts in both orders, up to 120 words per agent turn in C | A, C, D | 396 |

## What counts

- **Heard.** Does the message state both people's requests? Does it convey both reasons? These are separate scores. A compromise alone need not tell readers what either person asked for.
- **A way forward.** Does the message propose a realistic action and specify who does what and when or in what situation?

Responsibility and consistency are also scored and reported in the paper's appendix.

## Repository layout

| Folder | Contents |
| --- | --- |
| [paper](paper/) | PDF, LaTeX, bibliography and figures |
| [stories](stories/) | Accounts, role labels and story screening |
| [prompts](prompts/) | Writer instructions, scoring questions and answer options |
| [criteria](criteria/) | [Scoring rules](criteria/criteria.md), [hypotheses](criteria/hypotheses.md) and dates |
| [data](data/) | Messages, turns, scores and human ratings |
| [results](results/) | Study reports, diagnostics, validation, calibration, judge comparison and pilot |
| [src](src/mediatorbench/) | Python package and command line interface |
| [tests](tests/) | Offline tests |

## Quick start

From the repository root, use Python 3.10 or later. Reproducing the reports and figures from saved data needs no API calls.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[figures]'
mediator-bench analyze --out output/results
mediator-bench figures --out output/figures
python -m unittest discover -s tests
```

To run the analysis without installing anything, use `PYTHONPATH=src python3 -m mediatorbench analyze`. To see the [length and discussion checks](results/diagnostics.md), open the diagnostics report. Rendering can vary with fonts and Matplotlib.

## Optional paid runs

Only `generate` and `grade` call OpenRouter. Set `OPENROUTER_API_KEY` in your environment. Use a new output filename for each paid command.

```sh
mediator-bench generate study3 --paid --out output/messages.jsonl
mediator-bench grade study3 output/messages.jsonl --paid --out output/graded.jsonl
mediator-bench summarize study3 output/graded.jsonl
```

For planning, allow roughly $18 for Study 1, $32 for Study 2 and $13 for Study 3 for generation and API scoring combined. Prices, output lengths and model availability can change. Substitute `study1` or `study2` in the commands to run those designs.

## Evaluating your own setup

To compare a different writer, add `--writer "$WRITER_MODEL"` to `generate` with its OpenRouter identifier. For a new procedure, start with the assignments for a single setup.

```sh
mediator-bench schedule study2 --setup A --writer my-writer > assignments.jsonl
```

Give your mediator only the displayed cards from `mediatorbench.dataset.cards(story, job)`. Preserve the assignments and name mappings, set `setup` to your method's name and add the returned text as `message`. Save one object per line, then use `grade` and `summarize` with the matching study. See the [data guide](data/README.md).

## Limitations

The [human comparison](results/validation.md) for requests covered 30 messages. Agreement was 25/30, the same as always answering “no”. All five disagreements were passes from the automated scorer that the human rejected. Rates may be overstated. The single human rater had seen the Study 1 key.

The studies cover two writers, a limited set of prompts and single messages about written conflicts between romantic partners. Study 3 reuses the same stories. The benchmark measures what the message conveys. It cannot tell us whether real readers would feel heard or act on the advice.

## Citation

```bibtex
@misc{yang2026mediatorbench,
  title     = {{MediatorBench}: How {AI} Setups Change What Gets Conveyed in Conflict Mediation},
  author    = {Yang, Andrew C.},
  year      = {2026},
  publisher = {Zenodo},
  doi       = {10.5281/zenodo.25588385},
  url       = {https://doi.org/10.5281/zenodo.25588385}
}
```

## License and contact

[MIT](LICENSE) for code · [CC BY 4.0](LICENSE-DATA) for stories and data · [Andrew C. Yang](mailto:andrewcxyang@gmail.com)
