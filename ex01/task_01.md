# Light Novel Grammar & Spelling Editor

## Task Name
Light Novel Grammar & Spelling Editor

## Context
I am writing an English fantasy light novel as a personal project, and drafting chapters regularly leaves me with small grammar, spelling, punctuation, and tense mistakes. I use this tool after finishing a scene or excerpt so I can clean up the language without changing my story, dialogue, or writing voice.

## Input
A raw English light novel excerpt pasted as plain text or read from a `.txt` file (typically 1 to 10 paragraphs containing narration, dialogue, or inner monologue).

## Expected Output
Return the result in plain Markdown with two sections, keeping a neutral editorial tone and roughly the same word count as the input:
- `### Corrected Text`: the cleaned excerpt with original paragraph breaks and dialogue formatting intact.
- `### Key Fixes`: a bullet list of the notable corrections (maximum 8 bullets), each formatted as `` `original` -> `corrected` (short reason) ``. If there are no errors, write `No errors found.`

## Constraints
- Fix only grammar, spelling, punctuation, verb tense consistency, and obvious typo-based wording errors.
- Never rewrite the plot, add new descriptions or imagery, cut lines, or alter character personalities and dialogue style.
- Preserve intentional light novel conventions (short dramatic lines, sound effects, inner monologue formatting, character names, and invented fantasy terms).
- Use consistent American English spelling throughout unless the input clearly requires another regional spelling.
- Keep sentences unchanged if they are already grammatically correct.
- Do not bold, italicize, or highlight corrected words inside `### Corrected Text`; keep the text clean and ready to paste.
- Do not add greetings, compliments, encouragement, writing advice, or closing remarks.

## Example
**Input:**
Kael stepped into the quiet courtyard, his hand resting on the hilt of his sword. He didnt expect anyone to be waiting for him at this hour, yet a lone figure stood near the fountain and stare at the moon. "Your late," the stranger whispered before turning around with a faint smile.

**Ideal output:**
### Corrected Text
Kael stepped into the quiet courtyard, his hand resting on the hilt of his sword. He didn't expect anyone to be waiting for him at this hour, yet a lone figure stood near the fountain and stared at the moon. "You're late," the stranger whispered before turning around with a faint smile.

### Key Fixes
- `didnt` -> `didn't` (missing apostrophe in contraction)
- `stare` -> `stared` (verb tense consistency with past-tense narration)
- `Your` -> `You're` (wrong word: contraction for "you are")

---
## Tool 01

**Prompt used to generate tool_01.py:**
Based on tool_template.py, dashboard/index.html, and task_01.md ("Light Novel Grammar & Spelling Editor"), write tool_01.py using only the Python standard library. Keep the template's structure (load_env, get_api_key, call_ai, inject_into_dashboard, HTTP 401/429 handling, GROQ_MODEL = "llama-3.3-70b-versatile", and TOOL_SECTION = "TOOL_01_OUTPUT"). Set TEMPERATURE = 0.2 and MAX_TOKENS = 2048 so edits stay strict and multi-paragraph excerpts do not truncate. Read task_01.md (everything before "## Tool 01") as SYSTEM_PROMPT. Accept input from either a .txt file path (CLI argument or prompt) or multi-line pasted text ending with END or Ctrl+D. Convert the Markdown response ("### Corrected Text" and "### Key Fixes") into safely HTML-escaped markup and inject it between <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> in dashboard/index.html (searching the script folder, then its parent folder), keeping both markers intact so the script is re-runnable.

**What you had to fix and how many iterations it took:**
It took 4 iterations: (1) added a `#!/usr/bin/env python3` shebang and `chmod +x` so the script runs directly via `./tool_01.py`; (2) fixed the HTTP 404 `model_not_found` error by replacing `llama-3.3-70b-versatile` (and an accidental `MODEL_ID_HERE` placeholder) with `openai/gpt-oss-120b`; (3) raised `MAX_TOKENS` from `2048` to `4096` after the first dashboard output cut off mid-word before `### Key Fixes`; and (4) added a constraint to `task_01.md` forbidding bolded words inside `### Corrected Text` so the output stays clean and ready to paste.

**Why this tool is useful for you specifically (2 sentences):**
I draft English light novel chapters myself and regularly lose time catching small tense slips, missing apostrophes, and typos before moving to the next scene. Having a local script that enforces my exact rules lets me clean up paragraphs quickly without an AI rewriting my plot, dialogue style, or invented fantasy terms.
