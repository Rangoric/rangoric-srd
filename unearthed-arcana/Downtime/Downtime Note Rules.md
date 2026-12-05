---
srd-type: "note-rules"
section: "Unearthed Arcana"
status: draft
pi-review: 2026-12-04
---

# Downtime Note Rules

What the notes in `unearthed-arcana/Downtime` look like. Expands on [[rangoric-srd/unearthed-arcana/Unearthed Arcana Note Rules|Unearthed Arcana Note Rules]].

## downtime-room

| Key               | Required | Values             |
| ----------------- | -------- | ------------------ |
| `srd-type`        | yes      | `downtime-room`    |
| `section`         | yes      | `Unearthed Arcana` |
| `resource-create` | yes      | `text`             |
| `time`            | yes      | `text`             |
| `size`            | yes      | `text`             |
| `earnings`        | no       | `text`             |
| `benefit`         | no       | `text`             |
| `upgrade-to`      | no       | `text`             |
| `upgrade-from`    | no       | `text`             |

Headings, in order:

1. `# (name)`

## downtime-building

| Key               | Required | Values              |
| ----------------- | -------- | ------------------- |
| `srd-type`        | yes      | `downtime-building` |
| `section`         | yes      | `Unearthed Arcana`  |
| `resource-create` | yes      | `text`              |
| `rooms`           | yes      | `text`              |

Headings, in order:

1. `# (name)`

## downtime-team

| Key               | Required | Values             |
| ----------------- | -------- | ------------------ |
| `srd-type`        | yes      | `downtime-team`    |
| `section`         | yes      | `Unearthed Arcana` |
| `resource-create` | yes      | `text`             |
| `earnings`        | yes      | `text`             |
| `time`            | yes      | `text`             |
| `size`            | yes      | `text`             |
| `upgrade-from`    | no       | `text`             |
| `upgrade-to`      | no       | `text`             |

Headings, in order:

1. `# (name)`

## downtime-manager

| Key        | Required | Values             |
| ---------- | -------- | ------------------ |
| `srd-type` | yes      | `downtime-manager` |
| `section`  | yes      | `Unearthed Arcana` |
| `wage`     | yes      | `text`             |
| `skills`   | yes      | `text`             |

Headings, in order:

1. `# (name)`

## downtime-organization

| Key               | Required | Values                  |
| ----------------- | -------- | ----------------------- |
| `srd-type`        | yes      | `downtime-organization` |
| `section`         | yes      | `Unearthed Arcana`      |
| `resource-create` | yes      | `text`                  |
| `teams`           | yes      | `text`                  |

Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/unearthed-arcana/Unearthed Arcana Index.base#Failing Downtime]]
