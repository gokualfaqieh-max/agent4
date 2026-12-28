#!/usr/bin/env python3
"""
tool_02.py
----------
Jetpack Compose & Kotlin Explainer
Built from tool_template.py and task_02.md (Agentic 4x0 - ex02).
"""

import html
import json
import os
import re
import sys
import urllib.error
import urllib.request


# ============================================================
# Configuration
# ============================================================

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE = 0.2
MAX_TOKENS = 4096
REQUEST_TIMEOUT = 60

SPEC_FILE = "task_02.md"
HTML_OUTPUT_FILE = "dashboard/index.html"
TOOL_SECTION = "TOOL_02_OUTPUT"


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    if os.environ.get("GROQ_API_KEY", "").strip():
        return

    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(
            script_dir,
            ".env",
        ),
        os.path.join(
            parent_dir,
            ".env",
        ),
    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print("  Ask a member of the organisation for help.")
        print()
        sys.exit(1)

    with open(
        filepath,
        "r",
        encoding="utf-8",
    ) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split(
                "=",
                1,
            )
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    key = os.environ.get(
        "GROQ_API_KEY",
        "",
    ).strip()
    if not key or key == "your_key_here":
        print()
        print(
            "  [ERROR] GROQ_API_KEY is missing or still set "
            "to the placeholder."
        )
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)
    return key


# ============================================================
# Call the AI
# ============================================================

def call_ai(
    system_prompt: str,
    user_prompt: str,
) -> str:
    api_key = get_api_key()
    model = (
        os.environ.get(
            "GROQ_MODEL",
            "",
        ).strip()
        or GROQ_MODEL
    )

    payload = json.dumps(
        {
            "model": model,
            "messages": [
                {
                    "role": "system",
                    "content": system_prompt.strip(),
                },
                {
                    "role": "user",
                    "content": user_prompt.strip(),
                },
            ],
            "temperature": TEMPERATURE,
            "max_tokens": MAX_TOKENS,
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type": "application/json",
            "User-Agent": "python-urllib/3",
        },
    )

    print()
    print(f"  Sending your question to Groq ({model})...")

    try:
        with urllib.request.urlopen(
            req,
            timeout=REQUEST_TIMEOUT,
        ) as resp:
            data = json.loads(
                resp.read().decode("utf-8")
            )
            choice = data["choices"][0]
            content = (choice["message"].get("content") or "").strip()
            finish_reason = choice.get("finish_reason")
    except urllib.error.HTTPError as e:
        status = e.code
        body = e.read().decode(
            "utf-8",
            errors="replace",
        )

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print(
                "  If this keeps happening, ask a member of "
                "the organisation for help."
            )
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    if finish_reason == "length":
        print(
            "  [WARN] Response hit MAX_TOKENS "
            f"({MAX_TOKENS}) and may be truncated."
        )

    if not content:
        print()
        print("  [ERROR] Received an empty response from the model.")
        print("  Try raising MAX_TOKENS or switching GROQ_MODEL.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Markdown -> safe HTML helper (supports fenced code blocks)
# ============================================================

def format_inline(text: str) -> str:
    segments = re.split(
        r"(`[^`]+`)",
        text,
    )
    rendered = []
    for segment in segments:
        if (
            len(segment) >= 2
            and segment.startswith("`")
            and segment.endswith("`")
        ):
            code_inner = html.escape(
                segment[1:-1],
                quote=False,
            )
            rendered.append(f"<code>{code_inner}</code>")
        else:
            escaped = html.escape(
                segment,
                quote=False,
            )
            escaped = re.sub(
                r"\*\*([^*]+)\*\*",
                r"<strong>\1</strong>",
                escaped,
            )
            rendered.append(escaped)
    return "".join(rendered)


def markdown_to_html(content: str) -> str:
    parts = []
    paragraph_lines = []
    code_lines = []
    code_lang = ""
    in_list = False
    in_code_block = False

    def flush_paragraph() -> None:
        if paragraph_lines:
            joined = "<br>\n                        ".join(
                format_inline(line)
                for line in paragraph_lines
            )
            parts.append(f"                        <p>{joined}</p>")
            paragraph_lines.clear()

    def close_list() -> None:
        nonlocal in_list
        if in_list:
            parts.append("                        </ul>")
            in_list = False

    def close_code_block() -> None:
        nonlocal in_code_block, code_lang, code_lines
        if in_code_block:
            safe_lang = re.sub(
                r"[^a-zA-Z0-9_+-]",
                "",
                code_lang,
            )
            lang_attr = (
                f' class="language-{safe_lang}"'
                if safe_lang
                else ""
            )
            escaped_code = html.escape(
                "\n".join(code_lines),
                quote=False,
            )
            parts.append(
                f"                        <pre><code{lang_attr}>"
                f"{escaped_code}</code></pre>"
            )
            in_code_block = False
            code_lang = ""
            code_lines = []

    for raw_line in content.split("\n"):
        line = raw_line.rstrip("\r")
        stripped = line.strip()

        if stripped.startswith("```"):
            if not in_code_block:
                flush_paragraph()
                close_list()
                in_code_block = True
                code_lang = stripped[3:].strip()
                code_lines = []
            else:
                close_code_block()
            continue

        if in_code_block:
            code_lines.append(line)
            continue

        if not stripped:
            flush_paragraph()
            close_list()
            continue

        if stripped.startswith("### "):
            flush_paragraph()
            close_list()
            parts.append(
                f"                        <h3>{format_inline(stripped[4:])}</h3>"
            )
        elif stripped.startswith("## "):
            flush_paragraph()
            close_list()
            parts.append(
                f"                        <h2>{format_inline(stripped[3:])}</h2>"
            )
        elif stripped.startswith("- ") or stripped.startswith("* "):
            flush_paragraph()
            if not in_list:
                parts.append("                        <ul>")
                in_list = True
            parts.append(
                f"                            <li>{format_inline(stripped[2:])}</li>"
            )
        else:
            close_list()
            paragraph_lines.append(stripped)

    flush_paragraph()
    close_list()
    close_code_block()
    return "\n".join(parts)


# ============================================================
# Inject output into dashboard (re-runnable: keeps markers)
# ============================================================

def find_dashboard_path() -> str:
    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )
    parent_dir = os.path.dirname(script_dir)
    candidates = [
        os.path.join(
            script_dir,
            HTML_OUTPUT_FILE,
        ),
        os.path.join(
            parent_dir,
            HTML_OUTPUT_FILE,
        ),
    ]
    for candidate in candidates:
        if os.path.exists(candidate):
            return candidate
    return ""


