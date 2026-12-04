---
srd-type: "note-rules"
section: "Tags"
status: draft
pi-review: 2026-12-04
tags: [rangoric, rangoric/note-rules]
---

# Tags Note Rules

What the notes in `tags` look like. The whole-SRD rules are in the [README](../README.md#note-rules); Sweep and the "Check notes" workflow check both. How names are chosen is in the [[Tag Register]].

## tag

| Key        | Required | Values                                     |
| ---------- | -------- | ------------------------------------------ |
| `srd-type` | yes      | `tag`                                      |
| `section`  | yes      | `Tags`                                     |
| `used-as`  | yes      | list of `srd-type`, `note tag`, `card tag` |
| `goes-on`  | yes      | list of `text`                             |
| `home`     | no       | list of `text`                             |

One note per name, named by it (`fighter-bonus.md`), whether the name is used as an `srd-type`, a note tag, a card tag or several of them: a name means the same thing wherever it appears. A family of nested tags (`weapon-group/axes`) is one note, named by the family, listing its values. `goes-on` says what carries the name ("feats", "item cards"); `home` links the note that sets out the rule the name carries, when there is one. The text says what the name is for, in a sentence or two. Headings, in order:

1. `# (name)`

## Failing notes

![[rangoric-srd/tags/Tags Index.base#Failing]]
