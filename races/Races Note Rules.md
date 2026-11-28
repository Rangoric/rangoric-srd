---
srd-type: "note-rules"
section: "Races"
status: draft
pi-review: 2026-11-25
tags: [rangoric, rangoric/note-rules]
---

# Races Note Rules

What the notes in `races` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## class-bonus

| Key        | Required | Values         |
| ---------- | -------- | -------------- |
| `srd-type` | yes      | `class-bonus`  |
| `section`  | yes      | `Races`        |
| `race`     | yes      | `text`         |
| `class`    | yes      | list of `text` |

Headings, in order:

1. `# (name)`

## racial-trait

| Key           | Required | Values         |
| ------------- | -------- | -------------- |
| `srd-type`    | yes      | `racial-trait` |
| `section`     | yes      | `Races`        |
| `race`        | yes      | `text`         |
| `replaces`    | yes      | `text`         |
| `race-points` | no       | `number`       |

Headings, in order:

1. `# (name)`

## race

| Key           | Required | Values   |
| ------------- | -------- | -------- |
| `srd-type`    | yes      | `race`   |
| `section`     | yes      | `Races`  |
| `race-points` | no       | `number` |

A race note's lines under its `## <Race>` heading, in order: Type, Size, Base Speed, then Ability Scores (one line, the race's modifiers joined with commas, when it has any), then `Racial Traits:` and its list. The list is ordered by the [race builder's](race%20builder/Race%20Builder%20Traits.md) trait categories: senses, defense, offense, movement, feat and skill, magical, other. A drawback sits with what it affects (light sensitivity with the senses, negative energy affinity with defense), not in a list of its own. Then Languages and Bonus Languages. There is no `Perks:` list.

## aspect-of-nature

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `aspect-of-nature` |
| `section`  | yes      | `Races`            |

Headings, in order:

1. `# (name)`

## prestige-race

| Key        | Required | Values          |
| ---------- | -------- | --------------- |
| `srd-type` | yes      | `prestige-race` |
| `section`  | yes      | `Races`         |

Headings, in order:

1. `# (name)`

## rules

| Key        | Required | Values  |
| ---------- | -------- | ------- |
| `srd-type` | yes      | `rules` |
| `section`  | yes      | `Races` |

Headings, in order:

1. `# (name)`

## overview

| Key        | Required | Values     |
| ---------- | -------- | ---------- |
| `srd-type` | yes      | `overview` |
| `section`  | yes      | `Races`    |

## Failing notes

![[rangoric-srd/races/Races Index.base#Failing]]
