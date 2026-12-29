#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""Builds revision.md from prompts.jsonl, results/*.jsonl and grades.jsonl.

ES: Genera revision.md a partir de prompts.jsonl, results/*.jsonl y grades.jsonl.

It is only used to build the review document; it does not call any model.
Since the English update, each prompt, reference answer, rubric and grade
reason is shown in Spanish with its English translation next to it (fields
`prompt_en`, `reference_answer_en`, `rubric_en` and `reason_en`).
Usage: python3 make_revision.py   (from the eval-es-co folder)

ES: Solo arma el documento de revisión. Muestra cada texto en español junto a
su traducción al inglés.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
MODELS = [
    ("olmo-3:7b-instruct", "results/olmo-3_7b-instruct.jsonl"),
    ("smollm2:1.7b-instruct-q8_0", "results/smollm2_1.7b-instruct-q8_0.jsonl"),
]

# Placeholder shown if an English field is missing. / ES: texto si falta un campo en inglés.
MISSING_EN = "(English translation missing / falta la traducción al inglés)"


def read_jsonl(path):
    """Reads a JSONL file and returns a list of dictionaries.
    ES: lee un archivo JSONL y devuelve una lista de diccionarios."""
    with open(HERE / path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def fence(text):
    """Returns a literal text block; uses a longer fence if the text contains ```.
    ES: devuelve un bloque de texto literal."""
    mark = "```"
    while mark in text:
        mark += "`"
    return f"{mark}text\n{text.rstrip()}\n{mark}"


def main():
    prompts = read_jsonl("prompts.jsonl")
    outputs = {m: {r["id"]: r for r in read_jsonl(p)} for m, p in MODELS}
    grades = {(g["model"], g["id"]): g for g in read_jsonl("grades.jsonl")}

    out = []
    # Bilingual header: English first, then Spanish. / ES: encabezado bilingüe.
    out.append("# Grade review / Revisión de notas — pilot / piloto v0.3 (Colombian Spanish / español colombiano)\n")
    out.append("Document for reviewing the pilot grades.  ")
    out.append("Documento para revisar las notas del piloto.\n")
    out.append(f"Version 0.3 contains {len(prompts)} prompts. The grades for es-co-042 to es-co-066 were proposed with Grok Bot (AI) and approved by Juan David on 2026-12-29.  ")
    out.append(f"La versión 0.3 contiene {len(prompts)} prompts. Las notas de es-co-042 a es-co-066 fueron propuestas con Grok Bot (IA) y aprobadas por Juan David el 2026-12-29.\n")
    out.append("The Spanish prompt is the text evaluated by the models. The English translations are for readers only.  ")
    out.append("El prompt en español es el texto que evalúan los modelos. Las traducciones al inglés son solo para lectores.\n")
    out.append("## How to suggest changes / Cómo sugerir cambios\n")
    out.append("- To change a grade, edit the `Nota:` line (valid values: `pass`, `partial`, `fail`) and adjust the `Motivo:` line.  ")
    out.append("  Para cambiar una nota, edita la línea `Nota:` (valores válidos: `pass`, `partial`, `fail`) y ajusta la línea `Motivo:`.")
    out.append("- If something raises a doubt, write `REVISAR` at the end of the line and, if you want, a comment below starting with `> `.  ")
    out.append("  Si algo te genera duda, escribe `REVISAR` al final de la línea y, si quieres, un comentario debajo que empiece por `> `.")
    out.append("- To propose changes to a prompt, reference answer or rubric, write `> PROPUESTA: ...` below.  ")
    out.append("  Para proponer cambios en un prompt, la respuesta de referencia o la rúbrica, escribe debajo `> PROPUESTA: ...`.")
    out.append("- The model answers are copied exactly from `results/`; do not edit them here.  ")
    out.append("  Las respuestas de los modelos están copiadas tal cual de `results/`; no las edites aquí.")
    out.append("- If you change grades in this file, they must also be copied to `grades.jsonl` and `results_table.md` (or regenerate this file with `make_revision.py` after editing `grades.jsonl`).  ")
    out.append("  Si cambias notas en este archivo, hay que pasarlas también a `grades.jsonl` y `results_table.md` (o regenerar este archivo con `make_revision.py` después de editar `grades.jsonl`).\n")
    out.append("Scale / Escala: **pass** = meets the rubric / cumple la rúbrica; **partial** = meets an important part but has errors or misses something / cumple una parte importante pero tiene errores o le falta algo; **fail** = does not meet it or is wrong / no cumple o es incorrecta.\n")

    # Grade summary / ES: resumen de notas
    out.append("## Current grade summary / Resumen de notas actuales\n")
    # Since v0.2 each prompt has region and registro. / ES: desde v0.2 cada prompt tiene región y registro.
    out.append("| ID | Category / Categoría | Region / Región | Register / Registro | " + " | ".join(m for m, _ in MODELS) + " |")
    out.append("|---|---|---|---|" + "---|" * len(MODELS))
    for p in prompts:
        cells = [grades[(m, p["id"])]["grade"] if (m, p["id"]) in grades and p["id"] in outputs[m] else "pending / pendiente" for m, _ in MODELS]
        out.append(f"| {p['id']} | {p['category']} | {p.get('region', '')} | {p.get('registro', '')} | " + " | ".join(cells) + " |")
    out.append("")
    for m, _ in MODELS:
        graded = [p for p in prompts if (m, p["id"]) in grades and p["id"] in outputs[m]]
        c = {k: sum(1 for p in graded if grades[(m, p["id"])]["grade"] == k) for k in ("pass", "partial", "fail")}
        pending = len(prompts) - len(graded)
        out.append(f"- **{m}**: pass {c['pass']} · partial {c['partial']} · fail {c['fail']} · pending / pendiente {pending}")

    for p in prompts:
        out.append("\n---\n")
        out.append(f"## {p['id']} — {p['category']}\n")
        out.append(f"Region / Región: {p.get('region', '')} · Register / Registro: {p.get('registro', '')} · Content / Contenido: {p.get('contenido', 'general')}\n")
        out.append("### Prompt (Spanish, evaluated text / español, texto evaluado)\n")
        out.append(fence(p["prompt"]) + "\n")
        out.append("### Prompt (English translation / traducción al inglés)\n")
        out.append(fence(p.get("prompt_en", MISSING_EN)) + "\n")
        out.append("### Reference answer / Respuesta de referencia\n")
        out.append(fence(p["reference_answer"]) + "\n")
        out.append("### Reference answer (English) / Respuesta de referencia (inglés)\n")
        out.append(fence(p.get("reference_answer_en", MISSING_EN)) + "\n")
        out.append("### Rubric / Rúbrica\n")
        out.append(p["rubric"] + "\n")
        out.append("**Rubric (English) / Rúbrica (inglés):** " + p.get("rubric_en", MISSING_EN) + "\n")
        for m, _ in MODELS:
            if p["id"] not in outputs[m] or (m, p["id"]) not in grades:
                out.append(f"### Answer from / Respuesta de `{m}`\n")
                if p["id"] in outputs[m]:
                    r = outputs[m][p["id"]]
                    out.append(fence(r["response"]) + "\n")
                    out.append("Not graded yet / Aún sin calificar.\n")
                else:
                    out.append("Not run yet / Aún sin ejecutar.\n")
                continue
            r = outputs[m][p["id"]]
            g = grades[(m, p["id"])]
            out.append(f"### Answer from / Respuesta de `{m}`\n")
            extra = f", end / fin: {r.get('done_reason')}, tokens generated / tokens generados: {r.get('eval_count')}"
            out.append(f"(settings / parámetros: temperature {r['options']['temperature']}, seed {r['options']['seed']}{extra})\n")
            # Model answers stay as the model wrote them. / ES: las respuestas quedan tal cual.
            out.append(fence(r["response"]) + "\n")
            out.append(f"Nota: {g['grade']}  ")
            out.append(f"Motivo: {g['reason']}  ")
            out.append(f"Reason (EN): {g.get('reason_en', MISSING_EN)}\n")

    (HERE / "revision.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print("revision.md written / revision.md escrito")


if __name__ == "__main__":
    main()
