# v0.3 run: 5 new prompts / Corrida v0.3: 5 prompts nuevos

- Date: 2026-12-29, about 09:52 (America/Bogota, UTC-5)
- Branch: v0.3-borrador (local).
- Ollama 0.40.18 on http://127.0.0.1:11434. The system service was stopped; a temporary user instance was started with the same models folder (/usr/share/ollama/.ollama/models) and stopped afterwards.
- Models: olmo-3:7b-instruct (digest ea72df8c85d7, Q4_K_M), smollm2:1.7b-instruct-q8_0 (digest cef4a1e09247). Both 100% GPU on the AMD Radeon RX 9070.
- Settings: temperature 0, seed 42, num_predict 1024, no custom system prompt (run_eval.py defaults).
- Command: python3 run_eval.py <model> results/borrador-v03/<file>.jsonl es-co-042 es-co-043 es-co-044 es-co-045 es-co-046
- Grades in grades-propuestos-ia.jsonl were proposed by AI (Grok Bot) and approved by Juan David on 2026-12-29. They were added to grades.jsonl, and the answers were copied into the main result files.
- ES: las notas fueron propuestas con IA (Grok Bot) y aprobadas por Juan David el 2026-12-29.
