#!/usr/bin/env python3
# Runs prompts on CPU (num_gpu: 0), with the same settings as run_eval.py.
# ES: ejecuta prompts en CPU (num_gpu: 0), con los mismos parámetros que run_eval.py.
# Used because another model (pplx-decider:27b) was occupying the GPU.
import json, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
import run_eval as r
r.OPTIONS = dict(r.OPTIONS, num_gpu=0)
model, out_path = sys.argv[1], sys.argv[2]
prompts = r.select_prompts(r.read_prompts(r.PROMPTS_FILE), sys.argv[3:])
with open(r.resolve_output(out_path), 'w', encoding='utf-8') as out:
    for p in prompts:
        t = time.time()
        rec = r.make_record(p['id'], model, r.ask_model(model, p['prompt']), time.time() - t)
        out.write(json.dumps(rec, ensure_ascii=False) + '\n'); out.flush()
        print(rec['id'], rec['done_reason'], rec['eval_count'], rec['seconds'], flush=True)
