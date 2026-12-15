# AGENTS.md

This repo holds one skill, `domain-translator`. Any coding agent can use it by reading the skill file. Nothing to install, no CLI, no API key.

## When to use it

- The user gives a rough, vague, rambling or angry ("garbage") prompt and wants it fixed, cleaned up, sharpened or translated.
- The user asks to explain or describe an idea from one field in another field's terms, for example a software engineer describing a medical-robotics, law or finance idea.
- The user's request is too vague to act on, and the missing piece is the right words for what they mean.

Skip it when the user gives a clear task and wants it done. Do the task.

## How to use it inline

1. Read [`skills/domain-translator/SKILL.md`](skills/domain-translator/SKILL.md).
2. Pick the mode: **fix** for a rough prompt, **translate** for an idea moving from one field's vocabulary to another's.
3. Follow that mode's steps and output format from SKILL.md.
4. Keep the user's idea, goal and constraints intact. Ask at most one clarifying question.

If you applied it on your own, show the rewritten prompt or description in a fenced block and ask whether to go ahead with it or keep the original.

## Other files

- [`prompt.md`](prompt.md): the same instructions as one self-contained prompt, for pasting into a chat model or a system prompt. Generated from SKILL.md.
- [`README.md`](README.md): install notes for each agent, examples, and the CLI.
- [`examples/`](examples/): real runs.
