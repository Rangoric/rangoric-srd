---
srd-type: "note-rules"
section: "Unearthed Arcana"
status: draft
pi-review: 2026-11-25
---

# Unearthed Arcana Note Rules

What the notes in `unearthed-arcana` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both. Each subfolder's Note Rules expands on this one.

## army

| Key             | Required | Values                                                                                     |
| --------------- | -------- | ------------------------------------------------------------------------------------------ |
| `srd-type`      | yes      | `army`                                                                                     |
| `section`       | yes      | `Unearthed Arcana`                                                                         |
| `xp`            | yes      | `text`                                                                                     |
| `alignment`     | yes      | `LG`, `NG`, `CG`, `LN`, `N`, `CN`, `LE`, `NE`, `CE`                                        |
| `size`          | yes      | `Fine`, `Diminutive`, `Tiny`, `Small`, `Medium`, `Large`, `Huge`, `Gargantuan`, `Colossal` |
| `creature-type` | yes      | `text`                                                                                     |
| `hp`            | yes      | `text`                                                                                     |
| `acr`           | yes      | `text`                                                                                     |
| `dv`            | yes      | `text`                                                                                     |
| `om`            | yes      | `text`                                                                                     |
| `speed`         | yes      | `text`                                                                                     |
| `consumption`   | yes      | `text`                                                                                     |
| `part-of`       | yes      | link to unearthed-arcana                                                                   |
| `special`       | no       | `text`                                                                                     |
| `tactics`       | no       | `text`                                                                                     |
| `note`          | no       | `text`                                                                                     |
| `resources`     | no       | `text`                                                                                     |

Headings, in order:

1. `# (name)`

## bloodline

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `bloodline`        |
| `section`  | yes      | `Unearthed Arcana` |

Headings, in order:

1. `# (name)`

## vehicle

| Key              | Required | Values                                                                                     |
| ---------------- | -------- | ------------------------------------------------------------------------------------------ |
| `srd-type`       | yes      | `vehicle`                                                                                  |
| `section`        | yes      | `Unearthed Arcana`                                                                         |
| `vehicle-type`   | yes      | `air`, `land`, `water`                                                                     |
| `size`           | yes      | `Fine`, `Diminutive`, `Tiny`, `Small`, `Medium`, `Large`, `Huge`, `Gargantuan`, `Colossal` |
| `squares`        | yes      | `text`                                                                                     |
| `cost`           | yes      | `text`                                                                                     |
| `ac`             | yes      | `text`                                                                                     |
| `hardness`       | yes      | `text`                                                                                     |
| `hp`             | yes      | `text`                                                                                     |
| `base-save`      | yes      | `text`                                                                                     |
| `maximum-speed`  | yes      | `text`                                                                                     |
| `acceleration`   | yes      | `text`                                                                                     |
| `cmb`            | yes      | `text`                                                                                     |
| `cmd`            | yes      | `text`                                                                                     |
| `ramming-damage` | yes      | `text`                                                                                     |
| `propulsion`     | yes      | `text`                                                                                     |
| `driving-check`  | yes      | `text`                                                                                     |
| `part-of`        | yes      | link to unearthed-arcana                                                                   |
| `forward-facing` | no       | `text`                                                                                     |
| `driving-device` | no       | `text`                                                                                     |
| `driving-space`  | no       | `text`                                                                                     |
| `decks`          | no       | `text`                                                                                     |
| `crew`           | no       | `text`                                                                                     |
| `weapons`        | no       | `text`                                                                                     |
| `passengers`     | no       | `text`                                                                                     |

Headings, in order:

1. `# (name)`

## trait

| Key          | Required | Values             |
| ------------ | -------- | ------------------ |
| `srd-type`   | yes      | `trait`            |
| `section`    | yes      | `Unearthed Arcana` |
| `trait-type` | yes      | `campaign`         |

Headings, in order:

1. `# (name)`

## rule

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `rule`             |
| `section`  | yes      | `Unearthed Arcana` |

Headings, in order:

1. `# (name)`

## overview

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `overview`         |
| `section`  | yes      | `Unearthed Arcana` |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/unearthed-arcana/Unearthed Arcana Index.base#Failing]]
