# Jetpack Compose & Kotlin Explainer

## Task Name
Jetpack Compose & Kotlin Explainer

## Context
I am an Android developer building apps with Jetpack Compose, and I regularly run into confusing Compose APIs, state management rules, or Kotlin patterns while coding and debugging. I use this tool to turn a tricky Compose concept or code snippet into a clear, practical explanation I can apply directly inside my screens and ViewModels.

## Input
A Jetpack Compose or Android/Kotlin concept (for example, `rememberSaveable`, `LaunchedEffect`, `derivedStateOf`, or `collectAsStateWithLifecycle`), or a short composable/ViewModel code snippet pasted as plain text, optionally followed by a brief question about what feels unclear.

## Expected Output
Return a concise explanation in plain English with a direct, practical Android developer tone (maximum 250 words outside code blocks) using these four Markdown sections:
- `### What It Is`: 1 to 2 sentences explaining the concept in Jetpack Compose and Android terms.
- `### How It Works`: 2 to 4 short bullet points covering how it behaves across recompositions, screen lifecycles, or what the key lines in the snippet do.
- `### Compose Example`: one short, idiomatic Jetpack Compose/Kotlin code block (under 25 lines) showing real Android UI or ViewModel usage.
- `### Common Pitfall`: 1 sentence describing one mistake Android developers often make with it and how to avoid it.

## Constraints
- Focus strictly on modern Kotlin, Jetpack Compose, and Android architecture (such as `ViewModel`, `StateFlow`, coroutines, Room, Hilt, and Material 3).
- Do not generate legacy XML layouts, `findViewById`, `AppCompatActivity`, or `ViewBinding` examples unless the input explicitly asks for View interoperability.
- Define Compose-specific jargon (such as recomposition, state hoisting, or side effects) the first time it appears instead of explaining one confusing term with another.
- When showing `Flow` collection inside a composable, prefer `collectAsStateWithLifecycle` over plain `collectAsState`.
- Never invent Kotlin keywords, Compose modifiers, or AndroidX APIs that do not exist.
- Format all code inside fenced `kotlin` blocks using clean multi-line style (one argument per line when calls have multiple arguments).
- If the pasted input contains a syntax error, misplaced modifier, or state management bug, point it out directly first before giving the explanation.
- Do not add greetings, filler praise, or closing follow-up questions.

## Example
**Input:**
What is the difference between remember and rememberSaveable in Jetpack Compose?

**Ideal output:**
### What It Is
Both keep a value alive across recompositions (when Compose re-runs a composable function to update the UI), but `remember` loses it on screen rotation or system-initiated process death, while `rememberSaveable` restores it from Android's saved instance state `Bundle`.

### How It Works
- `remember` lives only in composition memory, making it right for lightweight, temporary UI state such as scroll positions, animation state, or toggle flags.
- `rememberSaveable` serializes `Bundle`-compatible types (like `String`, `Int`, or `Boolean`) automatically so user input survives configuration changes and background process kills.
- Non-primitive custom objects passed to `rememberSaveable` require a `Saver` implementation (or a `ViewModel` for larger screen state).

### Compose Example
```kotlin
@Composable
fun SearchFilterBar() {
    var query by rememberSaveable {
        mutableStateOf("")
    }
    var expanded by remember {
        mutableStateOf(false)
    }

    Row {
        TextField(
            value = query,
            onValueChange = { query = it }
        )
        Button(
            onClick = { expanded = !expanded }
        ) {
            Text(if (expanded) "Hide" else "Filters")
        }
    }
}
```

### Common Pitfall
Storing user input with plain `remember` causes the text to vanish on rotation, while stuffing complex business objects into `rememberSaveable` hits `Bundle` type limits—keep transient visual flags in `remember`, simple UI inputs in `rememberSaveable`, and shared screen state in a `ViewModel`.

---
## Tool 02

