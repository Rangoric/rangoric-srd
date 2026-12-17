---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: mountain-domain
    name: "Mountain Domain"
    tags: [option-type/domain, druid-domain, domain/mountain, unique]
    decks:
      - id: mountain-domain-powers
        name: "Granted Powers"
        cards: [mountain-domain-foothold]
      - id: mountain-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/thin-air
            value: query-domain-power-8
  - id: mountain-domain-foothold
    name: "Foothold"
    tags: [domain-power]
  - id: mountain-domain-thin-air
    name: "Thin Air"
    tags: [domain-power, domain-power/thin-air]
---

# Mountain Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You have mastered the mighty powers of the great mountains that pierce the sky and stand aloof above the lowlands.

**Foothold (Su)**: As a standard action, you can cause an adjacent stone surface up to 10 feet square to mold itself into ridges and creases. A foothold that is created on a horizontal surface is treated as difficult terrain, and a Medium or smaller creature standing in the area or moving through it takes a –2 penalty on Acrobatics checks and to CMD due to poor footing. A foothold that is created on a vertical surface grants a +10 bonus on Athletics checks to climb it. The stone remains altered for 1 hour. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Thin Air (Su)**: At 8th level, as a free action, you can surround yourself with a 5-foot aura of supernaturally thin air that draws the breath from creatures adjacent to you. Creatures beginning their turn in the aura are fatigued (vs Fortitude). The aura attacks again a fatigued creature that begins its turn in it, and on a hit the creature suffers from altitude sickness, taking 1 point of ability damage to all ability scores. At 16th level, the aura increases to 10 feet. Creatures that do not breathe are immune to this aura. You can use this ability for a number of rounds per day equal to your druid level; the rounds need not be consecutive.

## Domain Spells

| Level | Spell                                                      | Brief Description                      |
| ----- | ---------------------------------------------------------- | -------------------------------------- |
| 1st   | [[rangoric-srd/spells/Stone Fist\|Stone Fist]] (M)         | Your unarmed strikes are lethal.       |
| 2nd   | [[rangoric-srd/spells/Stone Call\|Stone Call]]             | 2d6 damage to all creatures in area.   |
| 3rd   | [[rangoric-srd/spells/Cloak of Winds\|Cloak of Winds]]     | Creates a screen of wind around you.   |
| 4th   | [[rangoric-srd/spells/Stoneskin\|Stoneskin]] (M)           | Ignore 10 points of damage per attack. |
| 5th   | [[rangoric-srd/spells/Geyser\|Geyser]] (M)                 | Creates a geyser of boiling water.     |
| 6th   | [[rangoric-srd/spells/Suffocation\|Suffocation]] (M)       | Target quickly suffocates to death.    |
| 7th   | [[rangoric-srd/spells/Flesh to Stone\|Flesh to Stone]] (M) | Turns subject creature into statue.    |
| 8th   | [[rangoric-srd/spells/Reverse Gravity\|Reverse Gravity]]   | Objects and creatures fall upward.     |
| 9th   | [[rangoric-srd/spells/Clashing Rocks\|Clashing Rocks]]     | 20d6 damage to target creature.        |
