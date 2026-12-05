# write-comments

An Agent Skill that keeps code comments short and current, in any language. Comments tend to grow when an agent fixes
code: each fix adds a clause to the comment above it, and the comment ends up telling the history of the code. This
skill makes the agent rewrite the comment to describe the code as it is now.

The rules:

- a comment says why, the contract, and what happens on failure, never what the code already shows;
- a changed comment is rewritten, not appended to, and never tells history;
- a summary is one sentence, a parameter or return description one line, a type or function comment about 10 lines;
- a rule is stated once, where it is enforced, and other comments link to it;
- no commented-out code, no TODO without an owner or ticket.

Language syntax (Javadoc tags, JSDoc, docstring style) stays in each project's own rules, which win where they are
stricter.

## Install

Claude Code, as a plugin:

```text
/plugin marketplace add wilsonzabron/comments-skill
/plugin install comments@comments-skill
```

For a whole team, add it to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "comments-skill": { "source": { "source": "github", "repo": "wilsonzabron/comments-skill" } }
  },
  "enabledPlugins": { "comments@comments-skill": true }
}
```

Any client that reads Agent Skills, with the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add wilsonzabron/comments-skill
```

Or copy `skills/write-comments/` into `.claude/skills/` (one project) or `~/.claude/skills/` (every project).

## Evals

`evals/evals.json` holds three cases on `evals/fixtures/invoice.ts`: a change to commented code, a comment review, and a
comment on a function whose name already says what it does. Run each prompt in a copy of `evals/` with the skill
installed and compare the result with `expected_behavior`.

## Sources

The "self-explanatory" exception follows the Google Java Style Guide, section 7.3.1
(https://google.github.io/styleguide/javaguide.html#s7.3.1-javadoc-exception-self-explanatory).

## Licence

MIT.
