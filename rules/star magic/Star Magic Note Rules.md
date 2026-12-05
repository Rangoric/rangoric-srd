---
srd-type: "note-rules"
section: "Star Magic"
status: draft
pi-review: 2026-12-04
---

# Star Magic Note Rules

What the notes in `rules/star magic` look like. Expands on [[rangoric-srd/rules/Rules Note Rules|Rules Note Rules]].

## star

| Key                | Required | Values         |
| ------------------ | -------- | -------------- |
| `srd-type`         | yes      | `star`         |
| `section`          | yes      | `Star Magic`   |
| `school`           | yes      | `Star`         |
| `call-level`       | yes      | `number`       |
| `aspect`           | yes      | `text`         |
| `components`       | yes      | list of `text` |
| `casting-time`     | yes      | `text`         |
| `range`            | yes      | `text`         |
| `duration`         | yes      | `text`         |
| `defense`          | yes      | `text`         |
| `spell-resistance` | yes      | `text`         |
| `target`           | no       | `text`         |
| `area`             | no       | `text`         |
| `descriptor`       | no       | list of `text` |

Headings, in order:

1. `# (name)`

## constellation

| Key                | Required | Values                 |
| ------------------ | -------- | ---------------------- |
| `srd-type`         | yes      | `constellation`        |
| `section`          | yes      | `Star Magic`           |
| `school`           | yes      | `Star`                 |
| `call-level`       | yes      | `number`               |
| `stars`            | yes      | list of links to rules |
| `components`       | yes      | list of `text`         |
| `casting-time`     | yes      | `text`                 |
| `range`            | yes      | `text`                 |
| `duration`         | yes      | `text`                 |
| `defense`          | yes      | `text`                 |
| `spell-resistance` | yes      | `text`                 |
| `target`           | no       | `text`                 |
| `area`             | no       | `text`                 |
| `effect`           | no       | `text`                 |
| `descriptor`       | no       | list of `text`         |

Headings, in order:

1. `# (name)`

## rule

| Key        | Required | Values       |
| ---------- | -------- | ------------ |
| `srd-type` | yes      | `rule`       |
| `section`  | yes      | `Star Magic` |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/rules/Rules Index.base#Failing star magic]]
