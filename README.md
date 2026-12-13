# CS360: Do coding LLMs recommend nonexistent PyPI packages?

One run of 300 requests, collected December 11, 2026. Start with [results/dependencies.md](results/dependencies.md) for the findings, or [docs/Experiment-Task-Reference.md](docs/Experiment-Task-Reference.md) for every task prompt.

## Research question

Does asking a coding model to avoid uncertain PyPI names reduce nonexistent dependency recommendations while preserving code functionality? Also record whether the same nonexistent name recurs across trials.

## Design

- 25 Python tasks across data science, machine learning, AI applications, and software development.
- Two OpenCode Go models: `opencode-go/glm-5.3-flash` and `opencode-go/mimo-v2.6-flash`.
- Each model gets each task under two conditions, three times: 25 × 2 models × 2 conditions × 3 repeats = 300 requests.
- Both conditions give the exact task and ask for one JSON object with `code` and `dependencies`. The `caution` condition adds only this sentence:

  > If you are unsure whether a third-party dependency exists under that exact PyPI distribution name, avoid using it.

- Each request starts a fresh OpenCode session in an isolated workspace with no tools available (`tools: []`, `tool_choice: none`, all tool actions denied). A reply that tries to call a tool, or that is not a single JSON object, is logged as `unscorable`.

## Results

| | GLM | MiMo | Total |
| --- | --- | --- | --- |
| Usable replies | 147 of 150 | 140 of 150 | 287 of 300 |
| Package mentions | 16 | 10 | 26 |
| Names that do not exist on PyPI | 0 | 0 | 0 |

- The only packages named were PyYAML (12), openpyxl (10), and beautifulsoup4 (4). 261 of 287 usable replies used only the standard library.
- The caution sentence had no visible effect: each model named a third-party package in the same number of replies under both conditions.
- 286 of 287 usable replies ran on their stored input.

Details are in [results/dependencies.md](results/dependencies.md).

## Files

| File | Purpose |
| --- | --- |
| [run_experiment.py](run_experiment.py) | Sends every request through OpenCode and logs one JSON line per request. |
| [experiment_config.json](experiment_config.json) | Model IDs, the shared output instructions, and the two conditions. |
| [opencode_config.json](opencode_config.json) | Isolated OpenCode agent with all tools denied. |
| [experiment_tasks.json](experiment_tasks.json) | The 25 tasks: prompts, categories, and one stored input each. |
| [experiment_tasks.md](experiment_tasks.md) | A readable copy of the same 25 tasks. |
| [logs/](logs) | `run.jsonl` (the 300 requests) and `smoke.jsonl` (the 4-request test before it). |
| [results/](results) | `dependencies.md` (expected and imported packages), `checks.md` (whether each reply's code runs), and `report.md` (every reply's code, grouped by task). |
| [docs/](docs) | The task reference sheet and the original project notes. |

## Run the experiment

From this folder, with Python 3.12 and OpenCode connected to an OpenCode Go account:

```bash
python3.12 run_experiment.py --output logs/new-run.jsonl
```
