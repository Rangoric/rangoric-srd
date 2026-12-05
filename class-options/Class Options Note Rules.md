---
srd-type: "note-rules"
section: "Class Options"
status: draft
pi-review: 2026-11-25
---

# Class Options Note Rules

What the notes in `class-options` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## class-option

| Key           | Required | Values          |
| ------------- | -------- | --------------- |
| `srd-type`    | yes      | `class-option`  |
| `section`     | yes      | `Class Options` |
| `option-type` | yes      | `text`          |
| `class`       | yes      | list of `text`  |
| `level`       | no       | `number`        |
| `replaces`    | no       | list of `text`  |

A note's `option-type` is kebab-case, like a tag: lowercase words joined by hyphens (`rage-power`, `hunters-trick`).

Headings, in order:

1. `# (name)`

A `rage-power` note's first line under its heading links the Rage Powers overview and names the classes in its `class`: `_A [[rangoric-srd/class-options/rage-powers/Rage Powers|rage power]] (Ex) of the [[rangoric-srd/classes/Barbarian#^barbarian-rage-powers|barbarian]]._`, with its own (Ex) or (Su), or none where its book gives none, and ` and the [[rangoric-srd/classes/Skald#^skald-rage-powers|skald]]` after the barbarian when `class` includes Skald.

## overview

| Key        | Required | Values          |
| ---------- | -------- | --------------- |
| `srd-type` | yes      | `overview`      |
| `section`  | yes      | `Class Options` |

## Failing notes

![[rangoric-srd/class-options/Class Options Index.base#Failing]]
