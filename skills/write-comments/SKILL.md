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

## Rewrite, never append

When you change code that has a comment, rewrite the comment so it describes the code as it is now. Do not add a clause
for the new case next to the old text. A comment never tells history: no "previously", "now also", "after the fix",
"no longer", "old rows". History belongs in the commit message and the ticket.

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
retell what the function that sets it already says. Cite a decision record or ticket by its id and stop; do not
summarise it.

## Never

- Commented-out code. Delete it; version control keeps it.
- A TODO without an owner, ticket or decision record.
- Restating the code (`// increment the counter`), the type, or the author and date.
- Comments written for the reviewer of this change ("as discussed", "per review") or for the agent ("note to self").

## Before you finish

For every comment you touched, check three things: it describes the current code only, each line adds something the
code does not show, and it is within the limits. Cut what fails.
