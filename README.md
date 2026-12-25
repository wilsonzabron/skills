# skills

Agent Skills and subagents for engineering work, for Claude Code and any client that reads the Agent Skills format.
Each skill is its own plugin, so a project enables only the ones it needs.

| Skill | What it does |
|---|---|
| [write-adr](skills/write-adr/SKILL.md) | Writes, supersedes or amends architecture decision records in a short MADR-based format, after checking the decision deserves one. Bundles a checker for the decisions folder. |
| [write-comments](skills/write-comments/SKILL.md) | Keeps code comments short and current: rewrite instead of append, one line per tag, no history, no commented-out code. |
| [dry](skills/dry/SKILL.md) | One place per rule, list and contract; find existing code before writing; wait for the third copy before abstracting. |
| [generate](skills/generate/SKILL.md) | Generates types, clients and validation from one source, uses migration generators and codemods, and prefers a library to a home-made utility. |
| [test-scope](skills/test-scope/SKILL.md) | Decides how many tests to write and where: effort by risk, one test per rule at the lowest layer, central cross-cutting checks, a startup test per app. Bundles scripts that measure a suite against open-source benchmarks. |
| [release](skills/release/SKILL.md) | Semver with the 0.x rule, release notes written with the change, one check that versions, changelog and tags agree, tags that never move, GitHub releases from the changelog. Bundles a check for plugin marketplaces. |

The `agents` plugin holds five Claude Code subagents. They are generic: each one takes build, test and check commands
from the project's `CLAUDE.md` and `.claude/rules/`, so a project keeps its own facts there.

| Agent | Model | What it does |
|---|---|---|
| [implementer](agents/implementer.md) | Opus 5.5 | Makes a change whose design is already decided, from an exact brief, with tests. Never commits. |
| [test-runner](agents/test-runner.md) | Haiku | Runs the tests and checks the caller names and reports only the failures. Never edits. |
| [search](agents/search.md) | Haiku | Finds where something lives in the codebase and how it connects. Read-only. |
| [lookup](agents/lookup.md) | Haiku | Looks a fact up in documentation or on the web and returns it with its sources. Read-only. |
| [reviewer](agents/reviewer.md) | Opus | Reviews one diff as a reader who did not write it: bugs, broken project rules, missing tests. Read-only. |

In Claude Code they appear as `agents:implementer`, `agents:reviewer` and so on. The caller can pass another model for
one task, for example Sonnet for an implementer doing a plain rename. Remove older copies of these agents from
`.claude/agents/` and `~/.claude/agents/`, so every project runs one definition.

## Install

Claude Code, as plugins:

```text
/plugin marketplace add wilsonzabron/skills
/plugin install adr@wilsonzabron-skills
/plugin install comments@wilsonzabron-skills
/plugin install dry@wilsonzabron-skills
/plugin install generate@wilsonzabron-skills
/plugin install tests@wilsonzabron-skills
/plugin install release@wilsonzabron-skills
/plugin install agents@wilsonzabron-skills
```

For a whole team, add them to the project's `.claude/settings.json`:

```json
{
  "extraKnownMarketplaces": {
    "wilsonzabron-skills": {
      "source": { "source": "github", "repo": "wilsonzabron/skills" },
      "autoUpdate": true
    }
  },
  "enabledPlugins": {
    "adr@wilsonzabron-skills": true,
    "comments@wilsonzabron-skills": true,
    "dry@wilsonzabron-skills": true,
    "generate@wilsonzabron-skills": true,
    "tests@wilsonzabron-skills": true,
    "release@wilsonzabron-skills": true,
    "agents@wilsonzabron-skills": true
  }
}
```

With `autoUpdate`, Claude Code checks the marketplace a few minutes into each session and installs a plugin's new
version when its `version` has changed; the update loads in the next session or after `/reload-plugins`. Without it,
run `claude plugin update <plugin>@wilsonzabron-skills`. Each machine needs read access to this GitHub repository.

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

## The test-scope scripts

```bash
python skills/test-scope/scripts/test_ratio.py <dir> [<dir> ...]
python skills/test-scope/scripts/test_kinds.py <dir> [--top N]
```

The first prints test lines per code line and tests per 1,000 code lines for each directory. The second sorts test
names into kinds (refusals, authentication, tenant, idempotency, behaviour) and lists the largest test files. Both read
Java, Kotlin, TypeScript, JavaScript, Python and Go.

## The release check

```bash
python skills/release/scripts/check_release.py . [--tags]
```

It fails when a plugin's version is not semver, a listed skill folder has no `SKILL.md`, or `CHANGELOG.md` has no line
naming the skill and version. With `--tags`, it also fails when the tag `<skill>-vX.Y.Z` is missing.

## Evals

`evals/<skill>/evals.json` holds test prompts with the expected behaviour, and `evals/<skill>/fixtures/` the files they
use. Run each prompt in a copy of the fixtures with the skill installed and compare the result with
`expected_behavior`.

## Licence

MIT. Sources and borrowed material are listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).
