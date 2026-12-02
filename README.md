# Does the Same Prompt Give the Same Tests?

Aidan Bolger and Kayden Chung | University of Guelph

This project compares 50 ChatGPT-generated pytest suites with 100 Pynguin suites across five Python standard-library modules: `colorsys`, `fnmatch`, `textwrap`, `graphlib`, and `string`. The study measures repeatability, coverage, and seeded-fault detection.

## Report
[Does_the_Same_Prompt_Give_the_Same_Tests__Measuring_the_Repeatability_of_LLM_Generated_Unit_Tests](https://github.com/AidanBolger/llm-unit-test-repeatability/blob/main/Does_the_Same_Prompt_Give_the_Same_Tests__Measuring_the_Repeatability_of_LLM_Generated_Unit_Tests.pdf)

## Study design

- **ChatGPT** — 10 fresh chats per module using the same prompt and default settings. The model was GPT-6 in ChatGPT Free on December 1, 2026. Appendix B of the paper contains the prompt template.
- **Pynguin** — 10 runs per module with seed `42` and 10 runs with seeds `201` through `210`. Both conditions used a 100-iteration search limit.

The evaluator runs each suite five times on the original module. It uses tests that pass every time to measure statement and branch coverage and check three seeded faults per module. Timed-out fault checks are recorded as unresolved.

## Repository layout

| Path | Contents |
| --- | --- |
| `subject_colorsys.py` and `faults/` | Original `colorsys` source and its three faulty variants |
| `subjects/` | The other four modules, their fault variants, and their Pynguin suites |
| `ai_suites/` | The 50 ChatGPT-generated test suites |
| `generated/full-pynguin/` | The 20 full-study Pynguin suites for `colorsys` |
| [`generated/pynguin-all-modules.csv`](generated/pynguin-all-modules.csv) | Full-study Pynguin results |
| [ChatGPT results CSV](generated/ai-evaluations/20261201-181752-989677/results.csv) | Full-study ChatGPT results |

## Run the analysis

The study used Python 3.13 on Windows. From the repository root in PowerShell, set up an environment with the study's evaluation tools and Pynguin baseline:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest coverage "pynguin==0.48.0"
```

To re-evaluate the saved ChatGPT suites and rebuild the Pynguin summary from saved run data:

```powershell
.\.venv\Scripts\python.exe .\evaluate_ai_suites.py
.\.venv\Scripts\python.exe .\pynguin_study.py report
```

The ChatGPT evaluator writes each batch to a new timestamped folder under `generated/ai-evaluations/`. The Pynguin `report` command summarizes the run records available locally. Use the committed CSVs as the reference for the results in the paper.

## Verify suite hashes

Both result CSVs contain a `suite_sha256` column. Compare a file's SHA-256 hash with its CSV entry to verify the exact bytes used in the study:

```powershell
Get-FileHash .\ai_suites\colorsys\chatgpt_default\colorsys_01.py -Algorithm SHA256
```

The `.gitattributes` rule preserves Python file line endings so Git checkouts retain the recorded bytes.
