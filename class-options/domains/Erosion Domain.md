---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: erosion-domain
    name: "Erosion Domain"
    tags: [option-type/domain, druid-domain, domain/erosion, unique]
    decks:
      - id: erosion-domain-powers
        name: "Granted Powers"
        cards: [erosion-domain-rusting-touch]
      - id: erosion-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/erosion-aura
            value: query-domain-power-8
  - id: erosion-domain-rusting-touch
    name: "Rusting Touch"
    tags: [domain-power]
  - id: erosion-domain-erosion-aura
    name: "Erosion Aura"
    tags: [domain-power, domain-power/erosion-aura]
---

# Erosion Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You command the crumbling of stone and revel in rust; the decay and destruction of metal and stone over time appeals to and delights you.

**Rusting Touch (Su)**: You can cause an opponent’s metal armor or weapon to become dry and brittle as it magically corrodes and rusts. You make a melee touch attack against a creature wearing metal armor or wielding a metal weapon. If you hit, choose a metal weapon, suit of metal armor, or metal shield carried or worn by that creature. The object takes an amount of hit point damage equal to 1d6 + half your druid level. If the item is not magical, or if your caster level is greater than the item’s caster level, this damage bypasses the item’s hardness. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Erosion Aura (Su)**: At 8th level, you can project an aura of magically enhanced erosion as a standard action. Objects made primarily of metal or stone within this aura lose 10 points of hardness. Magic items retain a minimum hardness equal to twice their enhancement bonus and the effect attacks their Fortitude at half your druid level + your Wisdom modifier, a miss negating it. It attacks the Fortitude of a construct made primarily of metal or stone, and on a hit the construct loses all damage reduction and hardness for 1 round. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Domain Spells

| Level | Spell                                                                      | Brief Description                                          |
| ----- | -------------------------------------------------------------------------- | ---------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Expeditious Excavation\|Expeditious Excavation]] (M) | Moves 5-ft. cubes of earth.                                |
| 2nd   | [[rangoric-srd/spells/Soften Earth and Stone\|Soften Earth and Stone]]     | Turns stone to clay or dirt to sand or mud.                |
| 3rd   | [[rangoric-srd/spells/Disable Construct\|Disable Construct]]               | Touch attack makes a construct helpless for 1 round/level. |
| 4th   | [[rangoric-srd/spells/Rusting Grasp\|Rusting Grasp]]                       | Your touch corrodes iron and alloys.                       |
| 5th   | [[rangoric-srd/spells/Transmute Rock to Mud\|Transmute Rock to Mud]]       | Transforms two 10-ft. cubes per level.                     |
| 6th   | [[rangoric-srd/spells/Sympathetic Vibration\|Sympathetic Vibration]] (F)   | Deals 2d10 damage/round to freestanding structure.         |
| 7th   | [[rangoric-srd/spells/Disintegrate\|Disintegrate]]                         | Makes one creature or object vanish.                       |
| 8th   | [[rangoric-srd/spells/Earthquake\|Earthquake]]                             | Intense tremor shakes 5-ft./level radius.                  |
| 9th   | [[rangoric-srd/spells/Implosion\|Implosion]]                               | Deals 10 damage/level to one creature/round.               |
