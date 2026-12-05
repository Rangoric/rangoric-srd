---
srd-type: "note-rules"
section: "Rules"
status: draft
pi-review: 2026-12-04
---

# Afflictions Note Rules

What the notes in `rules/afflictions` look like. Expands on [[rangoric-srd/rules/Rules Note Rules|Rules Note Rules]].

## affliction

| Key               | Required | Values                                                  |
| ----------------- | -------- | ------------------------------------------------------- |
| `srd-type`        | yes      | `affliction`                                            |
| `section`         | yes      | `Rules`                                                 |
| `affliction-type` | yes      | `curse`, `disease`, `infestation`, `insanity`, `poison` |
| `attack`          | yes      | `text`                                                  |
| `effect`          | yes      | `text`                                                  |
| `attack-bonus`    | no       | `number`                                                |
| `frequency`       | no       | `text`                                                  |
| `delivery`        | no       | `text`                                                  |
| `cure`            | no       | `text`                                                  |
| `onset`           | no       | `text`                                                  |
| `price`           | no       | `text`                                                  |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/rules/Rules Index.base#Failing afflictions]]
