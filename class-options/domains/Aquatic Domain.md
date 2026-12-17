---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: aquatic-domain
    name: "Aquatic Domain"
    tags: [option-type/domain, druid-domain, domain/aquatic, unique]
    decks:
      - id: aquatic-domain-powers
        name: "Granted Powers"
        cards: [aquatic-domain-sealord]
      - id: aquatic-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/seastrike
            value: query-domain-power-6
  - id: aquatic-domain-sealord
    name: "Sealord"
    tags: [domain-power]
  - id: aquatic-domain-seastrike
    name: "Seastrike"
    tags: [domain-power, domain-power/seastrike]
---

# Aquatic Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You master the deeps of the sea, raging rivers, flowing falls, and relentless tides.

**Sealord (Su)**: You can channel energy (as a cleric of your druid level) a number of times per day equal to 3 + your Charisma modifier, but only to heal creatures with the aquatic or water subtype or to command them (as the [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feat commands undead). You can take other feats to add to this ability, such as Extra Channel and Improved Channel, but not feats that alter this ability, such as Elemental Channel and Alignment Channel. The attack bonus of this ability is equal to 1/2 your druid level + your Charisma modifier.

**Seastrike (Su)**: At 6th level, as a free action, you may use natural and manufactured weapons in water as if you had continuous freedom of movement. As a standard action, you can throw a weapon underwater without the normal penalties for throwing weapons; if your target is in or under the water, the weapon also acts as a returning weapon for that attack.

## Domain Spells

| Level | Spell                                                                         | Brief Description                                       |
| ----- | ----------------------------------------------------------------------------- | ------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Hydraulic Push\|Hydraulic Push]]                        | Wave of water bull rushes an enemy.                     |
| 2nd   | [[rangoric-srd/spells/Slipstream\|Slipstream]] (M)                            | Wave boosts creature's speed.                           |
| 3rd   | [[rangoric-srd/spells/Water Breathing\|Water Breathing]]                      | Subjects can breathe underwater.                        |
| 4th   | [[rangoric-srd/spells/Freedom of Movement\|Freedom of Movement]] (M)          | Subject moves normally despite impediments.             |
| 5th   | [[rangoric-srd/spells/Black Tentacles\|Black Tentacles]] (M)                  | Tentacles grapple all creatures within a 20-ft. spread. |
| 6th   | [[rangoric-srd/spells/Freezing Sphere\|Freezing Sphere]] (F)                  | Freezes water or deals cold damage.                     |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (aquatic creatures only) | One ally/level polymorphs into chosen animal.           |
| 8th   | [[rangoric-srd/spells/Seamantle\|Seamantle]] (M)                              | Sheathes you in protective water.                       |
| 9th   | [[rangoric-srd/spells/Tsunami\|Tsunami]]                                      | Huge wave damages and sweeps up all in its path.        |
