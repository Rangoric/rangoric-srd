---
srd-type: "note-rules"
section: "Ancestries"
status: draft
pi-review: 2026-11-25
---

# Ancestries Note Rules

What the notes in `ancestries` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## class-bonus

| Key        | Required | Values         |
| ---------- | -------- | -------------- |
| `srd-type` | yes      | `class-bonus`  |
| `section`  | yes      | `Ancestries`   |
| `ancestry` | yes      | `text`         |
| `class`    | yes      | list of `text` |

Headings, in order:

1. `# (name)`

## racial-trait

| Key           | Required | Values         |
| ------------- | -------- | -------------- |
| `srd-type`    | yes      | `racial-trait` |
| `section`     | yes      | `Ancestries`   |
| `ancestry`    | yes      | `text`         |
| `replaces`    | yes      | `text`         |
| `race-points` | no       | `number`       |

Headings, in order:

1. `# (name)`

## race

| Key           | Required | Values       |
| ------------- | -------- | ------------ |
| `srd-type`    | yes      | `race`       |
| `section`     | yes      | `Ancestries` |
| `race-points` | no       | `number`     |

An ancestry note's lines under its `## <Ancestry>` heading, in order: Type, Size, Base Speed, then Ability Scores (one line, the ancestry's modifiers joined with commas, when it has any), then `Ancestry Traits:` and its list. The list is ordered by the [ancestry builder's](ancestry%20builder/Ancestry%20Builder%20Traits.md) trait categories: senses, defense, offense, movement, feat and skill, magical, other. A drawback sits with what it affects (light sensitivity with the senses, negative energy affinity with defense), not in a list of its own. Then Languages and Bonus Languages. There is no `Perks:` list.

## aspect-of-nature

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `aspect-of-nature` |
| `section`  | yes      | `Ancestries`       |

Headings, in order:

1. `# (name)`

## prestige-race

| Key        | Required | Values          |
| ---------- | -------- | --------------- |
| `srd-type` | yes      | `prestige-race` |
| `section`  | yes      | `Ancestries`    |

Headings, in order:

1. `# (name)`

## rule

| Key        | Required | Values       |
| ---------- | -------- | ------------ |
| `srd-type` | yes      | `rule`       |
| `section`  | yes      | `Ancestries` |

Headings, in order:

1. `# (name)`

## overview

| Key        | Required | Values       |
| ---------- | -------- | ------------ |
| `srd-type` | yes      | `overview`   |
| `section`  | yes      | `Ancestries` |

## Failing notes

![[rangoric-srd/ancestries/Ancestries Index.base#Failing]]
