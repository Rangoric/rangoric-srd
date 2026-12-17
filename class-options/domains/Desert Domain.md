---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: desert-domain
    name: "Desert Domain"
    tags: [option-type/domain, druid-domain, domain/desert, unique]
    decks:
      - id: desert-domain-powers
        name: "Granted Powers"
        cards: [desert-domain-heat-shimmer]
      - id: desert-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/servant-of-the-sands
            value: query-domain-power-8
  - id: desert-domain-heat-shimmer
    name: "Heat Shimmer"
    tags: [domain-power]
  - id: desert-domain-servant-of-the-sands
    name: "Servant of the Sands"
    tags: [domain-power, domain-power/servant-of-the-sands]
---

# Desert Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The spirits and secrets of the endless wastes are yours to command.

**Heat Shimmer (Su)**: As a free action, you can surround yourself with heat distortion that acts as the blur spell. Creatures that strike you in melee while you're using this ability are dazzled for 1 round (vs Fortitude). You may use this ability for a number of rounds per day equal to 3 + your Wisdom modifier. These rounds need not be consecutive.

**Servant of the Sands (Sp)**: At 8th level, once per day, you may call upon the aid of a janni as if using lesser planar ally. At 12th level, you may call upon the aid of any type of common (non-noble) genie as if using planar ally. At 16th level, you may call upon the aid of a noble genie as if using greater planar ally. If you use this power while in desert terrain, you need not make an offering to call the creature(s), and the cost of any service is halved.

## Domain Spells

| Level | Spell                                                                                                    | Brief Description                                                                        |
| ----- | -------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Cloak of Shade\|Cloak of Shade]] (M)                                               | Reduces effects of intense sun exposure and environmental heat.                          |
| 2nd   | [[rangoric-srd/spells/Shifting Sand\|Shifting Sand]] (M)                                                 | Creates difficult terrain and erases tracks, can carry along some creatures and objects. |
| 3rd   | [[rangoric-srd/spells/Cup of Dust\|Cup of Dust]] (M)                                                     | Causes a creature to become dehydrated.                                                  |
| 4th   | [[rangoric-srd/spells/Hallucinatory Terrain\|Hallucinatory Terrain]] (M)                                 | Makes one type of terrain appear like another (field into forest, or the like).          |
| 5th   | [[rangoric-srd/spells/Transmute Rock to Mud\|Transmute Rock to Mud]] (creates loose sand instead of mud) | Transforms two 10-ft. cubes per level.                                                   |
| 6th   | [[rangoric-srd/spells/Sirocco\|Sirocco]] (M)                                                             | Hot wind does 4d6 damage, fatigues those damaged, and knocks creatures prone.            |
| 7th   | [[rangoric-srd/spells/Sunbeam\|Sunbeam]]                                                                 | Beam blinds and deals 4d6 damage.                                                        |
| 8th   | [[rangoric-srd/spells/Sunburst\|Sunburst]]                                                               | Blinds all within 10 ft., deals 6d6 damage.                                              |
| 9th   | [[rangoric-srd/spells/Horrid Wilting\|Horrid Wilting]]                                                   | Deals 1d6/level damage within 30 ft.                                                     |
