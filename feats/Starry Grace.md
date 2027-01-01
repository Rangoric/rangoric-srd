---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13, Weapon Finesse, Weapon Focus (starknife)."
status: draft
pi-review: 2026-11-06
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "When wielding a starknife, you can add your Dexterity modifier instead of your Strength modifier to its damage. The starknife must be one made for your size."
cssclasses: [srd-card, srd-feat]
cards:
  - id: starry-grace
    name: "Starry Grace"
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
        about: starknife
        minimum: 1
        as-of: levels
    override: query-weapon-dexterity-damage-hand-free
    for: starknife
---

# Starry Grace

_Fighter bonus feat_

- **Prerequisites** Dex 13, [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]], [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] (starknife)

Your quick and free starknife motions allow you to make deadly dexterous attacks.

**Benefit**: When wielding a [[rangoric-srd/equipment/weapons/Starknife|starknife]], you can add your Dexterity modifier instead of your Strength modifier to its damage. The starknife must be one made for your size. You don’t gain this benefit while fighting with two weapons or using flurry of blows, or any time your other hand is otherwise occupied.

In addition, if you have the [[rangoric-srd/classes/Swashbuckler#^swashbuckler-panache|panache]] class feature, as long as you have at least 1 panache point, you gain a +5 bonus to your movement speed on your move action after taking an attack action with a starknife or on your [[rangoric-srd/feats/Spring Attack|Spring Attack]] or charge with a starknife.
