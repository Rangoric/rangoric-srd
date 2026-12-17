---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: plant-domain
    name: "Plant Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/plant, unique]
    decks:
      - id: plant-domain-powers
        name: "Granted Powers"
        cards: [plant-domain-wooden-fist]
      - id: plant-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/bramble-armor
            value: query-domain-power-6
  - id: plant-domain-granted-power
    name: "Plant Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/plant, unique]
  - id: plant-domain-wooden-fist
    name: "Wooden Fist"
    tags: [domain-power]
  - id: plant-domain-bramble-armor
    name: "Bramble Armor"
    tags: [domain-power, domain-power/bramble-armor]
---

# Plant Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Decay Subdomain|Decay]], [[rangoric-srd/class-options/domains/Growth Subdomain|Growth]].

## Granted Powers

You find solace in the green, can grow defensive thorns, and can communicate with plants.

**Wooden Fist (Su)**: As a free action, your hands can become as hard as wood, covered in tiny thorns. While you have wooden fists, your unarmed strikes do not provoke attacks of opportunity, deal lethal damage, and gain a bonus on damage rolls equal to 1/2 your cleric level (minimum +1). You can use this ability for a number of rounds per day equal to 3 + your Wisdom modifier. These rounds do not need to be consecutive.

**Bramble Armor (Su)**: At 6th level, you can cause a host of wooden thorns to burst from your skin as a free action. While bramble armor is in effect, any foe striking you with an unarmed strike or a melee weapon without reach takes 1d6 points of piercing damage + 1 point per two cleric levels you possess. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Command plant creatures as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead. Use this ability a total number of times per day equal to 3 + your Charisma modifier. This granted power is a supernatural ability.

Add [[rangoric-srd/skills/Nature|Nature]] to your list of cleric class skills.

## Domain Spells

| Level | Spell                                                  | Brief Description                                   |
| ----- | ------------------------------------------------------ | --------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Entangle\|Entangle]]             | Plants entangle everyone in 40-ft.-radius.          |
| 2nd   | [[rangoric-srd/spells/Barkskin\|Barkskin]]             | Grants +2 (or higher) enhancement to natural armor. |
| 3rd   | [[rangoric-srd/spells/Plant Growth\|Plant Growth]]     | Grows vegetation, improves crops.                   |
| 4th   | [[rangoric-srd/spells/Command Plants\|Command Plants]] | Sway the actions of one or more plant creatures.    |
| 5th   | [[rangoric-srd/spells/Wall of Thorns\|Wall of Thorns]] | Thorns damage anyone who tries to pass.             |
| 6th   | [[rangoric-srd/spells/Repel Wood\|Repel Wood]]         | Pushes away wooden objects.                         |
| 7th   | [[rangoric-srd/spells/Animate Plants\|Animate Plants]] | One or more trees animate and fight for you.        |
| 8th   | [[rangoric-srd/spells/Control Plants\|Control Plants]] | Control actions of one or more plant creatures.     |
| 9th   | [[rangoric-srd/spells/Shambler\|Shambler]]             | Summons 1d4+2 shambling mounds to fight for you.    |
