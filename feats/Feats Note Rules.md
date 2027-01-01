---
srd-type: "note-rules"
section: "Feats"
status: draft
pi-review: 2026-11-25
---

# Feats Note Rules

What the notes in `feats` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## feat

| Key             | Required | Values                                  |
| --------------- | -------- | --------------------------------------- |
| `srd-type`      | yes      | `feat`                                  |
| `section`       | yes      | `Feats`                                 |
| `prerequisites` | no       | `text`                                  |
| `feat-type`     | no       | `General`, `Metamagic`, `Item Creation` |
| `kind`          | yes      | `text`                                  |
| `summary`       | yes      | `text`                                  |
| `cssclasses`    | yes      | list of `srd-card`, `srd-feat`          |

The note is laid out as a card: its kind in italics under its name, its prerequisites as a list (`- **Prerequisites** Str 13`) when it has any, then the text. The vault's card style shows it that way in Obsidian and on the website, for the `cssclasses` named here. `kind` (from its tags) and `summary` (from its Benefit) are written by a script, for the Cards view of the index.

Headings, in order:

1. `# (name)`

## combat-trick

A trick for a combat feat, in `stamina/` ([[rangoric-srd/feats/stamina/Stamina|Stamina]]). Its file name is `<Feat> (Combat Trick)`.

| Key        | Required | Values         |
| ---------- | -------- | -------------- |
| `srd-type` | yes      | `combat-trick` |
| `section`  | yes      | `Feats`        |
| `feat`     | yes      | link to feats  |

Headings, in order:

1. `# (name)`

## overview

| Key        | Required | Values     |
| ---------- | -------- | ---------- |
| `srd-type` | yes      | `overview` |
| `section`  | yes      | `Feats`    |

## Failing notes

![[rangoric-srd/feats/Feats Index.base#Failing]]
