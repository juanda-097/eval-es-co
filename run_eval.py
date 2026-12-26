#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# SPDX-License-Identifier: GPL-3.0-or-later
"""Runs the prompts of the Colombian Spanish pilot on an Ollama model.

ES: Ejecuta los prompts del piloto de español colombiano en un modelo de Ollama.

Purpose
-------
Sends the prompts in `prompts.jsonl`, one by one, to a model served by Ollama
on the same computer, and saves the raw answers in a JSONL file. The answers
are graded by hand afterwards with each prompt's rubric; this script does not
grade anything. Only the Spanish `prompt` field is sent to the model; the
English translation fields (`prompt_en`, etc.) are for readers only.

ES: Envía los prompts a Ollama y guarda las respuestas crudas. Solo se envía
el campo `prompt` en español; los campos `_en` son solo para lectores.

Part of the pilot v0.1 "Evaluation of fully open models in Colombian Spanish",
by Juan David (Hugging Face: juanda097, GitHub: juanda-097).

Requirements
------------
- Python 3.8 or newer. It only uses the standard library (json, sys, time,
  urllib), so no packages need to be installed.
- Ollama running at http://127.0.0.1:11434 (default port).
- The model already downloaded, for example:
      ollama pull olmo-3:7b-instruct
      ollama pull smollm2:1.7b-instruct-q8_0

How to run it
-------------
From any folder (paths are computed from the script's location, so it works
even if the project is moved, for example to ~/MEGA/IA-Abierta/eval-es-co):

    python3 run_eval.py <model> <output_file> [id ...]

If one or more ids are given (for example es-co-011 es-co-012), only those
prompts are run. This way, in a new version, only the new or changed prompts
can be run without repeating the others.

Example:

    python3 run_eval.py olmo-3:7b-instruct results/olmo-3_7b-instruct.jsonl

Input
-----
- prompts.jsonl: one JSON object per line with, at least, the fields "id" and
  "prompt". The other fields (category, reference_answer, rubric, *_en) are
  ignored.

Output
------
- The given file, in JSONL format, with one record per prompt:
    id           prompt identifier (e.g. "es-co-001")
    model        model tag used
    options      generation parameters sent to Ollama
    response     text of the model's answer
    thinking     internal reasoning, if the model returns it (otherwise null)
    done_reason  why it ended: "stop" (finished by itself) or "length" (hit the limit)
    eval_count   number of generated tokens
    seconds      request time, in seconds
- On screen, one progress line per prompt.

Generation parameters and why
-----------------------------
- temperature = 0: the model always picks the most likely token, so the answer
  is as deterministic as possible and the test can be repeated.
- seed = 42: fixes the random seed. With temperature 0 it hardly matters, but
  it is recorded in case someone repeats the test with another temperature.
- num_predict = 1024: maximum number of tokens generated per answer. Enough
  for long answers, and it stops a model that gets stuck in a loop.
- No added system prompt: each model's default system prompt is used, to
  evaluate the model as it is distributed.
- keep_alive = "2m": the model stays loaded for 2 minutes after each request,
  so it is not reloaded between prompts and memory is freed soon afterwards.
"""

import json
import sys
import time
import urllib.request
from pathlib import Path

# Folder where this script lives. Using it as the base avoids depending on the
# folder the command is launched from.
# ES: carpeta del script, usada como base para las rutas.
BASE_DIR = Path(__file__).resolve().parent

# Address of the local Ollama API (default port 11434).
# ES: dirección de la API local de Ollama.
OLLAMA_URL = "http://127.0.0.1:11434/api/chat"

# Prompts file, next to this script.
# ES: archivo de prompts.
PROMPTS_FILE = BASE_DIR / "prompts.jsonl"

# Generation parameters (see the explanation in the module docstring).
# ES: parámetros de generación.
OPTIONS = {"temperature": 0, "seed": 42, "num_predict": 1024}

# Maximum wait time per answer, in seconds.
# ES: tiempo máximo de espera por respuesta.
TIMEOUT_SECONDS = 600


