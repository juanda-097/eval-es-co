# v0.3 run, batch 2: es-co-047 to es-co-066 / Corrida v0.3, tanda 2: es-co-047 a es-co-066

- Date: 2026-12-29, 11:14 to 11:19 (America/Bogota, UTC-5)
- Branch: v0.3-borrador (local).
- prompts.jsonl: 66 prompts. es-co-066 ("tramitador" and "traspaso") was approved by Juan David and appended before this run.
- GPU before the run: AMD Radeon RX 9070 (0000:03:00.0), about 60 MB of 17.1 GB VRAM in use. No other process used the GPU during the run.
- Ollama 0.40.18, temporary user instance on http://127.0.0.1:11434, using the system models folder. Environment: ROCR_VISIBLE_DEVICES=0, HIP_VISIBLE_DEVICES=0, OLLAMA_VULKAN=0. Backend: ROCm (gfx1201), RX 9070, 15.9 GiB available. The server log is kept privately and is not published, because it contains local paths.
- Models: olmo-3:7b-instruct (digest ea72df8c85d7, Q4_K_M), 100% GPU, 33/33 layers offloaded to ROCm0. smollm2:1.7b-instruct-q8_0 (digest cef4a1e09247), 100% GPU, 25/25 layers offloaded to ROCm0.
- Settings: temperature 0, seed 42, num_predict 1024, no custom system prompt (run_eval.py defaults).
- Commands:
  - python3 run_eval.py olmo-3:7b-instruct results/borrador-v03-tanda2/olmo-3_7b-instruct.jsonl es-co-047 ... es-co-066
  - python3 run_eval.py smollm2:1.7b-instruct-q8_0 results/borrador-v03-tanda2/smollm2_1.7b-instruct-q8_0.jsonl es-co-047 ... es-co-066
- Output: 20 answers per model. OLMo hit the 1024-token limit (done_reason "length") on es-co-047, 049, 050, 053, 058, 061, 063 and 064. SmolLM2 hit it on es-co-062 (repetition loop).
- After the run, the models were unloaded and the temporary Ollama was stopped.
- grades-propuestos-ia.jsonl: 40 grades proposed by AI (Grok Bot) and approved by Juan David on 2026-12-29. They were added to grades.jsonl, and the answers were copied into the main result files.
- ES: notas propuestas con ayuda de IA (Grok Bot) y aprobadas por Juan David el 2026-12-29. Se agregaron a grades.jsonl y las respuestas se copiaron a los archivos principales de resultados.
