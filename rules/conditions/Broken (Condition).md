---
srd-type: "condition"
section: "Conditions"
status: draft
pi-review: 2026-11-10
effects: "Weapon attacks and damage: –2 · Armor bonus to AC: halved · Value: 75%"
kind: "Condition"
cssclasses: [srd-card, srd-condition]
cards:
  - id: broken # the broken condition of one item: it sits in that item's own Conditions deck, and a weapon's effects below count for every attack made with it
    name: "Broken"
    tags: [broken]
    effects:
      - on: Attack # a weapon's attacks suffer a -2 penalty on attack rolls
        type: penalty
        magnitude: -2
        for: self
      - on: Damage # and on damage rolls
        type: penalty
        magnitude: -2
        for: self
      - on: Broken # read by query-weapon-broken: a critical only on a natural 20 and x2, and a firearm's higher misfire value
        type: untyped
        magnitude: 1
        for: self
      - on: Item Value # worth 75% of its normal value: read by query-item-sale-price
        type: penalty
        magnitude: -25
        for: self
  - id: query-weapon-broken # 1 for an attack made with a broken weapon, else 0
    name: "Weapon Broken"
    tags: [query]
    steps:
      - add-value: Broken
        sum-of: [untyped]
      - at-most: 1
  - id: query-weapon-not-broken # 1 for an attack made with a weapon that isn't broken, else 0
    name: "Weapon Not Broken"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-broken
decks:
  - id: item-conditions # the conditions one item has: at most one broken condition
    name: "Conditions"
    capacity:
      - tag: broken
        value: 1
---

# Broken

_Condition_

- **Weapon attacks and damage** –2
- **Armor bonus to AC** Halved
- **Value** 75%

An item with the broken condition is less effective at its designated task. An item gains it when it has taken damage equal to or greater than half its total hit points, or when an effect says so, such as a firearm [[rangoric-srd/equipment/Firearms#Misfires|misfire]]. The broken condition has the following effects, depending upon the item.

- If the item is a weapon, any attacks made with the item suffer a –2 penalty on attack and damage rolls. Such weapons only score a critical hit on a natural 20 and only deal ×2 damage on a confirmed critical hit.
- If the item is a suit of armor or a shield, the bonus it grants to AC is halved, rounding down. Broken armor doubles its armor check penalty on skills.
- If the item is a tool needed for a skill, any skill check made with the item takes a –2 penalty.
- If the item is a wand or staff, it uses up twice as many charges when used.
- If the item does not fit into any of these categories, the broken condition has no effect on its use.

Items with the broken condition, regardless of type, are worth 75% of their normal value. If the item is magical, it can only be repaired with a _[[rangoric-srd/spells/Mending|mending]]_ or _[[rangoric-srd/spells/Make Whole|make whole]]_ spell cast by a character with a caster level equal to or higher than the item's. Items lose the broken condition if the spell restores the object to half its original hit points or higher. Non-magical items can be repaired in a similar fashion, or through the craft [[rangoric-srd/skills/Background#Making Things|Background]] used to create it. Generally speaking, this requires a DC 20 Background check to make things and 1 hour of work per point of damage to be repaired. Most craftsmen charge one-tenth the item's total cost to repair such damage (more if the item is badly damaged or ruined).
