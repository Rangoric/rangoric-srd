---
srd-type: "feat"
section: "Feats"
prerequisites: "Cha 13, bardic performance class feature, able to cast 1st-level spells."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "You can combine your bardic performance and your spellcasting in two ways."
cssclasses: [srd-card, srd-feat]
cards:
  - id: spellsong
    name: "Spellsong"
    tags: [feat, sorcerer-bonus/maestro, unique]
    prerequisites:
      - query: query-charisma
        minimum: 13
        as-of: levels
      - query: query-bardic-performance
        minimum: 1
        as-of: levels
      - query: query-casts-spell-level
        query-params:
          casting: spellcasting
          spell-level: 1
        minimum: 1
        as-of: levels
---

# Spellsong

_Feat_

- **Prerequisites** Cha 13, [[rangoric-srd/classes/Bard#^bardic-music|bardic performance]] class feature, able to cast 1st-level spells

You can blend the power of your performance and spellcasting.

**Benefit**: You can combine your bardic performance and your spellcasting in two ways.

First, you can conceal the activity of casting a bard spell by masking it in a performance. As a swift action, you may combine your casting time of a spell with a [[rangoric-srd/skills/Performance|Performance]] check. Observers must make a [[rangoric-srd/skills/Perception|Perception]] or [[rangoric-srd/skills/Sense Motive|Sense Motive]] check opposed by your Performance check to realize you are also casting a spell. This uses 1 round of your bardic performance ability, regardless of the spell’s casting time.

Second, as a move action, you can use 1 round of bardic performance to maintain a bard spell with a duration of concentration. You can cast another spell in the same round you are using bardic performance to maintain concentration; if you do this, your concentration on the maintained spell ends when you end the bardic performance the spell is part of.
