---
srd-type: "shield"
section: "Equipment"
table-name: "Buckler"
category: "shield"
cost-gp: 5
armor-bonus: 1
check-penalty: -1
spell-failure: 5
weight-lb: 5
status: draft
pi-review: scanned 2026-10-15
tags: [item]
cards:
  - id: buckler
    tags: [item, shield, arms, buckler]
    weight: 50
    cost: 500
    effects:
      - on: Shield
        type: base
        magnitude: 1
      - on: Armor Check Penalty
        type: shield
        magnitude: -1
  - id: shield-proficiency-buckler
    name: "Shield Proficiency (Buckler)"
    tags: [proficiency]
    on: Shield Proficiency
    type: base
    magnitude: 1
    conditional-when-tags: buckler
---

# Buckler

_Shield._ Cost 5 gp; Shield Bonus +1; Armor Check Penalty –1; Arcane Spell Failure 5%; Weight 5 lb. ^stats

This small metal shield is worn strapped to your forearm. You can use a bow or crossbow without penalty while carrying it. You can also use your shield arm to wield a weapon (whether you are using an off-hand weapon or using your off hand to help wield a two-handed weapon), but you take a –1 penalty on attack rolls while doing so. This penalty stacks with those that may apply for fighting with your off hand and for fighting with two weapons. In any case, if you use a weapon in your off hand, you don’t get the buckler’s AC bonus for the rest of the round.

You can’t bash someone with a buckler.
