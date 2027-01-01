---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You may make a number of additional attacks of opportunity equal to your Dexterity bonus."
cssclasses: [srd-card, srd-feat]
cards:
  - id: combat-reflexes
    name: "Combat Reflexes"
    tags: [bloodrager-bonus/aberrant, bloodrager-bonus/arcane, bloodrager-bonus/fey, bloodrager-bonus/infernal, feat, fighter-bonus, magus-bonus, monk-bonus, sorcerer-bonus/serpentine, unique]
    on: Attacks Of Opportunity While Flat-Footed
    type: base
    magnitude: 1
  - id: query-combat-reflexes-attacks-of-opportunity # the Dexterity bonus, with Combat Reflexes: never below 0
    name: "Combat Reflexes (Attacks of Opportunity)"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - at-least: 0
      - multiply-query: query-card-by-id
        query-params:
          id: combat-reflexes
---

# Combat Reflexes

_Fighter bonus feat_

**Benefit**: You may make a number of additional attacks of opportunity equal to your Dexterity bonus.

With this feat, you may also make attacks of opportunity while flat-footed.

**Normal**: A character without this feat can make only one attack of opportunity per round and can’t make attacks of opportunity while flat-footed.

**Special**: The Combat Reflexes feat does not allow a rogue to use her opportunist ability more than once per round.

A monk may select Combat Reflexes as a bonus feat at 2nd level.
