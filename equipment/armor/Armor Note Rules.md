---
srd-type: "note-rules"
section: "Equipment"
status: draft
pi-review: 2026-11-25
---

# Armor Note Rules

What the notes in `equipment/armor` look like. Expands on [[rangoric-srd/equipment/Equipment Note Rules|Equipment Note Rules]].

## armor

| Key                | Required | Values                                           |
| ------------------ | -------- | ------------------------------------------------ |
| `srd-type`         | yes      | `armor`                                          |
| `section`          | yes      | `Equipment`                                      |
| `table-name`       | yes      | `text`                                           |
| `category`         | yes      | `light`, `medium`, `heavy`, `extra`              |
| `cost-gp`          | yes      | `number`                                         |
| `weight-lb`        | yes      | `number`                                         |
| `check-penalty`    | no       |                                                  |
| `spell-failure`    | no       | `number`                                         |
| `armor-bonus`      | no       | `number`                                         |
| `max-dex`          | no       | `number`                                         |
| `speed-30`         | no       | `number`                                         |
| `speed-20`         | no       | `number`                                         |
| `dr-armor-bonus`   | no       | `number`                                         |
| `damage-reduction` | no       | `1/–`, `2/–`, `3/–`, `none`, `4/–`, `5/–`, `6/–` |
| `image`            | yes      | `text`                                           |
| `cssclasses`       | yes      | list including `srd-card` and `srd-armor`        |

Headings, in order:

1. `# (name)`

Under the name comes the armor's card, which a script writes from the properties: the kind in italics, the picture, the facts as a list and a `^stats` line. Change the properties, not the card. The text follows it.

`image` links the picture (`"[[rangoric-art/pictures/chainmail.png]]"`). Armor with no picture of its own has `armor-default.png` there, so a search for that name finds the ones that still need one.

## shield

| Key             | Required | Values                                     |
| --------------- | -------- | ------------------------------------------ |
| `srd-type`      | yes      | `shield`                                   |
| `section`       | yes      | `Equipment`                                |
| `table-name`    | yes      | `text`                                     |
| `category`      | yes      | `shield`                                   |
| `cost-gp`       | yes      | `number`                                   |
| `weight-lb`     | yes      | `number`                                   |
| `check-penalty` | no       |                                            |
| `spell-failure` | no       | `number`                                   |
| `armor-bonus`   | no       | `number`                                   |
| `max-dex`       | no       | `number`                                   |
| `image`         | yes      | `text`                                     |
| `cssclasses`    | yes      | list including `srd-card` and `srd-shield` |

Headings, in order:

1. `# (name)`

Under the name comes the shield's card, which a script writes from the properties: the kind in italics, the picture, the facts as a list and a `^stats` line. Change the properties, not the card. The text follows it.

`image` links the picture (`"[[rangoric-art/pictures/buckler.png]]"`). A shield with no picture of its own has `shield-default.png` there, so a search for that name finds the ones that still need one.

## Failing notes

![[rangoric-srd/equipment/Equipment Index.base#Failing armor]]
