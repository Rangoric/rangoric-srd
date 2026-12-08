---
tags: [index]
---

# Rangoric SRD

My combined rules: one version of each rule, drawn from Open Game Content. The processed notes stay untouched as reference; everything here is mine.

## Goals

End goals to keep in sight over the long term. There's no way to measure them yet, so they guide the work rather than set tasks for now.

- Have many meaningful choices, though some may matter more to different types of players.
  - Balance will likely never be very good, and certainly not perfect, but everything should at least be worthwhile and not obviously out of whack.
- Feats are not a cost. They are for customizing a character or a monster, so each step of a feat chain should do something worthwhile. Later feats can be better, and the weaker early ones are the price of reaching them, but every step should still be worth having.

## How it gets built

- **Adjust piecemeal.** Pull in improvements from other open sources one area at a time, starting with what the shared core of the rogue-like and auto-battler needs.
- **Sources are kept outside the SRD.** The workshop keeps which notes each entry came from.

## Folders

The folders:

| Folder                        | What's in it                                                                                                                                                                                                                                                                                                                     |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `legal`                       | The OGL with every Section 15 notice and Rangoric's own Product Identity declaration                                                                                                                                                                                                                                             |
| `rules`                       | Basics, ability scores, alignment, races, carrying and movement, environment, traps, treasure, planes, conditions; gems; a folder for each magic subsystem (alchemy and herbalism, blood, dragon, mirror, rune, star and totem magic, spellsinging, the paths of jewels and shades), for occult rituals and for the spellblights |
| `combat`                      | Actions, initiative, attacks of opportunity, movement, special attacks, injury and death                                                                                                                                                                                                                                         |
| `classes`, `prestige-classes` | Base, NPC and prestige classes                                                                                                                                                                                                                                                                                                   |
| `skills`, `feats`             | One note per skill and feat                                                                                                                                                                                                                                                                                                      |
| `class-options`               | One note per class option (bloodlines, and later rage powers, talents, hexes…), in a folder per kind (added 2026-11-02)                                                                                                                                                                                                          |
| `spells`, `powers`            | One note per spell and psionic power, plus the class lists                                                                                                                                                                                                                                                                       |
| `spells-psrd`                 | For now: each spell whose other published version reads differently from ours, cut to where they differ, until each is settled                                                                                                                                                                                                   |
| `equipment`, `magic-items`    | Weapons and armor (one note each), gear, materials, herbs (`equipment/herbs`) alchemical and herbal items (`equipment/alchemical-items`), and siege engines and their ammunition (`equipment/siege-engines`, rules in `rules/Siege Engines`); one note per magic item in type folders                                            |
| `monsters`                    | One note per creature, with group folders (angel, demon, dragon, ghoul…)                                                                                                                                                                                                                                                         |
| `psionics`, `epic`, `divine`  | The psionic, epic and divine rules, classes and items                                                                                                                                                                                                                                                                            |
| `unearthed-arcana`            | Optional and variant rules                                                                                                                                                                                                                                                                                                       |
| `design-notes`                | Designer's references: advice on building new content, such as [[rangoric-srd/design-notes/Designing Spells\|Designing Spells]] (added 2026-11-23)                                                                                                                                                                               |
| `images`                      | Diagrams used by the facing and hex grid rules                                                                                                                                                                                                                                                                                   |
| `actions`                     | One note per action anyone can take, with its action type or how long it takes (added 2026-10-31)                                                                                                                                                                                                                                |
| `fluff`                       | Setting and flavor text from the open content sources, a folder per setting, places one note each ([[rangoric-srd/fluff/Fluff Overview\|Fluff Overview]]; added 2026-11-11)                                                                                                                                                      |
| `languages`                   | One note per language, with its card (added 2026-11-30)                                                                                                                                                                                                                                                                          |
| `tags`                        | One note per tag name: what it means wherever it is used ([[Tag Register]]; added 2026-12-04)                                                                                                                                                                                                                                    |

Each folder has an Index base.

## Properties

Every copied note keeps the SRD's own properties (`srd-type`, `school`, `level`, `hit-dice`…) and adds:

```yaml
status: base               # base (unchanged copy), draft, playtest, settled, replaced (with replaced-by)
pi-review: scanned 2026-10-15   # scanned (scanner clean, not read), flagged (see pi-flags), or a date (reviewed in full)
```

Notes can add `games: [rogue-like, auto-battler]`.

Notes that define game cards carry a `cards` list. What goes in it is in [[Card Frontmatter]].

Tags go in a `tags` list (`srd-type` says what kind of note it is, not a tag), lowercase and with no prefix, such as `core`, `flavor`, `knowledge` and `magic` on skills. Rule text capitalizes them ("Knowledge skills", "a Core skill"). Every tag has a note in `tags/` saying what it is for; the [[Tag Register]] lists them and how names are chosen.

## Decisions to make

- [x] Changed content: edit the copied note in place; the commit history records the change
- [ ] Resolve the 11 notes with `pi-review: flagged` (their `pi-flags` property says why)
- [ ] Do feats, class features, talents and theme features become one `talents` pool?
- [ ] Do spells, psionic powers and monster special attacks become one `abilities` format?
- [x] Races and creature types: one `ancestries` folder, or separate? Separate: races in `races`, creature types in `monsters` (2026-11-09)

## Related

- [[rangoric-srd/legal/Legal|Legal]]: the OGL with every source's Section 15 notice; include it with anything published
