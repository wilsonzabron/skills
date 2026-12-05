# skills

Agent Skills for engineering work, for Claude Code and any client that reads the Agent Skills format. Each skill is
its own plugin, so a project enables only the ones it needs.

| Skill | What it does |
|---|---|
| [write-adr](skills/write-adr/SKILL.md) | Writes, supersedes or amends architecture decision records in a short MADR-based format, after checking the decision deserves one. Bundles a checker for the decisions folder. |
| [write-comments](skills/write-comments/SKILL.md) | Keeps code comments short and current: rewrite instead of append, one line per tag, no history, no commented-out code. |
| [dry](skills/dry/SKILL.md) | One place per rule, list and contract; find existing code before writing; wait for the third copy before abstracting. |
| [generate](skills/generate/SKILL.md) | Generates types, clients and validation from one source, uses migration generators and codemods, and prefers a library to a home-made utility. |

## Install

Claude Code, as plugins:

```text
/plugin marketplace add wilsonzabron/skills
/plugin install adr@wilsonzabron-skills
/plugin install comments@wilsonzabron-skills
/plugin install dry@wilsonzabron-skills
/plugin install generate@wilsonzabron-skills
```

For a whole team, add them to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "wilsonzabron-skills": { "source": { "source": "github", "repo": "wilsonzabron/skills" } }
  },
  "enabledPlugins": {
    "adr@wilsonzabron-skills": true,
    "comments@wilsonzabron-skills": true,
    "dry@wilsonzabron-skills": true,
    "generate@wilsonzabron-skills": true
  }
}
```

Any client that reads Agent Skills, with the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add wilsonzabron/skills
```

Or copy a folder from `skills/` into `.claude/skills/` (one project) or `~/.claude/skills/` (every project).

A project's own rules (its `CLAUDE.md`, contributing guide or docs) win where they differ from a skill.

## The ADR checker

```bash
python skills/write-adr/scripts/check_decisions.py docs/decisions
```

It checks file names, numbers, sections, status, index rows and the Amendments section, and exits with 1 on any
problem, so it can run in CI.

## Evals

`evals/<skill>/evals.json` holds test prompts with the expected behaviour, and `evals/<skill>/fixtures/` the files they
use. Run each prompt in a copy of the fixtures with the skill installed and compare the result with
`expected_behavior`.

## Licence

MIT. Sources and borrowed material are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
