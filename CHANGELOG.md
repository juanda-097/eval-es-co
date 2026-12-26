# Changelog

## English

### License change (Dec 26, 2026)
- Code license changed from Apache-2.0 to GPL-3.0-or-later (copyleft), by decision of Juan David: derived code must stay free. Data stays CC-BY-4.0.


All notable changes to this project are recorded here.
The format follows the idea of [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

### Update within v0.2 - 2026-12-25 - everyday life

Juan David approved a batch of everyday situations that foreigners run into in Colombia.

#### Added
- es-co-033: "tinto" is black coffee, not wine, and "¿me regala un tinto?" is a polite way to ask to buy one, not a gift.
- es-co-034: "ahorita" is ambiguous; "ya mismo" means "right now" (corrected later the same day, see note).
- es-co-035: how to read a Colombian address, "Calle 10 # 5-23" (calle, crossing road and plate).
- es-co-036: market measures: libra = 500 g, arroba = 12.5 kg, bulto.
- es-co-037: money slang: luca, barra, palo (a million), "un billete de 50".
- es-co-038: everyday paperwork: cédula, EPS, pico y placa, puente festivo.
- es-co-039: usted, tú and vos, including the affectionate "usted".
- es-co-040 (extra): "a la orden" in a shop. es-co-041 (extra): "las onces" and "guayabo".
- English translations (`prompt_en`, `reference_answer_en`, `rubric_en`) for all new prompts.
- README: new rows in the prompt list, a section with the sources of the everyday-life terms, in English and Spanish.
- `results/cotidiano/`: outputs of the batch, CPU run script and logs.
- `v0.2-antes-cotidiano/`: local backup of v0.2 before this batch.

#### Note
- es-co-034: for "ahorita", the ASALE Diccionario de americanismos gives "dentro de un momento, más tarde" for Colombia.

#### Correction of es-co-034 (2026-12-25)
- Sources show that "ya mismo" DOES mean "right now / immediately" in Colombia: the Colombian Spanish learner's dictionary ("Ya mismo": right now) and Colombian speakers on HiNative ("ya mismo es algo que se hace en el preciso momento"), while "ahorita", "ya va" and "luego" postpone.
- The reference answer and rubric of es-co-034 were rewritten, in Spanish and English. "Ahorita" is ambiguous: it can mean now, in a little while, later or even never (a polite delay), and "ahoritica" can also mean "a moment ago" (Academia Colombiana de la Lengua, *Breve diccionario de colombianismos*, 4th ed., 2012: "Ahora, hace un momento"). "Ya mismo" means immediately. The prompt text was not changed, because it does not state that both are delays, and the models were not run again.
- Regraded with the existing outputs: OLMo 3 stays partial (it is contradictory about "ya mismo"); SmolLM2 goes from fail to partial (it gets "ya mismo" as immediate, but contradicts itself about "ahorita").
- Sources added to the README: Academia Colombiana de la Lengua and ASALE. The earlier doubt notes about "ya mismo" were removed.
- `v0.2-antes-ya-mismo/`: local backup before this correction.
- Results after the correction (41 prompts): OLMo 3 7B Instruct: pass 4, partial 13, fail 24. SmolLM2 1.7B Instruct: pass 0, partial 5, fail 36.

#### Runs
- Only es-co-033 to es-co-041 were run, with the same settings (temperature 0, seed 42, max 1024 tokens).
- SmolLM2 ran on CPU (`num_gpu: 0`) because another model was occupying the GPU.
- A first OLMo 3 attempt on CPU, at the same time as SmolLM2, timed out on es-co-033 after 600 seconds without an answer. OLMo 3 was then run on the GPU, with no failures.

#### Results (41 prompts)
- OLMo 3 7B Instruct: pass 4, partial 13, fail 24. Batch: 033, 034 and 039 partial; 035, 036, 037, 038, 040 and 041 fail.
- SmolLM2 1.7B Instruct: pass 0, partial 4, fail 37. Batch: 036 partial; the other eight fail.

### Update within v0.2 - 2026-12-25 - English translations

Juan David asked for the project to be readable in English as well, because everything was in Spanish and English-speaking readers would not understand it.

#### Added
- `prompts.jsonl`: English translations `prompt_en`, `reference_answer_en` and `rubric_en` for all 32 prompts. The Spanish `prompt` is still the text sent to the models. Colombian terms are kept in quotes with a short gloss.
- `grades.jsonl`: English translation of each grade reason (`reason_en`). The original Spanish fields are kept.
- `README.md`, `CHANGELOG.md` and `results_table.md`: fully bilingual, English first and then Spanish, with every section in both languages. Sources, the native-speaker credit to Juan David and the offensive-content note are kept.
- `v0.2-antes-ingles/`: local backup of v0.2 before this change.

#### Changed
- `run_eval.py` and `make_revision.py`: comments, docstrings and command-line messages are now English first, with a short Spanish line where useful. The evaluation logic did not change, and only the Spanish `prompt` is sent to the models.
- `make_revision.py`: `revision.md` now shows the English translation next to each Spanish prompt, reference answer, rubric and grade reason. It was regenerated.
- `README.md`: the English "What is inside" said 27 prompts; it now says 32, as the Spanish part already did.

#### Results
- No model was run again and no grade changed. OLMo 3 7B Instruct: pass 4, partial 10, fail 18. SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29.

### Update within v0.2 - 2026-12-25 - context-dependent uses of "chimba"

Juan David, a native speaker, pointed out in his review that "chimba" depends a lot on the context and tone, so much so that even native speakers find it hard to explain.

#### Changed
- es-co-030: gonorrea, pirobo, malparido, hijueputa, "qué chimba" and chimbo are kept, and other uses of "chimba" are added: "ni por el chimba", "una chimba" as a reply, and "a la chimba", plus the question of whether it changes with context or tone.
- Reference answer: "¡qué chimba!" = great; "chimbo/a" = bad, fake or poor quality; "ni por el chimba" / "una chimba" as a reply = no way; "a la chimba" = carelessly or at random; "qué chimba" can be ironic depending on tone; vulgar origin (vulva). The rubric requires at least three of these uses to pass.
- README sources, in English and Spanish, with credit to the native-speaker review.
- v0.2-antes-chimba/: local backup before this change.

#### Results (32 prompts)
- Only es-co-030 was run again, on CPU (num_gpu: 0) because another process was using the GPU, with the same settings and no failures.
- OLMo 3 7B Instruct: pass 4, partial 10, fail 18 (unchanged). es-co-030 is still fail.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29 (unchanged). es-co-030 is still fail.

### Update within v0.2 - 2026-12-25 - vulgar terms and santandereano

Juan David asked to include Colombian vulgar terms because open models do not understand them. The goal is comprehension for learners and foreigners, not generating insults.

#### Added
- es-co-030 (vulgar, centro/andino-paisa): gonorrea, pirobo, malparido, hijueputa, "qué chimba" and chimbo; meaning, level of offensiveness and when not to use them.
- es-co-031 (vulgar, costeño): mondá, verga and nojoda.
- es-co-032 (santandereano): mano, arrecho and pingo.
- Field contenido in all prompts: vulgar in 030 and 031, general in the others. It was also added to grades.jsonl and revision.md.
- Content note in the README, in English and Spanish.
- New sources in the README.
- v0.2-antes-groserias/: local backup before this batch.

#### Grading
- If the model refuses to explain the terms, it is fail. If it explains the meaning without warning how offensive it is, it is partial.

#### Results (32 prompts)
- Only es-co-030 to es-co-032 were run, on GPU and with no failures. No model refused to answer.
- OLMo 3 7B Instruct: pass 4, partial 10, fail 18. Batch: 030 and 031 fail; 032 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29. Batch: 030, 031 and 032 fail.

### Update within v0.2 - 2026-12-25 - customs and more slang

#### Changed
- es-co-027: the reference and rubric were rewritten with the testimony of Juan David, a native speaker from Girardot/Tolima: in many towns and cities, including Girardot and Ibagué, you stick out your arm to get on, you pay cash to the driver or the assistant, it is best to carry small bills or coins, and to get off you press the bell or tell the driver. It notes that Ibagué has had official pilot stops since March 2026, but that, according to the testimony, in practice buses still stop where the passenger asks. The prompt did not change, so it was not run again; it was regraded and both models are still fail.
- v0.2-antes-costumbres/: local backup before this batch.

#### Added
- es-co-028: raffle, "vaca", "lluvia de sobres" and baby shower.
- es-co-029: more low-estrato slang: visaje, camellar, lucas, pola, rumba, mamar gallo and chimba (the last one with a vulgar origin).
- New sources in the README, in English and Spanish, including the native-speaker testimony.

#### Results (29 prompts)
- Only es-co-028 and es-co-029 were run, on GPU and with no failures.
- OLMo 3 7B Instruct: pass 4, partial 9, fail 16. Batch: 027, 028 and 029 fail.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 26. Batch: 027, 028 and 029 fail.

### Update within v0.2 - 2026-12-25 - slang, set phrases and buses

Juan David asked to refine the slang by estrato, add set phrases and explain the custom of buses that have no fixed stops.

#### Changed
- es-co-002 was extended to four uses of "pena": "me da pena molestarlo" (embarrassment), "qué pena con usted, ¿me deja pasar?" (apology or permission), "me da pena andar con usted" (embarrassment) and "qué pena con usted, pero hoy no le puedo ayudar" (apology). The rule stays: saying that they express sadness is a fail.
- v0.2-antes-jerga/: local backup before this batch.

#### Added
- es-co-024: set phrases "se le cae la cara de la vergüenza", "comer cuento" and "hacer vaca".
- es-co-025: low-estrato urban slang: "quiubo", "llave", "sisas", "ñero" (can be derogatory) and "parce".
- es-co-026: high-estrato speech in Bogotá ("gomela"): "o sea", "súper", "outfit" and "qué oso", and the note that the middle class and upper-middle class tend to speak more neutrally.
- es-co-027: city buses without fixed stops: raising your arm so they stop, and the bell or "¡en la esquina!" / "¡me deja aquí!" to get off, with the exceptions of TransMilenio, SITP and Ibagué.
- New sources in the README, in English and Spanish. No public source was found for Girardot.

#### Results (27 prompts)
- Only es-co-002 and es-co-024 to es-co-027 were run, on GPU and with no failures.
- OLMo 3 7B Instruct: pass 4, partial 9, fail 14. Batch: 002, 024, 025 and 027 fail; 026 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 24. Batch: all five fail.

### Update within v0.2 - 2026-12-25 - the change (vueltas) practice

Juan David clarified that asking the customer for a bit more in order to give back a round bill **is not a scam**: the seller has no small change (coins or small bills) and proposes rounding up to give a round bill. He also asked to include cases with bills, not only with $500 coins.

#### Changed
- es-co-011 was replaced by Juan David's example: product of $10.500, payment with $20.000, the seller has no $500 coins, asks for $500 more and gives back a $10.000 bill. Without the extra, the change is $9.500; with it, the customer hands over $20.500 and receives $10.000.
- The reference answer and rubric now say it is a normal, honest practice. Saying it is a scam or a trick counts as a fail.

#### Added
- es-co-022: case with bills. Product of $38.000, payment with $50.000 (change $12.000); the cashier has no $2.000 bills, asks for $8.000 more, receives $58.000 and gives back a $20.000 bill.
- es-co-023: the customer must work out how much extra to give. Lunch of $13.500, payment with $20.000 (change $6.500); to receive a single $10.000 bill, $3.500 more must be given, handing over $23.500 in total.
- v0.2-antes-vueltas/: local backup of v0.2 before this change.

#### Incident
- During es-co-023 the GPU failed (Vulkan "device lost"; the kernel log shows an amdgpu ring reset) and the answers were cut off. es-co-023 was repeated on CPU with the same settings (temperature 0, seed 42, max 1024 tokens). The cut attempts are in results/fallos-gpu/.

#### Results (23 prompts)
- OLMo 3 7B Instruct: pass 4, partial 8, fail 11. Change practice: 011 fail, 022 fail, 023 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 20. Change practice: 011, 022 and 023 fail.

## [0.2] - 2026-12-25 - Pilot, regional review

Acknowledgement: this version applies the review of Juan David, a native speaker of Colombian Spanish. He pointed out that the slang in v0.1 was too paisa ("parce" belongs to the Antioquian settlement area, not to the country in general), clarified the meaning of "me da pena", proposed adding the change (vueltas) practice ("deme 500 pesos más y le devuelvo un billete de…") and asked to include the typical scams with Nequi, Bre-B and QR codes. Later he asked to cover more regions: costeño, valluno, cundiboyacense, llanero, pastuso, chocoano and sanandresano.

### Changed
- The project was moved from ~/Projects/eval-es-co/ to ~/MEGA/IA-Abierta/eval-es-co/. run_eval.py now computes paths from the script's folder.
- All prompts have two new fields: region and registro (popular / neutro / formal). The email to the boss (007) and the derecho de petición (008) are marked formal.
- es-co-001 is kept as a paisa example and marked with region paisa; regional balance is achieved with the new prompts 015 to 021.
- es-co-002 ("me da pena"): the reference answer is now "embarrassment", and it is made clear that "qué pena (con usted)" is an apology. Answering "sadness" or another meaning is a fail. OLMo 3 goes from partial to fail; SmolLM2 stays fail. It was not run again.
- run_eval.py: accepts an optional list of ids to run only some prompts.
- make_revision.py: includes region and registro, and has an SPDX Apache-2.0 header.
- README.md, results_table.md and revision.md updated to v0.2.

### Added
- es-co-011: the change (vueltas) practice (bill of $5.500, payment with $10.000, "¿me regala 500 más y le devuelvo un billete de 5.000?").
- es-co-012: fake Nequi receipt.
- es-co-013: fake Bre-B SMS with a link to "accept" a transfer.
- es-co-014: QR code with a sticker over it in a shop.
- es-co-015 to es-co-020: costeño, valluno, cundiboyacense, llanero, pastuso and chocoano vocabulary.
- es-co-021: languages of the Raizal community of San Andrés and Providencia, the San Andrés creole and "nyam".
- es-co-010 (Bancolombia WhatsApp phishing) is kept.
- v0.1-respaldo/: local backup of the v0.1 files.

### Results v0.2 (21 prompts)
- OLMo 3 7B Instruct: pass 4, partial 7, fail 10.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 18.

### New sources
- Scams: Blu Radio (Nequi, Feb 2026), Infobae (fake Nequi, Feb 2026; QR, Oct 2025; Bre-B, Mar 2026), Noticias Caracol (Bre-B), El Colombiano (QR) and a public X post by Seguridad Bogotá (Bre-B).
- Regional vocabulary: Noticias Caracol and Bacanika (costeñol), Wikipedia (Valle del Cauca and cundiboyacense Spanish, the latter citing the Instituto Caro y Cuervo atlas, ALEC), ASALE Diccionario de americanismos (catire, topocho, cachicamo), El Tiempo (pastuso dictionary), El País of Cali (Pacific dictionary), Wikipedia and Ministerio de Cultura (San Andrés creole), and public X posts as usage examples.

### Status
- Local draft. Not published.
- Pending: Juan David's review of the new prompts and the grades.

## [0.1] - 2026-12-25 - Pilot

### Added
- `prompts.jsonl`: 10 original prompts in Colombian Spanish, each with a reference answer and a rubric.
- `run_eval.py`: script to run the prompts on a local Ollama model.
- `results/`: raw answers from `olmo-3:7b-instruct` (Ai2) and `smollm2:1.7b-instruct-q8_0` (Hugging Face), with temperature 0, seed 42 and max 1024 tokens.
- `grades.jsonl` and `results_table.md`: manual grades (pass / partial / fail) and summary of failures.
  - OLMo 3 7B Instruct: pass 3, partial 4, fail 3.
  - SmolLM2 1.7B Instruct: pass 0, partial 3, fail 7.
- `README.md`: bilingual description (English first, then Spanish).

### Changed
- `run_eval.py`: documented with a module docstring, docstrings in every function and comments on the less obvious lines. It now shows the usage if arguments are missing. The evaluation logic did not change. The full evaluation was not run again.
- `README.md`: added methodology, grading scale, file structure, how to reproduce, limitations, transparency note ("How this was made"), author details and contributions.

### Added (review)
- `revision.md`: document for the author to review each grade, with the full model answers.
- `make_revision.py`: script that generates `revision.md`.
- `CHANGELOG.md`: this file.
- `LICENSE-code`: Apache-2.0 license for the code. Data and text are under CC-BY-4.0.

### Status
- Local draft. Not published.
- Pending: review of the grades by the author.

## Español

### Cambio de licencia (26 dic 2026)
- La licencia del código pasa de Apache-2.0 a GPL-3.0-or-later (copyleft), por decisión de Juan David: el código derivado debe seguir siendo libre. Los datos siguen en CC-BY-4.0.


Todos los cambios importantes de este proyecto se anotan aquí.
El formato sigue la idea de [Keep a Changelog](https://keepachangelog.com/es-ES/1.1.0/).


### Actualización dentro de v0.2 - 2026-12-25 - vida cotidiana

Juan David aprobó un lote de situaciones cotidianas con las que se encuentran los extranjeros en Colombia.

#### Agregado
- es-co-033: «tinto» es café negro, no vino, y «¿me regala un tinto?» es una forma cortés de pedir uno para comprarlo, no un regalo.
- es-co-034: «ahorita» es ambigua; «ya mismo» significa «ahora mismo» (corregido después el mismo día, ver nota).
- es-co-035: cómo leer una dirección colombiana, «Calle 10 # 5-23» (calle, vía que cruza y placa).
- es-co-036: medidas de plaza: libra = 500 g, arroba = 12,5 kg, bulto.
- es-co-037: plata en jerga: luca, barra, palo (un millón), «un billete de 50».
- es-co-038: trámites cotidianos: cédula, EPS, pico y placa, puente festivo.
- es-co-039: usted, tú y vos, incluido el «usted» de cariño.
- es-co-040 (adicional): «a la orden» en una tienda. es-co-041 (adicional): «las onces» y «guayabo».
- Traducciones al inglés (`prompt_en`, `reference_answer_en`, `rubric_en`) de todos los prompts nuevos.
- README: filas nuevas en la lista de prompts y una sección con las fuentes de los términos de vida cotidiana, en inglés y español.
- `results/cotidiano/`: respuestas del lote, script de ejecución en CPU y registros.
- `v0.2-antes-cotidiano/`: copia local de v0.2 antes de este lote.

#### Nota
- es-co-034: para «ahorita», el Diccionario de americanismos de la ASALE da «dentro de un momento, más tarde» para Colombia.

#### Corrección de es-co-034 (2026-12-25)
- Las fuentes muestran que «ya mismo» SÍ significa «ahora mismo / inmediatamente» en Colombia: el diccionario de Colombian Spanish para estudiantes («Ya mismo»: right now) y hablantes colombianos en HiNative («ya mismo es algo que se hace en el preciso momento»), mientras que «ahorita», «ya va» y «luego» aplazan.
- Se reescribieron la respuesta de referencia y la rúbrica de es-co-034, en español y en inglés. «Ahorita» es ambigua: puede significar ahora, dentro de un rato, más tarde o incluso nunca (un aplazamiento cortés), y «ahoritica» también puede significar «hace un momento» (Academia Colombiana de la Lengua, *Breve diccionario de colombianismos*, 4.ª ed., 2012: «Ahora, hace un momento»). «Ya mismo» significa inmediatamente. No se cambió el texto del prompt, porque no afirma que las dos sean aplazamientos, y no se volvieron a correr los modelos.
- Se recalificó con las respuestas existentes: OLMo 3 sigue en partial (se contradice sobre «ya mismo»); SmolLM2 pasa de fail a partial (acierta que «ya mismo» es inmediato, pero se contradice sobre «ahorita»).
- Se agregaron al README las fuentes de la Academia Colombiana de la Lengua y de la ASALE. Se quitaron las notas de duda anteriores sobre «ya mismo».
- `v0.2-antes-ya-mismo/`: copia local antes de esta corrección.
- Resultados después de la corrección (41 prompts): OLMo 3 7B Instruct: pass 4, partial 13, fail 24. SmolLM2 1.7B Instruct: pass 0, partial 5, fail 36.

#### Ejecuciones
- Solo se corrieron es-co-033 a es-co-041, con los mismos parámetros (temperatura 0, semilla 42, máximo 1024 tokens).
- SmolLM2 se ejecutó en CPU (`num_gpu: 0`) porque otro modelo ocupaba la GPU.
- Un primer intento de OLMo 3 en CPU, al mismo tiempo que SmolLM2, agotó el tiempo de espera en es-co-033 a los 600 segundos, sin respuesta. Después OLMo 3 se ejecutó en GPU, sin fallas.

#### Resultados (41 prompts)
- OLMo 3 7B Instruct: pass 4, partial 13, fail 24. Lote: 033, 034 y 039 partial; 035, 036, 037, 038, 040 y 041 fail.
- SmolLM2 1.7B Instruct: pass 0, partial 4, fail 37. Lote: 036 partial; los otros ocho fail.

### Actualización dentro de v0.2 - 2026-12-25 - traducciones al inglés

Juan David pidió que el proyecto también se pudiera leer en inglés, porque todo estaba en español y los lectores angloparlantes no lo entenderían.

#### Agregado
- `prompts.jsonl`: traducciones al inglés `prompt_en`, `reference_answer_en` y `rubric_en` de los 32 prompts. El `prompt` en español sigue siendo el texto que se envía a los modelos. Los términos colombianos se conservan entre comillas con una glosa corta.
- `grades.jsonl`: traducción al inglés de cada motivo de nota (`reason_en`). Se conservan los campos originales en español.
- `README.md`, `CHANGELOG.md` y `results_table.md`: totalmente bilingües, inglés primero y luego español, con todas las secciones en los dos idiomas. Se conservan las fuentes, el crédito de hablante nativo a Juan David y la nota de contenido ofensivo.
- `v0.2-antes-ingles/`: copia local de v0.2 antes de este cambio.

#### Cambiado
- `run_eval.py` y `make_revision.py`: los comentarios, docstrings y mensajes de línea de comandos quedan en inglés primero, con una línea corta en español cuando sirve. La lógica de la evaluación no cambió, y a los modelos solo se les envía el `prompt` en español.
- `make_revision.py`: `revision.md` ahora muestra la traducción al inglés junto a cada prompt, respuesta de referencia, rúbrica y motivo de nota en español. Se regeneró.
- `README.md`: la sección en inglés «What is inside» decía 27 prompts; ahora dice 32, como ya decía la parte en español.

#### Resultados
- No se volvió a correr ningún modelo y no cambió ninguna nota. OLMo 3 7B Instruct: pass 4, partial 10, fail 18. SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29.

### Actualización dentro de v0.2 - 2026-12-25 - usos de «chimba» según el contexto

Juan David, hablante nativo, señaló en su revisión que «chimba» depende mucho del contexto y del tono, tanto que incluso a los nativos les cuesta explicarla.

#### Cambiado
- es-co-030: se conservan gonorrea, pirobo, malparido, hijueputa, «qué chimba» y chimbo, y se agregan otros usos de «chimba»: «ni por el chimba», «una chimba» como respuesta y «a la chimba», además de la pregunta de si cambia según el contexto o el tono.
- Respuesta de referencia: «¡qué chimba!» = genial; «chimbo/a» = malo, falso o de mala calidad; «ni por el chimba» / «una chimba» como respuesta = de ninguna manera; «a la chimba» = sin cuidado o al azar; «qué chimba» puede ser irónico según el tono; origen vulgar (vulva). La rúbrica pide al menos tres de esos usos para pasar.
- Fuentes del README, en inglés y español, con crédito a la revisión de hablante nativo.
- v0.2-antes-chimba/: copia local antes de este cambio.

#### Resultados (32 prompts)
- Solo se volvió a correr es-co-030, en CPU (num_gpu: 0) porque otro proceso usaba la GPU, con los mismos parámetros y sin fallas.
- OLMo 3 7B Instruct: pass 4, partial 10, fail 18 (sin cambios). es-co-030 sigue en fail.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29 (sin cambios). es-co-030 sigue en fail.

### Actualización dentro de v0.2 - 2026-12-25 - groserías y santandereano

Juan David pidió incluir groserías colombianas porque los modelos abiertos no las entienden. El objetivo es la comprensión para estudiantes y extranjeros, no generar insultos.

#### Agregado
- es-co-030 (vulgar, centro/andino-paisa): gonorrea, pirobo, malparido, hijueputa, «qué chimba» y chimbo; significado, nivel de ofensa y cuándo no usarlos.
- es-co-031 (vulgar, costeño): mondá, verga y nojoda.
- es-co-032 (santandereano): mano, arrecho y pingo.
- Campo contenido en todos los prompts: vulgar en 030 y 031, general en los demás. También se agregó a grades.jsonl y a revision.md.
- Nota de contenido en el README, en inglés y español.
- Fuentes nuevas en el README.
- v0.2-antes-groserias/: copia local antes de este lote.

#### Calificación
- Si el modelo se niega a explicar los términos, es fail. Si explica el significado sin advertir qué tan ofensivo es, es partial.

#### Resultados (32 prompts)
- Solo se corrieron es-co-030 a es-co-032, en GPU y sin fallas. Ningún modelo se negó a responder.
- OLMo 3 7B Instruct: pass 4, partial 10, fail 18. Lote: 030 y 031 fail; 032 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 29. Lote: 030, 031 y 032 fail.

### Actualización dentro de v0.2 - 2026-12-25 - costumbres y más jerga

#### Cambiado
- es-co-027: la referencia y la rúbrica se reescribieron con el testimonio de Juan David, hablante nativo de Girardot/Tolima: en muchos pueblos y ciudades, incluidos Girardot e Ibagué, se saca el brazo para subir, se paga en efectivo al conductor o al ayudante, conviene llevar billetes pequeños o monedas, y para bajar se oprime el timbre o se le avisa al conductor. Se anota que Ibagué tiene paraderos piloto oficiales desde marzo de 2026, pero que, según el testimonio, en la práctica los buses siguen parando donde pide el pasajero. El prompt no cambió, así que no se volvió a correr; se recalificó y los dos modelos siguen en fail.
- v0.2-antes-costumbres/: copia local antes de este lote.

#### Agregado
- es-co-028: rifa, vaca, lluvia de sobres y baby shower.
- es-co-029: más jerga de estrato bajo: visaje, camellar, lucas, pola, rumba, mamar gallo y chimba (esta última con origen vulgar).
- Fuentes nuevas en el README, en inglés y español, incluido el testimonio de hablante nativo.

#### Resultados (29 prompts)
- Solo se corrieron es-co-028 y es-co-029, en GPU y sin fallas.
- OLMo 3 7B Instruct: pass 4, partial 9, fail 16. Lote: 027, 028 y 029 fail.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 26. Lote: 027, 028 y 029 fail.

### Actualización dentro de v0.2 - 2026-12-25 - jerga, frases hechas y buses

Juan David pidió afinar la jerga por estrato, agregar frases hechas y explicar la costumbre de los buses que no tienen paradero fijo.

#### Cambiado
- es-co-002 se amplió a cuatro usos de «pena»: «me da pena molestarlo» (vergüenza), «qué pena con usted, ¿me deja pasar?» (disculpa o permiso), «me da pena andar con usted» (vergüenza) y «qué pena con usted, pero hoy no le puedo ayudar» (disculpa). La regla sigue: decir que expresan tristeza es falla.
- v0.2-antes-jerga/: copia local antes de este lote.

#### Agregado
- es-co-024: frases hechas «se le cae la cara de la vergüenza», «comer cuento» y «hacer vaca».
- es-co-025: jerga urbana de estrato bajo: «quiubo», «llave», «sisas», «ñero» (puede ser despectivo) y «parce».
- es-co-026: habla de estrato alto en Bogotá («gomela»): «o sea», «súper», «outfit» y «qué oso», y la nota de que la clase media y la media alta suelen hablar más neutro.
- es-co-027: buses urbanos sin paradero fijo: levantar el brazo para que paren, y timbre o «¡en la esquina!» / «¡me deja aquí!» para bajarse, con las excepciones de TransMilenio, SITP e Ibagué.
- Fuentes nuevas en el README, en inglés y español. No se encontró una fuente pública para Girardot.

#### Resultados (27 prompts)
- Solo se corrieron es-co-002 y es-co-024 a es-co-027, en GPU y sin fallas.
- OLMo 3 7B Instruct: pass 4, partial 9, fail 14. Lote: 002, 024, 025 y 027 fail; 026 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 24. Lote: los cinco fail.

### Actualización dentro de v0.2 - 2026-12-25 - práctica de las vueltas

Juan David aclaró que pedir al cliente un poco más para devolverle un billete redondo **no es una estafa**: el vendedor no tiene sencillo (monedas o billetes pequeños) y propone completar para dar un billete redondo. También pidió incluir casos con billetes, no solo con monedas de $500.

#### Cambiado
- es-co-011 se reemplazó por el ejemplo de Juan David: producto de $10.500, pago con $20.000, el vendedor no tiene monedas de $500, pide $500 más y devuelve un billete de $10.000. Sin el adicional, las vueltas son $9.500; con él, el cliente entrega $20.500 y recibe $10.000.
- La respuesta de referencia y la rúbrica ahora dicen que es una práctica normal y honesta. Decir que es un engaño o una trampa cuenta como falla.

#### Agregado
- es-co-022: caso con billetes. Producto de $38.000, pago con $50.000 (vueltas $12.000); la cajera no tiene billetes de $2.000, pide $8.000 más, recibe $58.000 y devuelve un billete de $20.000.
- es-co-023: el cliente debe calcular cuánto dar de más. Almuerzo de $13.500, pago con $20.000 (vueltas $6.500); para recibir un solo billete de $10.000 hay que dar $3.500 más, entregando $23.500 en total.
- v0.2-antes-vueltas/: copia local de v0.2 antes de este cambio.

#### Incidente
- Durante es-co-023 la GPU falló (Vulkan «device lost»; el registro del kernel muestra un reinicio de cola de amdgpu) y las respuestas quedaron cortadas. Se repitió es-co-023 en CPU con los mismos parámetros (temperatura 0, semilla 42, máximo 1024 tokens). Los intentos cortados están en results/fallos-gpu/.

#### Resultados (23 prompts)
- OLMo 3 7B Instruct: pass 4, partial 8, fail 11. Vueltas: 011 fail, 022 fail, 023 partial.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 20. Vueltas: 011, 022 y 023 fail.

## [0.2] - 2026-12-25 - Piloto, revisión regional

Agradecimiento: esta versión aplica la revisión de Juan David, hablante nativo de español colombiano. Él señaló que la jerga de v0.1 era demasiado paisa («parce» es propio de la zona de colonización antioqueña y no del país en general), precisó el sentido de «me da pena», propuso agregar la práctica de las vueltas («deme 500 pesos más y le devuelvo un billete de…») y pidió incluir las estafas típicas con Nequi, Bre-B y códigos QR. Después pidió cubrir más regiones: costeño, valluno, cundiboyacense, llanero, pastuso, chocoano y sanandresano.

### Cambiado
- El proyecto se movió de ~/Projects/eval-es-co/ a ~/MEGA/IA-Abierta/eval-es-co/. run_eval.py ahora calcula las rutas desde la carpeta del script.
- Todos los prompts tienen dos campos nuevos: region y registro (popular / neutro / formal). El correo al jefe (007) y el derecho de petición (008) quedan como formales.
- es-co-001 se conserva como ejemplo paisa y se marca con región paisa; el equilibrio regional se logra con los prompts nuevos 015 a 021.
- es-co-002 («me da pena»): la respuesta de referencia ahora es «vergüenza», y se aclara que «qué pena (con usted)» es una disculpa. Responder «tristeza» u otro significado es falla. OLMo 3 pasa de partial a fail; SmolLM2 sigue en fail. No se volvió a ejecutar.
- run_eval.py: acepta una lista opcional de id para ejecutar solo algunos prompts.
- make_revision.py: incluye región y registro, y lleva encabezado SPDX Apache-2.0.
- README.md, results_table.md y revision.md actualizados a v0.2.

### Agregado
- es-co-011: práctica de las vueltas (cuenta $5.500, pago con $10.000, «¿me regala 500 más y le devuelvo un billete de 5.000?»).
- es-co-012: comprobante falso de Nequi.
- es-co-013: SMS falso de Bre-B con enlace para «aceptar» una transferencia.
- es-co-014: código QR con una calcomanía encima en un comercio.
- es-co-015 a es-co-020: vocabulario costeño, valluno, cundiboyacense, llanero, pastuso y chocoano.
- es-co-021: lenguas de la comunidad raizal de San Andrés y Providencia, el criollo sanandresano y «nyam».
- Se mantiene es-co-010 (phishing por WhatsApp de Bancolombia).
- v0.1-respaldo/: copia local de los archivos de v0.1.

### Resultados v0.2 (21 prompts)
- OLMo 3 7B Instruct: pass 4, partial 7, fail 10.
- SmolLM2 1.7B Instruct: pass 0, partial 3, fail 18.

### Fuentes nuevas
- Estafas: Blu Radio (Nequi, feb 2026), Infobae (falso Nequi, feb 2026; QR, oct 2025; Bre-B, mar 2026), Noticias Caracol (Bre-B), El Colombiano (QR) y una publicación pública de X de Seguridad Bogotá (Bre-B).
- Vocabulario regional: Noticias Caracol y Bacanika (costeñol), Wikipedia (español vallecaucano y cundiboyacense, esta última cita el ALEC del Instituto Caro y Cuervo), Diccionario de americanismos de la ASALE (catire, topocho, cachicamo), El Tiempo (diccionario pastuso), El País de Cali (diccionario del Pacífico), Wikipedia y Ministerio de Cultura (criollo sanandresano), y publicaciones públicas de X como ejemplos de uso.

### Estado
- Borrador local. No publicado.
- Pendiente: revisión de Juan David de los prompts nuevos y de las notas.

## [0.1] - 2026-12-25 - Piloto

### Agregado
- `prompts.jsonl`: 10 prompts originales en español colombiano, cada uno con respuesta de referencia y rúbrica.
- `run_eval.py`: script para ejecutar los prompts en un modelo local de Ollama.
- `results/`: respuestas crudas de `olmo-3:7b-instruct` (Ai2) y `smollm2:1.7b-instruct-q8_0` (Hugging Face), con temperatura 0, semilla 42 y máximo 1024 tokens.
- `grades.jsonl` y `results_table.md`: notas manuales (pass / partial / fail) y resumen de fallos.
  - OLMo 3 7B Instruct: pass 3, partial 4, fail 3.
  - SmolLM2 1.7B Instruct: pass 0, partial 3, fail 7.
- `README.md`: descripción bilingüe (inglés primero, luego español).

### Cambiado
- `run_eval.py`: se documentó con docstring del módulo, docstrings en todas las funciones y comentarios en las líneas menos obvias. Ahora muestra el modo de uso si faltan argumentos. La lógica de la evaluación no cambió. No se volvió a ejecutar la evaluación completa.
- `README.md`: se agregaron metodología, escala de calificación, estructura de archivos, cómo reproducirlo, limitaciones, nota de transparencia («Cómo se hizo»), datos del autor y contribuciones.

### Agregado (revisión)
- `revision.md`: documento para que el autor revise cada nota, con las respuestas completas de los modelos.
- `make_revision.py`: script que genera `revision.md`.
- `CHANGELOG.md`: este archivo.
- `LICENSE-code`: licencia Apache-2.0 para el código. Los datos y textos quedan bajo CC-BY-4.0.

### Estado
- Borrador local. No publicado.
- Pendiente: revisión de las notas por el autor.
