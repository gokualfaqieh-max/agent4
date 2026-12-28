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
(paste here)

**How this prompt differed from the one you wrote in Exercise 01 and why:**
(your answer)

**How this tool complements the first one in your daily life (2 sentences):**
(your answer)
