# domain-translator

Turn a rough prompt into the one an expert would write, or describe an idea in the words of a field you know and get it back in the words of the field it belongs to.

It is one agent skill file plus a small CLI. It uses whatever model you already run. No API keys, no server, no proxy.

## What it does

**fix** takes a messy prompt and returns:

- the expert terms for what you meant, each with a plain meaning
- what an expert would specify that you left out
- a rewritten prompt, ready to paste

**translate** takes an idea written in one field's vocabulary (say Agile and git) and returns:

- a mapping table: source term, target term, what carries over, where it breaks
- concepts with no counterpart on either side (regulation, safety, liability and the like)
- the idea rewritten the way someone in the target field would write it
- the questions that person would ask first, and three words to learn next

## Example

You type:

> bro the game looks like ass theres way too much shit on the screen, i want it clean like elden ring where you just see the guy. and the roll feels floaty make it feel good. and the enemies are dumb as hell they just walk straight at you

Part of what came back (real output, Codex CLI):

> Reduce HUD clutter to create a clean gameplay view centered on the character, using Elden Ring as a visual reference. Keep essential information accessible and use contextual visibility where appropriate. Tune the dodge roll's timing, acceleration, deceleration, input responsiveness, animation, and recovery so it feels grounded and responsive. Improve enemy decision-making so enemies do more than walk directly toward the player...

Full runs, unedited:

- [Rage prompt to a game-design prompt](examples/01-garbage-prompt-to-game-design.md)
- [Software engineer describes a medical-robotics idea](examples/02-software-to-medical-robotics.md)
- [Backend engineer describes a freelancer contract](examples/03-software-to-contract-law.md)

## Install

Clone the repo:

```sh
git clone https://github.com/Tarzelf/domain-translator.git
cd domain-translator
```

### As an agent skill

Copy `skills/domain-translator` into your agent's skills folder:

| Agent | Folder |
| --- | --- |
| Cursor | `~/.cursor/skills/` |
| Claude Code | `~/.claude/skills/` |
| Codex | `~/.agents/skills/` |

```sh
mkdir -p ~/.claude/skills
cp -R skills/domain-translator ~/.claude/skills/
```

Then ask for it by name: `/domain-translator fix my prompt: ...` or `/domain-translator I'm a software engineer, put this in medical-robotics terms: ...`

### In any chat app

Paste `skills/domain-translator/SKILL.md` into the chat, then add `Mode: fix` or `Mode: translate`, the fields, and your text.

### With the CLI

Needs Python 3.10 or newer. No packages to install.

```sh
# print the full prompt, then paste it anywhere
bin/dt fix --to "game design" "the roll feels floaty, make it feel good"

# or pipe it straight into a model CLI you already use
bin/dt translate --from "software engineering" --to "medical robotics" \
  --run "codex exec --skip-git-repo-check -" < idea.txt

bin/dt fix --to "law" --run "claude -p" < rant.txt
```

`--run` takes any command that reads a prompt on stdin. `dt` itself never talks to a network.

## Tests

```sh
python3 -m unittest discover -s tests
```

The tests check prompt building and the CLI. They do not judge model output; the [examples](examples/) show that.

## Limits

- The mapping is only as good as the model's knowledge of both fields. For medicine, law or finance, treat the output as a vocabulary list and a set of questions for a real expert, not advice.
- Models sometimes add links. Open them before you trust them.
- "Where it breaks" is the most useful column. If a row says "holds" for something that sounds too easy, push back.

## Credits

- The idea: an xQc stream clip ([post by @drahirt](https://x.com/drahirt/status/2132409581922070632)) where he wished for a translator for his "garbage prompts", and a reply from [@www_superstudio](https://x.com/www_superstudio/status/2132433280758857735) suggesting a translator between any two fields.
- The method builds on [`/reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) and [`/sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT licensed. If you use Cursor or Claude Code, pstack is worth installing on its own. This repo adds a separate translate mode with a mapping table and runs from a plain CLI.

## License

MIT. See [LICENSE](LICENSE).
