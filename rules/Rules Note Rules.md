---
srd-type: "note-rules"
section: "Rules"
status: draft
pi-review: 2026-11-25
---

# Rules Note Rules

What the notes in `rules` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both. Each subfolder's Note Rules expands on this one.

## trap

| Key         | Required | Values                |
| ----------- | -------- | --------------------- |
| `srd-type`  | yes      | `trap`                |
| `section`   | yes      | `Rules`               |
| `cr`        | yes      | `text`                |
| `trap-type` | yes      | `magic`, `mechanical` |
| `price`     | no       | `text`                |
| `weight`    | no       | `text`                |
| `gear-type` | no       | `text`                |

Headings, in order:

1. `# (name)`

## occult-ritual

| Key            | Required | Values                                                                                                           |
| -------------- | -------- | ---------------------------------------------------------------------------------------------------------------- |
| `srd-type`     | yes      | `occult-ritual`                                                                                                  |
| `section`      | yes      | `Occult Rituals`                                                                                                 |
| `school`       | yes      | `Abjuration`, `Conjuration`, `Divination`, `Enchantment`, `Evocation`, `Illusion`, `Necromancy`, `Transmutation` |
| `level`        | yes      | `number`                                                                                                         |
| `casting-time` | yes      | `text`                                                                                                           |
| `subschool`    | no       | `text`                                                                                                           |
| `descriptor`   | no       | list of `text`                                                                                                   |

Headings, in order:

1. `# (name)`

## spellblight

| Key        | Required | Values           |
| ---------- | -------- | ---------------- |
| `srd-type` | yes      | `spellblight`    |
| `section`  | yes      | `Spellblights`   |
| `severity` | yes      | `major`, `minor` |

Headings, in order:

1. `# (name)`

## plane

| Key        | Required | Values  |
| ---------- | -------- | ------- |
| `srd-type` | yes      | `plane` |
| `section`  | yes      | `Rules` |

Headings, in order:

1. `# (name)`

## condition

| Key        | Required | Values       |
| ---------- | -------- | ------------ |
| `srd-type` | yes      | `condition`  |
| `section`  | yes      | `Conditions` |

Headings, in order:

1. `# (name)`

## class-option

The runes and totems, which move to `class-options` later; this kind goes with them.

| Key           | Required | Values                      |
| ------------- | -------- | --------------------------- |
| `srd-type`    | yes      | `class-option`              |
| `section`     | yes      | `Class Options`             |
| `option-type` | yes      | `rune`, `totem`             |
| `class`       | yes      | `Rune Caster`, `Totem Mage` |

Headings, in order:

1. `# (name)`

## rule

| Key        | Required | Values  |
| ---------- | -------- | ------- |
| `srd-type` | yes      | `rule`  |
| `section`  | yes      | `Rules` |

Headings, in order:

1. `# (name)`

## overview

| Key        | Required | Values     |
| ---------- | -------- | ---------- |
| `srd-type` | yes      | `overview` |
| `section`  | yes      | `Rules`    |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/rules/Rules Index.base#Failing]]
