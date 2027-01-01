---
srd-type: "note-rules"
section: "Classes"
status: draft
pi-review: 2026-11-25
---

# Classes Note Rules

What the notes in `classes` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both.

## class

| Key            | Required | Values                          |
| -------------- | -------- | ------------------------------- |
| `srd-type`     | yes      | `class`                         |
| `section`      | yes      | `Classes`                       |
| `hit-die`      | yes      | `d8`, `d10`, `d6`, `d12`        |
| `bab`          | yes      | `medium`, `full`, `weak`        |
| `fort`         | yes      | `good`, `poor`                  |
| `ref`          | yes      | `poor`, `good`                  |
| `will`         | yes      | `good`, `poor`                  |
| `skill-points` | no       | `text`                          |
| `alignment`    | no       | `text`                          |
| `ancestry`     | no       | `text`                          |
| `kind`         | yes      | `text`                          |
| `image`        | yes      | `text`                          |
| `cssclasses`   | yes      | list of `srd-card`, `srd-class` |

The note is laid out as a card: under its name, its kind in italics, its picture, then its Hit Die, Attack Bonus (Full is 1 per level, 3/4 and 1/2 that much per level), Good Saves (the others are poor), Skill Points at each level and Alignment as a list, which a script writes from the properties. The vault's card style shows it that way in Obsidian and on the website, for the `cssclasses` named here. A class with no picture of its own names `class-default.png`.

## overview

| Key        | Required | Values     |
| ---------- | -------- | ---------- |
| `srd-type` | yes      | `overview` |
| `section`  | yes      | `Classes`  |

## Failing notes

![[rangoric-srd/classes/Classes Index.base#Failing]]
