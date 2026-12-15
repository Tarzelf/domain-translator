# Rage prompt to a game-design prompt

Real output. Produced on 2026-12-15 by piping the prompt from `dt` into the Codex CLI (`codex exec`, model gpt-6.1-terra, read-only sandbox). Not edited, apart from shifting headings down one level.

## Command

```sh
bin/dt fix --to "game design" --run "codex exec --skip-git-repo-check -" < input.txt
```

## Input

> bro the game looks like ass theres way too much shit on the screen, i want it clean like elden ring where you just see the guy. and the roll feels floaty make it feel good. and the enemies are dumb as hell they just walk straight at you

## Output

### Read it

Three issues are present:

- **HUD clutter** — too many interface elements compete with the game view; the sign is that meters, icons, or other overlays obscure the character and action.
- **Dodge-roll game feel** — the roll lacks convincing timing or movement; the sign is that the player describes it as “floaty.”
- **Enemy behavior** — enemies use predictable pursuit; the sign is that they walk straight toward the player.

The most likely scope is all three: the input explicitly asks for changes to the screen, the roll, and enemies.

### Glossary

1. **HUD (heads-up display)** — information overlaid on gameplay, such as health bars and icons; replaces “way too much shit on the screen.”
2. **Contextual visibility** — showing interface elements when relevant and hiding them otherwise; gives a concrete interpretation to “clean.”
3. **Dodge-roll timing** — the duration and timing of the roll’s movement and recovery; replaces “the roll feels floaty.”
4. **Acceleration and deceleration** — how quickly movement gains and loses speed; helps specify “make it feel good.”
5. **Input responsiveness** — how quickly the character reacts to the player’s command; helps specify “make it feel good.”
6. **Recovery** — the period after a move before the character can act again; helps specify how the roll should feel.
7. **Enemy decision-making** — the rules enemies use to choose actions; replaces “the enemies are dumb.”
8. **Spacing** — how an enemy manages its distance from the player; addresses “they just walk straight at you.”
9. **Attack telegraph** — a visible or audible cue that an attack is coming; helps make varied enemy actions readable.

### Missing pieces

- **Assumption:** The Elden Ring comparison describes the desired minimal gameplay view, not a request to copy its visual assets or exact interface.
- **Assumption:** Preserve essential player information, showing it contextually where appropriate.
- **Assumption:** Judge the roll and enemies through playable testing, rather than setting numerical timings without a baseline.

1. What game, engine, or existing build should be changed?
2. Which interface elements must remain visible at all times, if any?
3. What specifically feels floaty about the roll: slow startup, travel, stopping, recovery, or the animation?

### Rewritten prompt

```text
Improve the existing game's gameplay presentation and combat feel.

- Reduce HUD clutter to create a clean gameplay view centered on the character, using Elden Ring as a visual reference. Keep essential information accessible and use contextual visibility where appropriate.
- Tune the dodge roll's timing, acceleration, deceleration, input responsiveness, animation, and recovery so it feels grounded and responsive.
- Improve enemy decision-making so enemies do more than walk directly toward the player. Give them deliberate spacing and varied actions, with readable attack telegraphs.

Playtest the result. Check that the character and action remain easy to see, the roll responds promptly and has a convincing sense of weight, and enemies use discernible choices instead of constant direct pursuit. Preserve the game's existing identity and mechanics unless a change is needed to meet these goals.
```
