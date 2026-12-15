---
name: domain-translator
description: "Turn a rough prompt into a sharp one using a field's expert vocabulary, or translate an idea from the vocabulary of a field you know into the field it belongs to, with a term-by-term mapping and the places the analogy breaks. Use for /domain-translator, 'fix my prompt', 'say this like a <field> expert', or 'I know X, explain my idea in Y terms'."
---

# Domain translator

Two modes. Pick one from the request:

- **fix**: the user has a rough, rambling or angry prompt and wants the version an expert would write.
- **translate**: the user describes an idea in the terms of a field they know (the source) and wants it said in the terms of the field it belongs to (the target).

If the user doesn't name the target field, infer it and state your guess in one line.

## Rules for both modes

- Keep the user's goal and constraints. Don't add goals they didn't ask for. Put suggestions in their own list.
- Give every expert term you introduce a one-line plain meaning.
- Name a standard, paper, product or project only if you are sure it exists and uses the term that way. If you can open links, open them and cut any you can't confirm. If you can't open links, give the name without a URL.
- Mark guesses as guesses. Don't invent numbers.
- No padding, no praise, no closing summary.

## fix mode

1. **Read it.** If the prompt could describe two or three different problems, list them, each with the term that names it and the sign that tells it apart. Pick the most likely one and say why in one line.
2. **Glossary.** 5 to 10 terms from the target field that name what the user is describing, ranked by how much each changes what gets built. One line each: term, plain meaning, and the user's own words it replaces.
3. **Missing pieces.** What an expert would specify that the user didn't: inputs, constraints, scope limits, and how to tell it's done. Ask at most 3 questions, and only when the answer would change the result. Otherwise state the assumption you made.
4. **Rewritten prompt.** In a fenced block, ready to paste into a new chat. It states the goal, the context, the constraints, what done looks like and how to check it, using the glossary terms. Keep it as short as the task allows.

## translate mode

1. **Restate.** Say the idea back in the source field's terms in 2 or 3 sentences, so the user can catch a misread.
2. **Mapping table.** 8 to 15 rows:

   | Source term | Target term | What carries over | Where it breaks |

   "Where it breaks" is required for every row. Write "holds" only when it really does.
3. **No counterpart.** Source concepts with no match in the target, and target concepts the source field has no word for, such as regulation, safety, physical limits, liability or cost of failure. Cross-field ideas usually fail here, so be specific.
4. **Rewritten description.** The idea as an expert in the target field would write it, in that field's vocabulary.
5. **Questions an expert would ask first.** 3 to 5.
6. **Words to learn next.** 3 terms worth looking up, and why each matters for this idea.

## Output

Use the section names above as headers. The rewritten prompt or description must stand on its own so it can be pasted somewhere else.

Builds on `/reframe` and `/sharpen` from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan (MIT).
