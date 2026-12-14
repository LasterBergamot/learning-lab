# Readiness: Prompt engineering

Target level: Advanced. Statuses: `not-started` ⬜ · `learning` 🟨 · `can-explain` 🟦 · `ready` 🟩.
A status moves up only on a demonstrated answer (in a session or a mock), never because the
tutor explained it. Levels are cumulative, so Advanced includes the Novice and Intermediate rows.
Blank cells in the matrix (`PE-01-ADV`, `PE-02-ADV`) have no row here.

| ID | Competency (short) | Status | Last checked | Note |
|----|--------------------|--------|--------------|------|
| `PE-01-NOV` | Why prompt engineering shapes outputs | 🟦 can-explain | 2026-12-01 | |
| `PE-01-INT` | Purpose/scope; how prompts influence behaviour | 🟦 can-explain | 2026-12-07 | Explained back: prompt → context window → next-token probabilities; weights fixed. System prompt is context too |
| `PE-02-NOV-a` | Core components: role, context, instructions | 🟦 can-explain | 2026-12-01 | |
| `PE-02-NOV-b` | Prompts should be structured | 🟦 can-explain | 2026-12-01 | |
| `PE-02-INT-a` | Purpose of role, context, instructions | 🟦 can-explain | 2026-12-07 | Failure modes: generic voice; common-case assumptions (outdated/irrelevant); model picks its own task |
| `PE-02-INT-b` | Audience, output format, constraints | 🟦 can-explain | 2026-12-07 | Separates role (who the model is) from audience (who it writes for) |
| `PE-03-NOV` | Frameworks exist | 🟦 can-explain | 2026-12-07 | Looked up CO-STAR, CRISPE, RACE, RISEN |
| `PE-03-INT-a` | Prompts with vs without frameworks | 🟦 can-explain | 2026-12-07 | Structure for humans and model, reuse, letters as a checklist |
| `PE-03-INT-b` | Different frameworks for different tasks | 🟦 can-explain | 2026-12-07 | Reads the task fit from the letters: CO-STAR communication, RISEN procedure |
| `PE-03-INT-c` | At least three frameworks | 🟦 can-explain | 2026-12-07 | CO-STAR, CRISPE, RACE, RISEN with expansions |
| `PE-03-ADV` | Select and compose components and frameworks for a task | 🟦 can-explain | 2026-12-07 | CI log → Slack: RISEN extract → JSON → CO-STAR message. Open: "script filters injections" (see PE-11) |
| `PE-04-NOV` | System vs user prompts in examples | 🟦 can-explain | 2026-12-01 | |
| `PE-04-INT-a` | When and why system vs user prompts | 🟦 can-explain | 2026-12-08 | App company writes system prompt, user writes user prompt; system wins by training (instruction hierarchy), not a guarantee |
| `PE-04-INT-b` | Application-level vs model-level system prompts | 🟦 can-explain | 2026-12-08 | Model level lives in the weights (vendor training); app level in the system field |
| `PE-04-ADV-a` | Complementary system/user prompts, no multi-turn conflicts | 🟦 can-explain | 2026-12-08 | Fixed rules vs defaults with fallbacks; fixed rule wins and bot declines; preferences persist across turns |
| `PE-04-ADV-b` | Robust prompts against overriding system instructions | 🟨 learning | 2026-12-08 | Layers outside the prompt good (permissions in code, input/output checks, canary, no secrets); keyword filters are one layer only. Open: what the system prompt itself says |
| `PE-05-NOV` | LLMs can format output | 🟦 can-explain | 2026-12-01 | |
| `PE-05-INT-a` | Output format capabilities and limits | 🟦 can-explain | 2026-12-08 | Model emits text (code, Mermaid, CSV); tools render files and images |
| `PE-05-INT-b` | Formatting examples steer output format | 🟦 can-explain | 2026-12-01 | |
| `PE-05-ADV` | Proprietary formats particular LLMs generate well | 🟦 can-explain | 2026-12-08 | Found Claude structured outputs (schema-bound JSON). Guarantee mechanism explained by tutor; vendor tag styles not yet looked up |
| `PE-06-NOV` | Input in JSON, XML, CSV… | 🟦 can-explain | 2026-12-01 | |
| `PE-06-INT` | Prompt structure for processing structured data | 🟨 learning | 2026-12-01 | Delimiters + schema good; "order doesn't matter" still open: found the scratchpad/quote-extraction tip, not the document position |
| `PE-06-ADV` | Most efficient input format per LLM and task | 🟦 can-explain | 2026-12-08 | CSV cheaper (header once, values only); JSON when fields must be named; nested data not yet mentioned |
| `PE-07-NOV-a` | Parameters customise behaviour | 🟦 can-explain | 2026-12-01 | |
| `PE-07-NOV-b` | Temperature and max tokens, visible effects | 🟨 learning | 2026-12-01 | Temperature good; max tokens confused with context size |
| `PE-07-INT-a` | Advanced parameters by name and purpose | 🟨 learning | 2026-12-01 | top-k roughly; top-p, penalties, stop sequences open |
| `PE-07-INT-b` | Advanced parameters set through API | ⬜ not-started | 2026-12-01 | Not answered |
| `PE-07-ADV` | Each parameter's function and when to use it | ⬜ not-started | – | |
| `PE-08-NOV-a` | Typical tuning cycle | 🟦 can-explain | 2026-12-01 | |
| `PE-08-NOV-b` | Tuning is iterative | 🟦 can-explain | 2026-12-01 | |
| `PE-08-INT` | Measure → adjust → compare workflow | 🟨 learning | 2026-12-01 | One change at a time + expected results; missing baseline and failing cases in the set |
| `PE-08-ADV` | Evidence and metrics to refine prompts | ⬜ not-started | – | |
| `PE-09-NOV-a` | Different prompting approaches exist | 🟦 can-explain | 2026-12-01 | |
| `PE-09-NOV-b` | Zero-shot vs few-shot from examples | 🟦 can-explain | 2026-12-01 | |
| `PE-09-INT-a` | When zero-shot vs few-shot | 🟨 learning | 2026-12-01 | Main few-shot limitation missing |
| `PE-09-INT-b` | CoT and prompt chaining from examples | 🟨 learning | 2026-12-01 | Chaining good; CoT described as decomposition |
| `PE-09-ADV-a` | CoT and chaining in depth: how, when, trade-offs | ⬜ not-started | – | |
| `PE-09-ADV-b` | Which technique gives better results for a task | ⬜ not-started | – | |
| `PE-10-NOV` | Models hallucinate; outputs reflect bias | 🟦 can-explain | 2026-12-01 | |
| `PE-10-INT-a` | Hallucination/bias can be addressed | 🟦 can-explain | 2026-12-01 | |
| `PE-10-INT-b` | Identify hallucinations and bias | 🟨 learning | 2026-12-01 | Source check good; training-data bias missing |
| `PE-10-ADV` | Strategies to reduce hallucination and bias | ⬜ not-started | – | |
| `PE-11-NOV-a` | Data protection: what not to share | 🟨 learning | 2026-12-01 | "Sensitive information": which kinds concretely |
| `PE-11-NOV-b` | Permission to use LLMs | 🟨 learning | 2026-12-01 | Training only; approval steps missing |
| `PE-11-INT` | OWASP LLM Top 10 awareness | 🟨 learning | 2026-12-01 | Named 2 of 10; data poisoning described inaccurately |
| `PE-11-ADV` | OWASP LLM Top 10 in depth | ⬜ not-started | – | |
