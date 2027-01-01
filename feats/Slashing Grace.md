---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Weapon Finesse, Weapon Focus with the chosen weapon."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Choose one kind of light or one-handed slashing weapon (such as the longsword)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: slashing-grace
    name: "Slashing Grace"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon]
    prerequisites:
      - query: query-dexterity
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: weapon-finesse
        count: 1
        as-of: levels
      - query: query-weapon-focus
        about: pick
        minimum: 1
        as-of: levels
      - query: query-weapon-slashing-grace-usable
        about: pick
        minimum: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: slashing-grace
        maximum: 0
    effects:
      - override: query-weapon-dexterity-damage-hand-free
        for: pick
      - override: query-weapon-light-or-one-handed-piercing-melee-slashing-grace
        for: pick
  - id: query-weapon-slashing-grace-usable
    name: "Usable with Slashing Grace"
    tags: [query]
    steps:
      - count-subject-tags: [light-weapon, slashing]
      - count-subject-tags: [one-handed, slashing]
      - at-most: 1
  - id: query-weapon-light-or-one-handed-piercing-melee-slashing-grace
    name: "Light or One-Handed Piercing Melee Weapon (Slashing Grace)"
    tags: [query]
    overrides: query-weapon-light-or-one-handed-piercing-melee
    prerequisites:
      - query: query-items-in-hands
        maximum: 1
      - query: query-weapon-two-weapon-round
        maximum: 0
      - query: query-weapon-made-for-wielder
        minimum: 1
    steps:
      - add-query: query-weapon-slashing-grace-usable
---

# Slashing Grace

_Fighter bonus feat_

- **Prerequisites** Dex 13, [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] with the chosen weapon

You can stab your enemies with your sword or another slashing weapon.

**Benefit**: Choose one kind of light or one-handed slashing weapon (such as the longsword). When wielding your chosen weapon one-handed, you can add your Dexterity modifier instead of your Strength modifier to that weapon’s damage, and you can treat it as a one-handed piercing melee weapon for all feats and class abilities that need one (such as a swashbuckler’s [[rangoric-srd/class-options/deeds/Precise Strike (Deed)|precise strike]] or a [[rangoric-srd/prestige-classes/Duelist|duelist]]’s precise strike). The weapon must be one made for your size. You don’t gain this benefit while fighting with two weapons or using flurry of blows, or any time your other hand is otherwise occupied.
