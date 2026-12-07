---
srd-type: "note-rules"
section: "Class Options"
status: draft
pi-review: 2026-11-25
---

# Class Options Note Rules

What the notes in `class-options` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## class-option

| Key           | Required | Values                   |
| ------------- | -------- | ------------------------ |
| `srd-type`    | yes      | `class-option`           |
| `section`     | yes      | `Class Options`          |
| `option-type` | yes      | `text`                   |
| `class`       | yes      | list of `text`           |
| `level`       | no       | `number`                 |
| `replaces`    | no       | list of `text`           |
| `hit-die`     | no       | `d6`, `d8`, `d10`, `d12` |
| `bab`         | no       | `full`, `medium`, `weak` |
| `fort`        | no       | `good`, `poor`           |
| `ref`         | no       | `good`, `poor`           |
| `will`        | no       | `good`, `poor`           |
| `performance` | no       | list of `text`           |
| `ranks`       | no       | `number`                 |
| `spell-level` | no       | `number`                 |

A note's `option-type` is kebab-case, like a tag: lowercase words joined by hyphens (`rage-power`, `hunters-trick`).

Headings, in order:

1. `# (name)`

An archetype that changes its class's Hit Die, base attack bonus or saves carries the class's `hit-die`, `bab`, `fort`, `ref` or `will` key with the new value, only for what it changes, and the class note's matching line ("**Hit Die**: d8.", "**Base Attack Bonus**: Medium (3/4 per level).", "**Saving Throws**: Good Will, poor Fortitude and Reflex."), with "hit die", "base attack bonus" or "saving throws" in `replaces`.

A `masterpiece` note carries the `performance` categories it needs ranks in, the `ranks` it needs and the `spell-level` of the bard spell known it costs.

A `rage-power` note's first line under its heading links the Rage Powers overview and names the classes in its `class`: `_A [[rangoric-srd/class-options/rage-powers/Rage Powers|rage power]] (Ex) of the [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian]]._`, with its own (Ex) or (Su), or none where its book gives none, and ` and the [[rangoric-srd/classes/Skald#^skald-rage-powers|skald]]` after the barbarian when `class` includes Skald.

## overview

| Key        | Required | Values          |
| ---------- | -------- | --------------- |
| `srd-type` | yes      | `overview`      |
| `section`  | yes      | `Class Options` |

## Failing notes

![[rangoric-srd/class-options/Class Options Index.base#Failing]]