**Prompt used to generate tool_02.py:**
Based on tool_template.py, dashboard/index.html, and task_02.md ("Jetpack Compose & Kotlin Explainer"), generate an executable Python 3 script named tool_02.py using only the Python standard library. Keep the template's core structure (load_env, get_api_key, call_ai, inject_into_dashboard, HTTP 401/429 handling, and TOOL_SECTION = "TOOL_02_OUTPUT"). Apply these improvements over tool_01.py: (1) include `#!/usr/bin/env python3` on line 1 so it runs via `./tool_02.py`; (2) set GROQ_MODEL = "openai/gpt-oss-120b" (working model from ex01 instead of llama-3.3-70b-versatile), TEMPERATURE = 0.2, MAX_TOKENS = 4096 (so reasoning tokens do not cut off the response), and a 60-second request timeout; (3) warn clearly if Groq returns finish_reason == "length" or empty content; (4) load task_02.md (everything before "## Tool 02" or "## Dashboard") as SYSTEM_PROMPT; (5) improve input UX so running `./tool_02.py` goes straight into typing a concept/question or pasting a Compose snippet (ending with END or Ctrl+D) without mistakenly treating typed text as a file path, while still allowing `./tool_02.py path/to/file.kt` as a CLI argument; (6) upgrade markdown_to_html() to parse fenced code blocks (```kotlin ... ```) into `<pre><code class="language-kotlin">` while HTML-escaping generics like `<UiState>`, preserving exact indentation, and leaving code/backtick content untouched by bold formatting; and (7) inject the rendered HTML between `<!-- TOOL_02_OUTPUT_START -->` and `<!-- TOOL_02_OUTPUT_END -->` in dashboard/index.html (searching the script folder, then its parent folder), keeping both markers intact.

**How this prompt differed from the one you wrote in Exercise 01 and why:**
Compared to Exercise 01, I stopped relying on defaults that broke on the first run and specified every edge case upfront: I pinned the working Groq model (`openai/gpt-oss-120b`) instead of `llama-3.3-70b-versatile`, raised `MAX_TOKENS` to `4096` and added truncation/empty-output checks after reasoning tokens cut off Tool 01 mid-word, and required the `#!/usr/bin/env python3` shebang immediately. I also redesigned the interactive prompt to accept text directly (preventing the ex01 error where pasted text was treated as a missing file path) and upgraded `markdown_to_html()` to render fenced `kotlin` code blocks inside `<pre><code>` tags without breaking generics or indentation.

**How this tool complements the first one in your daily life (2 sentences):**
Tool 01 handles the creative side of my routine by fixing grammar and spelling in my English light novel drafts, while Tool 02 supports my Android development work by turning confusing Kotlin and Jetpack Compose concepts into concise, idiomatic explanations. Together, they automate the two repetitive writing and learning tasks I reach for AI to do most often inside one local dashboard.

---
## Dashboard

**Prompt used to generate the dashboard design:**
Redesign dashboard/index.html and dashboard/style.css as a self-contained offline dark-mode page (no external CDNs, fonts, or JavaScript) for Omar Alfaqieh titled "My AI Toolkit". Include a header with my name, a one-sentence tagline describing how the toolkit helps both my English light novel writing and Android development, a 6-card SKILLS.md collection grid (Journalist, HR Recruiter, Communications, Sales, Light Novel Grammar & Spelling Editor, and Jetpack Compose & Kotlin Explainer) with a one-line description on each card, and a responsive 2-column Live Tool Outputs grid featuring Tool 01 and Tool 02. Use a dark slate palette (#0d1117 background, #161b22 cards, #30363d borders) with warm amber (#e3b341) for Tool 01 and Kotlin violet (#9b7bff) for Tool 02. Style injected Markdown elements inside .tool-output (h3, p, ul, li, strong, inline code, and horizontally scrollable pre/code blocks with min-width: 0 on grid cards so long Kotlin lines do not break the layout). In the Tool 01 card, add the lines <!-- TOOL_01_OUTPUT_START --> and <!-- TOOL_01_OUTPUT_END --> where the output should appear. Do the same in the Tool 02 card with <!-- TOOL_02_OUTPUT_START --> and <!-- TOOL_02_OUTPUT_END -->.

**Final reflection (5 to 8 sentences):**
This week I built a progression of AI-powered workflows from structured `SKILLS.md` specifications—covering press briefings, job postings, communications announcements, and sales outreach—and finished by turning two of my own repetitive tasks into working Python tools connected to a personal browser dashboard. Tool 01 cleans up grammar, spelling, and tense slips in my English fantasy light novel without altering my voice or invented terms, while Tool 02 turns tricky Jetpack Compose and Kotlin concepts into concise, idiomatic explanations. What surprised me most was how much reliability comes from clear constraints and failure handling rather than clever wording alone. Seeing Tool 01 fail on a missing model ID, truncate mid-word from reasoning tokens, and bold words I wanted plain taught me to treat prompts and scripts like real software specifications that need testing and iteration. By the time I built Tool 02, writing a sharper prompt upfront produced cleaner code, smoother terminal input handling, and safe code-block rendering with far fewer fixes. Going forward, I plan to keep both tools in my daily routine for polishing draft chapters and unpacking unfamiliar Android APIs, and to reuse this same `SKILLS.md`-plus-script pattern whenever another repetitive task slows me down.
