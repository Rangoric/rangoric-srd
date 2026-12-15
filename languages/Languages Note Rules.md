---
srd-type: "note-rules"
section: "Languages"
status: draft
pi-review: 2026-11-30
---

# Languages Note Rules

What the notes in `languages` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## language

| Key        | Required | Values      |
| ---------- | -------- | ----------- |
| `srd-type` | yes      | `language`  |
| `section`  | yes      | `Languages` |

One note per language. Its card's id is `language-` and the language's name in lowercase (`language-common`), so it never takes an ancestry's id, and it has the `language` tag. The card says it is known: `on: Known Language`, `type: base`, `magnitude: 1`, `for:` its own id, which the [[rangoric-srd/skills/Linguistics#Languages|Bonus Language and Linguistics Language]] cards' prerequisites ask about. A secret language (Druidic) also has the `secret-language` tag. Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/languages/Languages Index.base#Failing]]
