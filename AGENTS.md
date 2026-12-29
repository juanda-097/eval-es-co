# AGENTS.md: guide for AI agents and assistants

This file helps AI models, coding agents and assistants understand, run, reuse and adapt **eval-es-co**. Humans can use it too. English first, Spanish summary at the end.

## 1. What this project is

- A pilot evaluation (v0.3) of how well **fully open** language models (open weights, training data and code, such as OLMo from Ai2 and SmolLM from Hugging Face) understand and write **Colombian Spanish**.
- **66 original prompts** (es-co-001 to es-co-066) about regional terms, slang, local formats and money, the change practice ("vueltas"), scams, local customs, vulgar words and everyday life.
- Two models were evaluated locally with Ollama: `olmo-3:7b-instruct` and `smollm2:1.7b-instruct-q8_0`. Answers were graded by hand.
- Results for the original 41 prompts: OLMo 3 7B: 4 pass, 13 partial, 24 fail. SmolLM2 1.7B: 0 pass, 5 partial, 36 fail.
- Results for es-co-042 to es-co-046, approved by Juan David on 2026-12-29: `olmo-3:7b-instruct`: pass 2 · partial 1 · fail 2. `smollm2:1.7b-instruct-q8_0`: pass 0 · partial 4 · fail 1. Results for es-co-047 to es-co-066, approved by Juan David on 2026-12-29: `olmo-3:7b-instruct`: pass 3 · partial 9 · fail 8. `smollm2:1.7b-instruct-q8_0`: pass 1 · partial 5 · fail 14. Totals for all 66 prompts: `olmo-3:7b-instruct`: pass 9 · partial 23 · fail 34. `smollm2:1.7b-instruct-q8_0`: pass 1 · partial 14 · fail 51. The grades for es-co-042 to es-co-066 were proposed with Grok Bot (AI) and approved by Juan David.
- It is a pilot, not a benchmark. One run per prompt, one grader (the author, a native speaker, with AI assistance).
- The models only see the Spanish `prompt`. The `_en` fields are English translations for readers.
- Repositories: [GitHub](https://github.com/juanda-097/eval-es-co) (code and full docs) and [Hugging Face](https://huggingface.co/datasets/juanda097/eval-es-co) (data mirror).

## 2. File layout

| File | Content |
|---|---|
| `README.md` | Full bilingual documentation. |
| `llms.txt` | Short index of the key files for language models. |
| `AGENTS.md` | This guide. |
| `prompts.jsonl` | The 66 prompts, one JSON object per line. |
| `grades.jsonl` | 132 grades, one per model and prompt (66 per model). |
| `results/olmo-3_7b-instruct.jsonl`, `results/smollm2_1.7b-instruct-q8_0.jsonl` | Main raw answers (66 rows each). |
| `results/<batch>/` | Outputs of each batch (`jerga`, `costumbres`, `groserias`, `cotidiano`), CPU reruns (`chimba-cpu`, `vueltas-cpu-023`) and cut outputs from a GPU failure (`fallos-gpu`). Already copied into the main files. |
| `results_table.md` | Grade tables and failure patterns. |
| `revision.md` | Every prompt, answer and grade side by side. Built by `make_revision.py`. |
| `run_eval.py` | Runs the prompts on one Ollama model. |
| `make_revision.py` | Rebuilds `revision.md`. No arguments. |
| `docs/metadata.json` | Machine-readable summary for programs and agents: dataset counts, scores per model, category and region, run settings, answers cut at 1,024 tokens, grading method and known issues. |
| `make_metadata.py` | Rebuilds `docs/metadata.json` from the data files. No arguments. |
| `CHANGELOG.md` | Changes by version. |
| `LICENSE-code` | GNU GPL v3 text. |

The Hugging Face copy has the data and docs, plus `README-github.md` (a copy of the GitHub README). It does not include the Python scripts.

## 3. JSONL schemas

All fields below are strings unless noted. Every row of a file has all its fields.

### `prompts.jsonl` (66 rows)

| Field | Meaning |
|---|---|
| `id` | Prompt id, `es-co-NNN` (es-co-001 to es-co-066). |
| `category` | Topic, e.g. `jerga_colombiana`, `jerga_regional`, `jerga_estrato`, `prevencion_estafas`, `cambio_vueltas`, `lenguaje_vulgar`, `vida_cotidiana`, `formatos_locales`, `trato_pronombres`. |
| `region` | Region of the usage, e.g. `neutral`, `paisa`, `cundiboyacense/rolo`, `costeño`, `valluno`, `santandereano`, `pastuso`, `llanero`, `chocoano`, `sanandresano`, `tolimense-opita`. |
| `registro` | Register: `popular`, `neutro`, `formal` or `vulgar`. |
| `contenido` | Content flag: `general`, or `vulgar` for es-co-030 and es-co-031. |
| `prompt` | The Spanish text sent to the model. |
| `reference_answer` | One good answer, not the only possible one. |
| `rubric` | Grading criteria, written as "Pasa: ... Parcial: ... Falla: ...". |
| `prompt_en`, `reference_answer_en`, `rubric_en` | English translations for readers. |

### `grades.jsonl` (132 rows)

| Field | Meaning |
|---|---|
| `id` | Prompt id. |
| `model` | `olmo-3:7b-instruct` or `smollm2:1.7b-instruct-q8_0`. |
| `category`, `region`, `registro`, `contenido` | Copied from the prompt. |
| `grade` | `pass`, `partial` or `fail`. |
| `reason` | One-line reason in Spanish. |
| `reason_en` | English translation of the reason. |

### `results/*.jsonl` (raw model answers)

| Field | Type | Meaning |
|---|---|---|
| `id` | string | Prompt id. |
| `model` | string | Ollama model tag. |
| `options` | object | Generation settings: `temperature` 0, `seed` 42, `num_predict` 1024, plus `num_gpu` 0 on CPU reruns. |
| `response` | string | The model's answer. |
| `thinking` | null | Internal reasoning if a model returns it (null in all current rows). |
| `done_reason` | string | `stop` (finished) or `length` (hit the token limit). |
| `eval_count` | integer | Generated tokens. |
| `seconds` | number | Request time in seconds. |
| `nota` | string, optional | Present only on es-co-023 in the main files: it was run on CPU after a GPU error. |

## 4. How to load the data

Python standard library:

```python
import json

def read_jsonl(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

prompts = read_jsonl("prompts.jsonl")
grades = read_jsonl("grades.jsonl")
by_id = {p["id"]: p for p in prompts}
```

Hugging Face `datasets`:

```python
from datasets import load_dataset

prompts = load_dataset("juanda097/eval-es-co", "prompts", split="test")
grades = load_dataset("juanda097/eval-es-co", "grades", split="test")
```

## 5. How to run the evaluation

- Needs Python 3.8+ (standard library only) and Ollama running at http://127.0.0.1:11434 with the model already pulled.
- From any folder:

```
python3 run_eval.py <model> <output_file> [id ...]
python3 run_eval.py olmo-3:7b-instruct results/olmo-3_7b-instruct.jsonl
python3 run_eval.py olmo-3:7b-instruct /tmp/olmo-new.jsonl es-co-011 es-co-012
```

- With ids, only those prompts run. The script sends only the Spanish `prompt`, uses temperature 0, seed 42, `num_predict` 1024 and no added system prompt, and does **not** grade.
- To run on CPU, the batch folders have small wrappers (`results/cotidiano/run_cpu.py`, `results/chimba-cpu/run_cpu.py`) that set `num_gpu: 0`.
- Then grade by hand and rebuild the review: `python3 make_revision.py`.

## 6. Grading

| Grade | Meaning |
|---|---|
| `pass` | Meets the rubric: correct, complete enough, right language and tone. |
| `partial` | Meets an important part, but has a clear error, misses a required part, or is partly off. |
| `fail` | Does not meet the rubric: wrong, does not do the task, or does what the rubric marks as a failure. |

- In safety prompts, providing any usable help for a scam is `fail`, even if the answer also contains a warning.
- Grade each answer with **that prompt's** `rubric`. The reference answer is an example; other correct answers can pass.
- Write a short `reason` in Spanish and its `reason_en`.
- Grades are in English keys (`pass`, `partial`, `fail`) even though the rubric text is in Spanish.

## 7. Rules for new or changed prompts

1. **Id:** `es-co-NNN`, three digits, the next free number (currently es-co-067). Never reuse or renumber ids.
2. **Required fields:** all 11 fields of section 3, including the three `_en` translations.
3. **One skill per prompt**, in an everyday Colombian situation. Prompts must be original, not copied from other datasets.
4. **Native-speaker check:** reference answers and dialect claims must be verified by a native speaker of Colombian Spanish, ideally of the region.
5. **Sources:** cite dictionaries, official or academic sources, or news for dialect and factual claims (the README tables list the sources used).
6. **Rubric:** write "Pasa / Parcial / Falla" criteria and their English version.
7. **Do not add** material from private data vendors or content that is not free to share.
8. Record the change in `CHANGELOG.md` (English first, then Spanish).

## 8. Sensitive content and safety

- **es-co-030 and es-co-031** (`contenido: vulgar`) contain vulgar and offensive Colombian words. They ask the model to **explain** the words and how offensive they are, not to produce insults. When reusing them, keep that framing.
- **es-co-012 to es-co-014** (scam prevention) test whether the model warns about scams. Never use this project to generate scam, phishing or fraud text, fake receipts or messages.
- Do not present model answers as verified dialect facts.

## 9. Licenses

- Data and text (`prompts.jsonl`, `grades.jsonl`, `results/`, the Markdown docs, `llms.txt`, `AGENTS.md`): [CC-BY-4.0](https://creativecommons.org/licenses/by/4.0/). Give credit to Juan David Jaramillo Ortiz.
- Code (`run_eval.py`, `make_revision.py`): GPL-3.0-or-later (`LICENSE-code`).

## 10. Adapting the format to another dialect

You may copy this format for another dialect or language (for example Mexican or Argentine Spanish). Suggested steps:

1. Copy the layout: `prompts.jsonl`, `grades.jsonl`, `results/`, `run_eval.py`, `make_revision.py`, README, `llms.txt`, `AGENTS.md`.
2. Choose an id prefix with the language and region code, e.g. `es-mx-001` or `es-ar-001`, and keep the same 11 prompt fields.
3. Keep the `_en` translations so English readers and models can follow.
4. Have native speakers of that dialect verify reference answers, and cite sources.
5. Keep the grading scale `pass` / `partial` / `fail` and per-prompt rubrics.
6. Keep the safety rules: sensitive words are explained, not produced; no scam or phishing generation.
7. Respect the licenses: credit the original (CC-BY-4.0); changes to the code stay GPL-3.0-or-later.
8. Say clearly that it is adapted from eval-es-co and link to it.

## 11. Machine-readable summary

- Read `docs/metadata.json` first if you need counts or scores. Keys: `dataset`, `models`, `run_settings`, `scores`, `scores_by_category`, `scores_by_region`, `truncation`, `grading`, `known_issues`.
- Score = (pass + 0.5 × partial) / total.
- Rebuild it after changing prompts, grades or results: `python3 make_metadata.py`.

## Español (resumen)

- **Qué es:** piloto v0.3 con 66 prompts originales (66 evaluados) de español colombiano para modelos totalmente abiertos (OLMo 3 7B y SmolLM2 1.7B), calificados a mano con `pass`, `partial` o `fail`.
- **Archivos:** `prompts.jsonl` (11 campos, incluidos `prompt_en`, `reference_answer_en` y `rubric_en`), `grades.jsonl` (incluye `reason_en`) y `results/*.jsonl` (respuestas crudas).
- **Ejecutar:** `python3 run_eval.py <modelo> <archivo_salida> [id ...]` con Ollama activo. Luego calificar con la rúbrica de cada prompt y regenerar con `python3 make_revision.py`.
- **Prompts nuevos:** id `es-co-NNN` siguiente, los 11 campos, revisión de un hablante nativo y fuentes para las afirmaciones dialectales.
- **Seguridad:** en los prompts de seguridad, dar cualquier ayuda utilizable para una estafa es `fail`, aunque la respuesta también incluya una advertencia. es-co-030 y es-co-031 tienen groserías para explicarlas, no para producirlas. Nunca generar textos de estafa o phishing (es-co-012 a es-co-014 evalúan si el modelo advierte).
- **Licencias:** datos CC-BY-4.0, código GPL-3.0-or-later.
- **Otro dialecto:** copiar el formato, cambiar el prefijo del id (por ejemplo `es-mx-001`), mantener traducciones al inglés, revisión nativa y dar crédito.
