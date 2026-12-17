---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: swamp-domain
    name: "Swamp Domain"
    tags: [option-type/domain, druid-domain, domain/swamp, unique]
    decks:
      - id: swamp-domain-powers
        name: "Granted Powers"
        cards: [swamp-domain-natural-healing]
      - id: swamp-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/reed-hunter
            value: query-domain-power-6
  - id: swamp-domain-natural-healing
    name: "Natural Healing"
    tags: [domain-power]
  - id: swamp-domain-reed-hunter
    name: "Reed Hunter"
    tags: [domain-power, domain-power/reed-hunter]
---

# Swamp Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The sour-sweet depths of bogs, marshes, and swamps are your places of power.

**Natural Healing (Su)**: You can channel energy (as a cleric of your druid level) a number of times per day equal to 3 + your Charisma modifier, but only to heal animals, plants, and vermin. You may reduce the number of dice healed to cure ability damage (your choice) to all affected creatures, curing 1 point of ability damage for each d6 that the channel energy is reduced. You can take other feats to add to this ability, such as Extra Channel, but not feats that alter this ability, such as Elemental Channel and Alignment Channel.

**Reed Hunter (Ex)**: At 6th level, you gain blindsense 30 feet with respect to concealment and cover from fog, vegetation, or water. At 12th level, this improves to blindsight 30 feet with respect to these conditions.

## Domain Spells

| Level | Spell                                                        | Brief Description                                |
| ----- | ------------------------------------------------------------ | ------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Hydraulic Push\|Hydraulic Push]]       | Wave of water bull rushes an enemy.              |
| 2nd   | [[rangoric-srd/spells/Burst of Nettles\|Burst of Nettles]]   | Burst deals 3d6 damage and 1d6 acid.             |
| 3rd   | [[rangoric-srd/spells/Lily Pad Stride\|Lily Pad Stride]] (M) | Walk across water on moving lily pads.           |
| 4th   | [[rangoric-srd/spells/Cape of Wasps\|Cape of Wasps]]         | Wasp swarm defends or carries you.               |
| 5th   | [[rangoric-srd/spells/Insect Plague\|Insect Plague]]         | Locust swarms attack creatures.                  |
| 6th   | [[rangoric-srd/spells/Fester, Mass\|Mass Fester]] (M)        | As fester, but affecting multiple targets.       |
| 7th   | [[rangoric-srd/spells/Animate Plants\|Animate Plants]]       | One or more plants animate and fight for you.    |
| 8th   | [[rangoric-srd/spells/Blood Mist\|Blood Mist]] (M)           | Mist causes Wisdom damage and rage.              |
| 9th   | [[rangoric-srd/spells/Shambler\|Shambler]]                   | Summons 1d4+2 shambling mounds to fight for you. |
