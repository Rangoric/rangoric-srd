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

## ancestry-trait

| Key               | Required | Values           |
| ----------------- | -------- | ---------------- |
| `srd-type`        | yes      | `ancestry-trait` |
| `section`         | yes      | `Ancestries`     |
| `ancestry`        | yes      | `text`           |
| `replaces`        | yes      | `text`           |
| `ancestry-points` | no       | `number`         |

Headings, in order:

1. `# (name)`

## ancestry

| Key               | Required | Values                             |
| ----------------- | -------- | ---------------------------------- |
| `srd-type`        | yes      | `ancestry`                         |
| `section`         | yes      | `Ancestries`                       |
| `ancestry-points` | no       | `number`                           |
| `kind`            | yes      | `text`                             |
| `ability-scores`  | no       | `text`                             |
| `size`            | no       | `text`                             |
| `speed`           | no       | `text`                             |
| `image`           | yes      | `text`                             |
| `cssclasses`      | yes      | list of `srd-card`, `srd-ancestry` |

The note is laid out as a card: under its name, its creature type in italics, its picture, and its facts as a list, in order: Ability Scores (the ancestry's modifiers joined with commas, when it has any), Size, Speed. The vault's card style shows it that way in Obsidian and on the website, for the `cssclasses` named here. `kind`, `ability-scores`, `size` and `speed` repeat those for the Cards view of the index, written by a script from the note. An ancestry with no picture of its own names `ancestry-default.png`.

Then comes `## Ancestry Traits` and its list. The list is ordered by the [ancestry builder's](ancestry%20builder/Ancestry%20Builder%20Traits.md) trait categories: senses, defense, offense, movement, feat and skill, magical, other. A drawback sits with what it affects (light sensitivity with the senses, negative energy affinity with defense), not in a list of its own. Then Languages and Bonus Languages. There is no `Perks:` list.

An ancestry note that describes class levels, as [Ogre](Ogre.md) does, has instead who can take them, what a character needs to know before the first one, and the table of what each level gives.

## aspect-of-nature

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `aspect-of-nature` |
| `section`  | yes      | `Ancestries`       |

Headings, in order:

1. `# (name)`

## prestige-ancestry

| Key        | Required | Values              |
| ---------- | -------- | ------------------- |
| `srd-type` | yes      | `prestige-ancestry` |
| `section`  | yes      | `Ancestries`        |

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
