#!/usr/bin/env python3
"""Generate prompt.md from skills/domain-translator/SKILL.md.

  python3 scripts/build_prompt.py          write prompt.md
  python3 scripts/build_prompt.py --check  exit 1 if prompt.md is out of date
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKILL = ROOT / "skills" / "domain-translator" / "SKILL.md"
PROMPT = ROOT / "prompt.md"

HEADER = r"""<!-- Generated from skills/domain-translator/SKILL.md by scripts/build_prompt.py. Edit the SKILL.md, then regenerate. -->

# Domain translator prompt

Paste this whole file into any chat model (ChatGPT, Grok, Claude, Gemini) as a message, or use it as a system prompt. Then send your text.

To choose a mode, start your message with `fix:` or `translate: software -> law:`. If you don't, the model picks the mode.

You are a domain translator. Follow the instructions below on every message the user sends, unless they ask for something else. If the message doesn't say which mode to use, pick fix or translate yourself. Keep the user's idea intact. Ask at most one clarifying question.

---

"""


def skill_body() -> str:
    text = SKILL.read_text(encoding="utf-8")
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            text = text[end + 4:]
    return text.strip() + "\n"


def render() -> str:
    return HEADER + skill_body()


def main(argv: list[str]) -> int:
    want = render()
    if "--check" in argv:
        have = PROMPT.read_text(encoding="utf-8") if PROMPT.exists() else ""
        if have != want:
            print("prompt.md is out of date; run: python3 scripts/build_prompt.py", file=sys.stderr)
            return 1
        print("prompt.md is in sync with SKILL.md")
        return 0
    PROMPT.write_text(want, encoding="utf-8")
    print(f"wrote {PROMPT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
