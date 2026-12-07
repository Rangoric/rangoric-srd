---
srd-type: "note-rules"
section: "Epic"
status: draft
pi-review: 2026-11-25
---

# Epic Note Rules

What the notes in `epic` look like: the epic rules, and the epic feats (`epic/feats/`) and magic items (`epic/magic-items/`), kept apart from the others for now. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## overview

| Key        | Required | Values     |
| ---------- | -------- | ---------- |
| `srd-type` | yes      | `overview` |
| `section`  | yes      | `Epic`     |

## feat

| Key             | Required | Values                                  |
| --------------- | -------- | --------------------------------------- |
| `srd-type`      | yes      | `feat`                                  |
| `section`       | yes      | `Epic`                                  |
| `prerequisites` | no       | `text`                                  |
| `feat-type`     | no       | `General`, `Metamagic`, `Item Creation` |

Headings, in order:

1. `# (name)`

## combat-trick

A trick for an epic combat feat, in `epic/feats/stamina/` ([[rangoric-srd/feats/stamina/Stamina|Stamina]]). Its file name is `<Feat> (Combat Trick)`.

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `combat-trick`     |
| `section`  | yes      | `Epic`             |
| `feat`     | yes      | link to epic/feats |

Headings, in order:

1. `# (name)`

## magic-item

| Key             | Required | Values       |
| --------------- | -------- | ------------ |
| `srd-type`      | yes      | `magic-item` |
| `section`       | yes      | `Epic`       |
| `price`         | no       | `text`       |
| `prerequisites` | no       | `text`       |
| `caster-level`  | no       | `number`     |
| `aura`          | no       | `text`       |
| `cost`          | no       | `text`       |
| `weight`        | no       | `text`       |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/epic/Epic Index.base#Failing]]