def read_prompts(path):
    """Reads a JSONL file of prompts. / ES: lee un archivo JSONL de prompts.

    Args:
        path: path of the JSONL file.

    Returns:
        List of dictionaries, one per prompt, in file order.
    """
    prompts = []
    with open(path, encoding="utf-8") as f:
        for line in f:
            # Skip empty lines to tolerate trailing newlines.
            # ES: se saltan las líneas vacías.
            if line.strip():
                prompts.append(json.loads(line))
    return prompts


def ask_model(model, prompt):
    """Sends a prompt to Ollama and returns the decoded reply.
    ES: envía un prompt a Ollama y devuelve la respuesta.

    Args:
        model: model tag in Ollama (e.g. "olmo-3:7b-instruct").
        prompt: prompt text sent as the user message.

    Returns:
        Dictionary with the JSON reply from Ollama's /api/chat API.
    """
    body = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "stream": False,  # One complete reply, not a stream of parts. / ES: una sola respuesta completa.
        "options": OPTIONS,
        "keep_alive": "2m",
    }
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(request, timeout=TIMEOUT_SECONDS) as response:
        return json.loads(response.read())


def make_record(prompt_id, model, reply, seconds):
    """Builds the record saved for one prompt. / ES: arma el registro de un prompt.

    Args:
        prompt_id: prompt identifier.
        model: model tag.
        reply: Ollama reply returned by ask_model().
        seconds: request duration.

    Returns:
        Dictionary ready to be written as one JSON line.
    """
    message = reply.get("message", {})
    return {
        "id": prompt_id,
        "model": model,
        "options": OPTIONS,
        "response": message.get("content", ""),
        "thinking": message.get("thinking"),
        "done_reason": reply.get("done_reason"),
        "eval_count": reply.get("eval_count"),
        "seconds": round(seconds, 1),
    }


def select_prompts(prompts, ids):
    """Filters the prompt list by identifier. / ES: filtra los prompts por id.

    Args:
        prompts: list of prompts read from prompts.jsonl.
        ids: list of requested ids. If empty, all prompts are returned.

    Returns:
        List of selected prompts, in file order.

    Raises:
        ValueError if any requested id does not exist.
    """
    if not ids:
        return prompts
    known = {p["id"] for p in prompts}
    missing = [i for i in ids if i not in known]
    if missing:
        raise ValueError("Ids not found in prompts.jsonl / Id no encontrados en prompts.jsonl: " + ", ".join(missing))
    wanted = set(ids)
    return [p for p in prompts if p["id"] in wanted]


def resolve_output(path):
    """Turns the output path into an absolute path if it is relative.
    ES: convierte la ruta de salida en absoluta si es relativa.

    Relative paths are interpreted relative to the script's folder, not the
    current folder.
    """
    p = Path(path)
    return p if p.is_absolute() else BASE_DIR / p


def main(argv):
    """Entry point: goes through the prompts, queries the model and saves everything.
    ES: punto de entrada.

    Args:
        argv: list of command-line arguments (without the script name).
              The first two are required (model and output file);
              the following ones, optional, are prompt ids.

    Returns:
        0 if everything went well, 2 if arguments are missing or an id does not exist.
    """
    if len(argv) < 2:
        print("Usage / Uso: python3 run_eval.py <model> <output_file> [id ...]", file=sys.stderr)
        return 2
    model, out_path = argv[0], resolve_output(argv[1])

    try:
        prompts = select_prompts(read_prompts(PROMPTS_FILE), argv[2:])
    except ValueError as err:
        print(err, file=sys.stderr)
        return 2
    with open(out_path, "w", encoding="utf-8") as out:
        for prompt in prompts:
            start = time.time()
            # Only the Spanish prompt is evaluated. / ES: solo se evalúa el prompt en español.
            reply = ask_model(model, prompt["prompt"])
            record = make_record(prompt["id"], model, reply, time.time() - start)

            # ensure_ascii=False keeps accents and «» as they are, for easy reading.
            # ES: conserva tildes y «» tal cual.
            out.write(json.dumps(record, ensure_ascii=False) + "\n")
            # Each line is saved right away, in case the run is interrupted.
            # ES: se guarda cada línea al momento.
            out.flush()

            print(record["id"], record["done_reason"], record["eval_count"],
                  record["seconds"], flush=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
