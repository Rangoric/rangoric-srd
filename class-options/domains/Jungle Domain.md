---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: jungle-domain
    name: "Jungle Domain"
    tags: [option-type/domain, druid-domain, domain/jungle, unique]
    decks:
      - id: jungle-domain-powers
        name: "Granted Powers"
        cards: [jungle-domain-brachiation]
      - id: jungle-domain-power-3
        name: "Granted Power"
        capacity:
          - tag: domain-power/trap-sense
            value: query-domain-power-3
  - id: jungle-domain-brachiation
    name: "Brachiation"
    tags: [domain-power]
  - id: jungle-domain-trap-sense
    name: "Trap Sense"
    tags: [domain-power, domain-power/trap-sense]
---

# Jungle Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The spirits of the jungle, both of natural guardians and lost civilizations, whisper in your heart.

**Brachiation (Ex)**: As a free action for a number of rounds per day equal to your druid level, you may climb with a climb speed equal to your land speed, and gain a bonus on Acrobatics checks equal to your druid level. These rounds do not have to be consecutive.

**Trap Sense (Ex)**: At 3rd level, you gain the trap sense ability. This is identical to the rogue class ability. Your effective rogue level is equal to your druid level for the purpose of determining your trap sense bonus. Trap sense bonuses gained from multiple classes stack.

## Domain Spells

| Level | Spell                                                                          | Brief Description                                                                  |
| ----- | ------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Glide\|Glide]] (M)                                       | You take no falling damage and move 60 ft./round while falling.                    |
| 2nd   | [[rangoric-srd/spells/Tar Ball\|Tar Ball]] (M)                                 | Burning tar harms target and penalizes its Dex.                                    |
| 3rd   | [[rangoric-srd/spells/Venomous Bolt\|Venomous Bolt]]                           | Arrow or bolt poisons target.                                                      |
| 4th   | [[rangoric-srd/spells/Arboreal Hammer\|Arboreal Hammer]]                       | Tree branches attack opponents.                                                    |
| 5th   | [[rangoric-srd/spells/Blessing of the Salamander\|Blessing of the Salamander]] | Subject gets fast healing 5, fire resistance 20, +2 CMD.                           |
| 6th   | [[rangoric-srd/spells/Swarm Skin\|Swarm Skin]] (M)                             | Turns your body into a swarm of vermin.                                            |
| 7th   | [[rangoric-srd/spells/Creeping Doom\|Creeping Doom]]                           | Four insect swarms attack at your command.                                         |
| 8th   | [[rangoric-srd/spells/Wall of Lava\|Wall of Lava]] (M)                         | Wall damages foes that try to enter, periodically launches lava at nearby targets. |
| 9th   | [[rangoric-srd/spells/Shambler\|Shambler]]                                     | Summons 1d4+2 shambling mounds to fight for you.                                   |
