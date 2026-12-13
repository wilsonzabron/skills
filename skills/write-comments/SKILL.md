---
name: write-comments
description: Rules for writing and editing code comments and doc comments (Javadoc, JSDoc, TSDoc, docstrings, KDoc, inline comments) in any language. Use whenever you add, change or review a comment, and whenever you change code that already has one.
---

# Write comments

These rules hold in every language. A project's own comment rules add the language syntax (tag order, markup, where a
doc comment is required) and win where they are stricter. The project's writing rules (banned words, punctuation)
apply to comments too.

## What a comment is for

A comment says what the code cannot: why it exists, its contract (nulls, units, idempotency, thread-safety, transaction
expectations), and what happens when it fails. It never restates the code. If the names already say it, write nothing.

## Try the code first

Before writing a comment, try a better name, a type, an extracted function, or a test that pins the behaviour. Write
the comment only for what none of those can carry.

A workaround is the case code cannot carry, because its cause is outside the code: a vendor bug, an ordering need, a
race, a platform quirk. Its comment names that cause (an issue link, the bug, the ordering) and when the workaround can
go ("remove once venues migrate before events"). A workaround with no removal condition is technical debt.

Technical debt lives where the project tracks work: an issue tracker, a decision record, or a debt list in the repo.
The code carries only a pointer to that entry beside the shortcut, never a description of the debt. A project with no
such place marks the shortcut with a TODO naming its owner and its removal condition.

## Rewrite, never append

When you change code that has a comment, rewrite the comment so it describes the code as it is now. Do not add a clause
for the new case next to the old text. A comment never tells history: no "previously", "now also", "after the fix",
"no longer", "old rows". Nor does it tell plans: no "for now", "later", "will", "not yet". History belongs in the commit
message, plans wherever the project tracks work.

When you change a rule, search the code for comments that describe it (its identifiers and its terms), not only the
comment beside your change, and rewrite or delete each one.

If the rewritten comment no longer fits the limits below, the rule is in the wrong place: move it to the function that
enforces it, or to the decision record, and link it.

## Limits

- A summary is one sentence, at most 3 lines.
- A parameter, field or return description is one line. Leave it out when the name and type already say everything
  (`id`: the invoice id). Where the language's style requires the tag, keep it to a few words.
- A comment on a type or function is at most about 10 lines. Longer means a design doc or a decision record.
- An inline comment explains why the next step is there (a race, an ordering need, a vendor quirk), in one or two lines.
  A block that needs a paragraph becomes a function whose name says it.

## One source per rule

State a rule once, where it is enforced. Other comments link to it instead of repeating it: a data type's field does not
retell what the function that sets it already says. Cite a decision record by its id and stop; do not summarise it.
Cite a ticket only when it holds a rule the code cannot show and every reader of the code can open it; never to say
which ticket added the code. Name an outside model (a vendor's API, an RFC) once, on the type, not on each field.

A project convention (how modules are laid out, how contracts or tests are written) lives in the project's docs. A
file-level comment never restates it, and a file header never lists what the file contains: the names below it do.

## Never

- Commented-out code. Delete it; version control keeps it.
- A TODO without an owner, ticket or decision record.
- Restating the code (`// increment the counter`), the type, or the author and date.
- Repeating in other words a name the code already declares: a constraint, index, test title or enum value.
- Comments written for the reviewer of this change ("as discussed", "per review") or for the agent ("note to self").

## Before you finish

For every comment you touched, and every other comment in the same type, block or file header, check three things: it describes the current code only, each line adds something the
code does not show, and it is within the limits. Cut what fails.
