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
(paste here)

**What you had to fix and how many iterations it took:**
(your answer)

**Why this tool is useful for you specifically (2 sentences):**
(your answer)