def inject_into_dashboard(content: str) -> None:
    start_tag = f"<!-- {TOOL_SECTION}_START -->"
    end_tag = f"<!-- {TOOL_SECTION}_END -->"

    dashboard_path = find_dashboard_path()
    if not dashboard_path:
        print()
        print(f"  [ERROR] '{HTML_OUTPUT_FILE}' not found.")
        print(
            "  Make sure the dashboard/ folder is in this folder "
            "or its parent folder."
        )
        print()
        sys.exit(1)

    with open(
        dashboard_path,
        "r",
        encoding="utf-8",
    ) as f:
        html_content = f.read()

    start_idx = html_content.find(start_tag)
    end_idx = html_content.find(end_tag)
    if start_idx == -1 or end_idx == -1 or end_idx <= start_idx:
        print()
        print(
            f"  [ERROR] Markers '{start_tag}' / '{end_tag}' "
            f"not found or out of order in {dashboard_path}."
        )
        print(
            "  Check that TOOL_SECTION matches the marker name "
            "in your dashboard card."
        )
        print()
        sys.exit(1)

    formatted = markdown_to_html(content)
    new_html = (
        html_content[: start_idx + len(start_tag)]
        + "\n"
        + formatted
        + "\n                        "
        + html_content[end_idx:]
    )

    with open(
        dashboard_path,
        "w",
        encoding="utf-8",
    ) as f:
        f.write(new_html)

    print(f"  Output injected into '{dashboard_path}'.")


# ============================================================
# YOUR PROMPTS
# ============================================================

def load_system_prompt() -> str:
    script_dir = os.path.dirname(
        os.path.abspath(__file__)
    )
    spec_path = os.path.join(
        script_dir,
        SPEC_FILE,
    )
    if not os.path.exists(spec_path):
        print()
        print(f"  [ERROR] '{SPEC_FILE}' not found in {script_dir}.")
        print()
        sys.exit(1)

    with open(
        spec_path,
        "r",
        encoding="utf-8",
    ) as f:
        raw_spec = f.read()

    spec_only = re.split(
        r"\n---\s*\n## (?:Tool 02|Dashboard)\b|\n## (?:Tool 02|Dashboard)\b",
        raw_spec,
        maxsplit=1,
    )[0].strip()

    return (
        "You are executing the tool defined in the specification below.\n"
        "Follow every output requirement, formatting rule, and constraint strictly.\n"
        "Do not add greetings, commentary, or closing remarks.\n\n"
        f"{spec_only}"
    )


# ============================================================
# Get input from the user
# ============================================================

def read_text_file(path_str: str) -> str:
    expanded = os.path.expanduser(path_str)
    if not os.path.isfile(expanded):
        print()
        print(f"  [ERROR] Input file not found: {expanded}")
        print()
        sys.exit(1)

    with open(
        expanded,
        "r",
        encoding="utf-8",
    ) as f:
        content = f.read().strip()

    if not content:
        print()
        print(f"  [ERROR] Input file is empty: {expanded}")
        print()
        sys.exit(1)
    return content


def get_user_input() -> str:
    if len(sys.argv) > 1:
        return read_text_file(sys.argv[1])

    print("  Jetpack Compose & Kotlin Explainer")
    print("  Type a concept/question or paste a Kotlin/Compose snippet below.")
    print("  When finished, type END on a new line (or press Ctrl+D).")
    print("  (To load from a file instead, run: ./tool_02.py path/to/file.kt)\n")

    lines = []
    while True:
        try:
            line = input()
        except EOFError:
            break
        if line.strip() == "END":
            break
        lines.append(line)

    text = "\n".join(lines).strip()
    if not text:
        print()
        print("  [ERROR] No input text provided.")
        print()
        sys.exit(1)
    return text


# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()
    SYSTEM_PROMPT = load_system_prompt()
    user_input = get_user_input()

    user_prompt = f"""
Explain the following Jetpack Compose / Kotlin concept or code snippet according to the specification.

Input:
{user_input}
"""

    result = call_ai(
        SYSTEM_PROMPT,
        user_prompt,
    )
    print(result)
    inject_into_dashboard(result)
