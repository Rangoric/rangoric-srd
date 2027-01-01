---
srd-type: "note-rules"
section: "Equipment"
status: draft
pi-review: 2026-11-25
---

# Weapons Note Rules

What the notes in `equipment/weapons` look like. Expands on [[rangoric-srd/equipment/Equipment Note Rules|Equipment Note Rules]].

## weapon

| Key             | Required | Values                                                                              |
| --------------- | -------- | ----------------------------------------------------------------------------------- |
| `srd-type`      | yes      | `weapon`                                                                            |
| `section`       | yes      | `Equipment`                                                                         |
| `table-name`    | yes      | `text`                                                                              |
| `category`      | yes      | `two-handed`, `ranged`, `light`, `one-handed`, `ammunition`, `unarmed`, `accessory` |
| `cost-gp`       | no       |                                                                                     |
| `weight-lb`     | no       |                                                                                     |
| `proficiency`   | no       | `exotic`, `martial`, `simple`                                                       |
| `damage-type`   | no       | `text`                                                                              |
| `damage-medium` | no       | `text`                                                                              |
| `critical`      | no       | `text`                                                                              |
| `damage-small`  | no       | `text`                                                                              |
| `special`       | no       | list of `text`                                                                      |
| `range-ft`      | no       | `number`                                                                            |
| `image`         | yes      | `text`                                                                              |
| `cssclasses`    | yes      | list including `srd-card` and `srd-weapon`                                          |

Headings, in order:

1. `# (name)`

Under the name comes the weapon's card, which a script writes from the properties: the kind in italics, the picture, the facts as a list and a `^stats` line. Change the properties, not the card. The weapon's text follows it.

`image` links the weapon's picture (`"[[rangoric-art/pictures/longsword.png]]"`). A weapon with no picture of its own has `weapon-default.png` there, so a search for that name finds the weapons that still need one. `critical` writes its range with an en dash (`19–20/x2`).

## Failing notes

![[rangoric-srd/equipment/Equipment Index.base#Failing weapons]]
