---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Weapon Finesse, Weapon Focus (rapier)."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When wielding a rapier one-handed, you can add your Dexterity modifier instead of your Strength modifier to that weapon’s damage. The weapon must be one made for your size."
cssclasses: [srd-card, srd-feat]
cards:
  - id: fencing-grace
    name: "Fencing Grace"
    tags: [feat, fighter-bonus, magus-bonus, unique]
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
        about: rapier
        minimum: 1
        as-of: levels
    override: query-weapon-dexterity-damage-hand-free
    for: rapier
---

# Fencing Grace

_Fighter bonus feat_

- **Prerequisites** Dex 13, [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] (rapier)

Your dashing style and fluid rapier forms allow you to use agility rather than brute force to fell your foes.

**Benefit**: When wielding a rapier one-handed, you can add your Dexterity modifier instead of your Strength modifier to that weapon’s damage. The weapon must be one made for your size. You don’t gain this benefit while fighting with two weapons or using flurry of blows, or any time your other hand is otherwise occupied.

In addition, if you have the [[rangoric-srd/classes/Swashbuckler#^swashbuckler-panache|panache]] class feature, you gain a +2 bonus to your CMD against attempts to [[rangoric-srd/combat/Combat Maneuvers|disarm]] you of your rapier while you have at least 1 panache point.
