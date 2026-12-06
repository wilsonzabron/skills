---
name: release
description: Versions and releases software the same way every time. Semantic versioning with the 0.x rule, the release note written with the change, one step that writes every version and one check that fails when they disagree, annotated tags that never move, and a GitHub release made from the changelog. Use when choosing a version bump, writing a changelog entry, cutting a release, tagging, publishing a GitHub release, or setting up versioning for a repository or monorepo. Bundles a version check for Claude plugin marketplaces.
license: MIT
---

# Release

A version number is a promise to the people who upgrade: it tells them whether an upgrade can break their work. A
release is the moment that promise is written down in four places that must agree: the version files, the changelog,
the tag and the release page. This skill keeps them in step.

The project's own rules (its decision records, contributing guide or release scripts) win where they differ.

## 1. Semantic versioning with the 0.x rule

Versions follow Semantic Versioning 2.0.0 (<https://semver.org>).

- **Start at `0.1.0`**, not `1.0.0`. "Major version zero (0.y.z) is for initial development. Anything MAY change at any
  time" (semver item 4). A first release has not met real use yet.
- **Below `1.0.0`:** a breaking change raises the minor number (`0.3.0` to `0.4.0`), an addition or a fix raises the
  patch number (`0.3.0` to `0.3.1`). Never raise the major number by accident: tools such as Changesets jump straight
  to `1.0.0` on a `major` bump, so refuse one below `1.0.0`.
- **`1.0.0` is its own decision**, made when people depend on the thing and its surface has settled: the API goes live,
  the props stop moving, the rules have been used on real work. Write down why when you make it.
- **From `1.0.0`:** breaking raises major, an addition minor, a fix patch.
- **A published version never changes.** A wrong release is fixed by the next patch, never by moving or deleting its
  tag or re-uploading the same number. The one exception: before anyone outside the team has installed it, the owner
  may renumber or withdraw a release. Record that in the changelog.

## 2. What counts as breaking

Breaking means someone who upgrades must change something, or gets different behaviour they relied on. Name it for the
kind of thing you ship:

| Kind | Breaking | Addition | Fix |
|---|---|---|---|
| Library or SDK | a public method, option, type or class renamed or removed, a default or behaviour callers rely on changed | a new method, option or type | a bug fixed without changing documented behaviour |
| HTTP API or event | a field, endpoint or event removed or renamed, a type or meaning changed, a new required input | a new optional field, endpoint or event | a wrong response corrected to match the docs |
| CLI or script | a flag or output format removed or changed | a new flag | a crash or wrong output fixed |
| Agent skill | a rule's meaning changed or removed, a renamed skill, plugin or bundled script argument | a new rule, section or script | clearer wording, a wrong example or link fixed |
| Configuration | a key renamed or removed, a default changed | a new optional key | a wrong default documented correctly |

When unsure, treat it as breaking. An unexpected break costs the user more than a version number costs you.

## 3. Write the note with the change

The release note is written in the same commit as the change, by whoever made it, while its effect is known. At release
time nobody remembers.

- **One place per change.** A `CHANGELOG.md` entry under an `Unreleased` heading, or a changeset file
  (`.changeset/*.md`) where Changesets is used.
- **Written for the person who upgrades**, not as a commit log: what changed for them and, for a breaking change, what
  they must do. No commit hashes, no ticket numbers they cannot open, no internal names.
- **Two sections per release** below `1.0.0`: "Changes for users" (breaking, with the action) and "Added and fixed". From
  `1.0.0`: "Changes for users", "Added", "Fixed". Rename "users" for the audience: merchants, apps, skill users.
- **Dated headings**, newest first: `## 0.4.0 (2026-12-06)`, or `## 2026-12-06` with one line per package in a monorepo.
- Changes nobody outside can see (tests, internal tooling, repository docs) need no note.

Format reference: Keep a Changelog (<https://keepachangelog.com/en/1.1.0/>).

## 4. Choose the shape: one version or one per package

For a repository with several packages, decide once and record it:

| Shape | Choose it when | Tags | Cost |
|---|---|---|---|
| One version for every package | packages ship together, users install several, support needs one number, or a registry needs plain `vX.Y.Z` tags (Packagist reads tags of split repositories) | `vX.Y.Z` | an unchanged package still gets a new version and a "No changes in this release" entry |
| One version per package | packages are installed independently and change at different speeds (plugins, skills, unrelated libraries) | `<package>-vX.Y.Z` | more tags, and a fix across packages gets several numbers |

## 5. One step writes, one check compares

List every place a version is written: package manifests, a `VERSION` file, a constant the client sends in its
`User-Agent`, a marketplace or plugin manifest, an install example in the README, the changelog heading. Then:

- **One command writes them all** from the decided version (Changesets `version`, release-please, or a small script).
  Nobody edits them by hand.
- **One check fails when they disagree**, and runs before every tag and in CI. For a Claude plugin marketplace, use
  `scripts/check_release.py` (section 8).
- The check also refuses a `major` bump below `1.0.0` where a tool would otherwise jump to `1.0.0`.

## 6. Tags

- **Annotated tags** (`git tag -a v0.4.0 -m "0.4.0"`), on the commit that holds the version files and the changelog for
  that version.
- **Never moved, never deleted.** Users, registries and caches have already read them.
- **Created and pushed only when the owner asks.** A pushed tag often starts a publish job, which is outward-facing and
  hard to undo. Check first: a clean working tree, the check in section 5 passing, and no tag of that name yet.

## 7. GitHub release

Make the release page from the changelog entry, not from the commit list:

```bash
gh release create v0.4.0 --title "0.4.0" --notes-file notes.md     # one version
gh release create my-skill-v0.4.0 --title "my-skill 0.4.0" --notes-file notes.md   # per package
```

- The notes are the changelog entry for that version, plus how to install or upgrade.
- Mark a pre-release version (`1.0.0-beta.2`) with `--prerelease`. A `0.x` version is a normal release.
- Attach build artefacts only when users download them from the page.

## 8. Claude plugin marketplaces

For a repository that publishes skills or plugins through `.claude-plugin/marketplace.json`, with one plugin per skill:

- Each plugin has its own `version` in `marketplace.json`, and its tag is `<skill>-vX.Y.Z`.
- `CHANGELOG.md` has dated headings, with one line per skill: `- <skill> X.Y.Z: <what changed for users>`.
- `python scripts/check_release.py <repo>` fails when a plugin's version has no changelog line naming it, when a skill
  folder listed in the manifest is missing, or when a version is not valid semver. With `--tags`, it also fails when a
  released version has no tag. Run it before every tag.
- After a release, users update with `/plugin marketplace update <marketplace>`, and a new plugin installs with
  `/plugin install <plugin>@<marketplace>`.

## 9. Pick the tool

- **Changesets** (<https://github.com/changesets/changesets>): JavaScript monorepos, a note file per change, `fixed`
  groups for one shared version. Pair it with a check that refuses `major` below `1.0.0`.
- **release-please** (<https://github.com/googleapis/release-please>): any language on GitHub, bumps from Conventional
  Commits (`fix:` patch, `feat:` minor, `!` or `BREAKING CHANGE:` major), opens a release pull request.
- **A small script**: a repository with no build tooling, such as a skills repository. Write the versions, check them,
  tag on request.

## 10. Release checklist

1. Every change since the last release has its note, in the right section.
2. Choose the bump from the notes (section 2), with the 0.x rule (section 1).
3. Run the write step, then the check (section 5). Read the diff of the version files and the changelog.
4. Commit: `chore(release): <package> X.Y.Z`.
5. Only when the owner asks: create the annotated tag, push the commit and the tag, and make the GitHub release from the
   changelog entry (sections 6 and 7).
6. Confirm the registry or marketplace shows the new version, and that a fresh install gets it.
