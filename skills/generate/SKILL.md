---
name: generate
description: Replaces hand-written mechanical work with tools: generated types and clients from a schema, schema-first validation, migration generators, codemods for repeated edits, and libraries instead of home-made utilities. Use when a change means writing boilerplate, keeping two files in sync by hand, or making the same edit in many files.
license: MIT
---

# Generate, don't hand-write

Code that can be derived from a source should be derived by a tool. Hand-written copies drift, and the agent's time
goes into typing instead of design. This skill is the "how" for the `dry` skill's "one source per rule".

## 1. Spot mechanical work

Stop and look for a tool when you are about to:

- write a type, client or DTO that mirrors an API spec, a database table or another service's contract;
- write the same validation twice (form and server, client and API);
- copy a file from one repository or folder to another by hand;
- write a migration file's boilerplate, or SQL that the migration tool generates;
- make the same edit in more than about five files;
- write a utility for dates, money, ids, retries, parsing or validation.

## 2. Pick the source, generate the rest

Use what the project already has before adding a tool. Typical pairs:

| Source of truth | Generated from it | Examples |
|---|---|---|
| API spec (OpenAPI) | client types, clients, SDKs, docs | openapi-typescript, Hey API, orval, OpenAPI Generator |
| Database schema or migrations | query types and table classes | jOOQ codegen, Prisma, Drizzle, sqlc |
| One validation schema | the type and the runtime check | Zod, Valibot (TypeScript); class-validator decorators on the input class that also declares the GraphQL or HTTP shape, run by one global pipe (code-first NestJS); Bean Validation on one record (Java) |
| Migration tool | migration file and its name | the tool's own `generate` or `new` command |
| One enum or code list | constants in each language or app | a shared package, or codegen from the spec |

The source is the only file anyone edits. Generated files are never edited by hand: mark them as generated, regenerate
them in the build or with one documented command, and add a check (a snapshot test or a CI diff) that fails when they
are out of date.

## 3. Repeated edits use a codemod

A rename, a moved import, a changed call signature or one pattern applied across many files is done with a tool: the
IDE's refactoring, a codemod (jscodeshift, ts-morph, OpenRewrite for Java, comby), or a small script. Run it on a
clean tree, review the diff, run the tests, and say in the commit message that the change was mechanical and which
tool made it.

## 4. A library before a utility

Before writing a general-purpose helper, check the installed dependencies, then the language's standard library, then
a maintained library. Adding a dependency is a decision: prefer one that is already used, small and maintained, and
record one that would be hard to remove (an ADR, if the project keeps them).

## 5. When not to generate

- A one-off, used once, is written by hand.
- A generator that needs more setup than the code it replaces is not worth it until the third use.
- Never generate code that then needs hand edits to work: fix the source or the generator's settings instead.

## Review checklist

No hand-written type that mirrors a spec or schema the project already generates from; no generated file edited by
hand; no copy kept in sync by hand without a check; mechanical edits made by a tool and said so in the commit.
