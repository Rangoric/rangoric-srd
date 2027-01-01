---
srd-type: "note-rules"
section: "Traits"
status: draft
pi-review: 2026-11-25
---

# Traits Note Rules

What the notes in `traits` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## trait

| Key          | Required | Values                          |
| ------------ | -------- | ------------------------------- |
| `srd-type`   | yes      | `trait`                         |
| `section`    | yes      | `Traits`                        |
| `trait-type` | yes      | `text`                          |
| `kind`       | yes      | `text`                          |
| `summary`    | yes      | `text`                          |
| `cssclasses` | yes      | list of `srd-card`, `srd-trait` |

The note is laid out as a card: its kind in italics under its name, linked to the rules for that kind, its ancestry as a list (`- **Ancestry** Dwarf`) when only one can take it, then the text. The vault's card style shows it that way in Obsidian and on the website, for the `cssclasses` named here. `kind` and `summary` (the rule in short, from its text) are written by a script, for the Cards view of the index.

Headings, in order:

1. `# (name)`

## rule

| Key        | Required | Values   |
| ---------- | -------- | -------- |
| `srd-type` | yes      | `rule`   |
| `section`  | yes      | `Traits` |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/traits/Traits Index.base#Failing]]
