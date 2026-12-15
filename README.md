# domain-translator

Turn a rough prompt into the one an expert would write, or describe an idea in the words of a field you know and get it back in the words of the field it belongs to.

It is one agent skill file plus a small optional CLI. Any agent can pick it up with no setup. It uses whatever model you already run. No API keys, no server, no proxy.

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

The skill is one file: [`skills/domain-translator/SKILL.md`](skills/domain-translator/SKILL.md). It has no dependencies. Copy it, or point your agent at it. To try it without cloning, give the agent this link: https://raw.githubusercontent.com/Tarzelf/domain-translator/main/skills/domain-translator/SKILL.md

To clone:

```sh
git clone https://github.com/Tarzelf/domain-translator.git
cd domain-translator
```

### Any agent, no install

Put [`AGENTS.md`](AGENTS.md) in the root of a project, or add its "When to use it" and "How to use it inline" sections to the `AGENTS.md` your agent already reads. The agent then reads SKILL.md when a prompt is rough or when someone asks to describe an idea in another field's terms.

Or give the agent the raw link above and ask it to save the file as a skill.

### Cursor

Skills: copy the folder into your skills directory.

```sh
mkdir -p ~/.cursor/skills
cp -R skills/domain-translator ~/.cursor/skills/
```

Rules: copy SKILL.md to `.cursor/rules/domain-translator.mdc` in your project and set it to apply when relevant, or paste its contents into a rule. You can also paste [`prompt.md`](prompt.md) into a rule.

### Claude Code

Skills folder:

```sh
mkdir -p ~/.claude/skills
cp -R skills/domain-translator ~/.claude/skills/
```

For one project, use `.claude/skills/` instead. The skill then shows up as `/domain-translator`, and Claude can also pick it up on its own from its description.

Plugin: the repo ships a plugin manifest in `.claude-plugin/plugin.json`, so you can load the folder as a plugin if you keep a local marketplace.

### Codex

Codex reads `AGENTS.md`. For one project, copy this repo's `AGENTS.md` and the `skills/` folder into the project root. For every project, add the contents of `AGENTS.md` to `~/.codex/AGENTS.md` and copy the skill folder to `~/.agents/skills/`.

### Shared skills used by a team of agents

Copy `skills/domain-translator/` into the shared skills folder your agents load, so every agent sees it. The frontmatter uses only `name` and `description`, so loaders that read the standard format will find it. Roll it out by giving each agent the raw link above.

### Generic agents

Copy `SKILL.md` into whatever folder the agent loads instructions from, or paste [`prompt.md`](prompt.md) into its system prompt.

### In any chat app

Paste [`prompt.md`](prompt.md) into ChatGPT, Grok, Claude or Gemini, then send your text. Start with `fix:` or `translate: software -> law:` to pick a mode, or let the model choose.

### With the CLI

Optional. Needs Python 3.10 or newer. No packages to install.

```sh
# print the self-contained prompt, then pipe it into a model CLI you already use
bin/dt --print | codex exec --skip-git-repo-check -

# print a full prompt for one input, then paste it anywhere
bin/dt fix --to "game design" "the roll feels floaty, make it feel good"

# or pipe it straight into a model CLI
bin/dt translate --from "software engineering" --to "medical robotics" \
  --run "codex exec --skip-git-repo-check -" < idea.txt

bin/dt fix --to "law" --run "claude -p" < rant.txt
```

`--run` takes any command that reads a prompt on stdin. `dt` itself never talks to a network.

## Tests

```sh
python3 -m unittest discover -s tests
```

The tests check prompt building, the CLI, and that [`prompt.md`](prompt.md) matches SKILL.md. If you edit SKILL.md, run `python3 scripts/build_prompt.py` to regenerate prompt.md. The tests do not judge model output; the [examples](examples/) show that.

## Limits

- The mapping is only as good as the model's knowledge of both fields. For medicine, law or finance, treat the output as a vocabulary list and a set of questions for a real expert, not advice.
- Models sometimes add links. Open them before you trust them.
- "Where it breaks" is the most useful column. If a row says "holds" for something that sounds too easy, push back.

## Credits

- The idea: an xQc stream clip ([post by @drahirt](https://x.com/drahirt/status/2132409581922070632)) where he wished for a translator for his "garbage prompts", and a reply from [@www_superstudio](https://x.com/www_superstudio/status/2132433280758857735) suggesting a translator between any two fields.
- The method builds on [`/reframe`](https://github.com/cursor/plugins/blob/main/pstack/skills/reframe/SKILL.md) and [`/sharpen`](https://github.com/cursor/plugins/blob/main/pstack/skills/sharpen/SKILL.md) from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan, MIT licensed. If you use Cursor or Claude Code, pstack is worth installing on its own. This repo adds a separate translate mode with a mapping table and runs from a plain CLI.

## License

MIT. See [LICENSE](LICENSE).
