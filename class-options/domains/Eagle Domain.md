---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: eagle-domain
    name: "Eagle Domain"
    tags: [option-type/domain, druid-domain, domain/eagle, unique]
    decks:
      - id: eagle-domain-powers
        name: "Granted Powers"
        cards: [eagle-domain-hawkeye]
      - id: eagle-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/aerial-evasion
            value: query-domain-power-6
  - id: eagle-domain-hawkeye
    name: "Hawkeye"
    tags: [domain-power]
  - id: eagle-domain-aerial-evasion
    name: "Aerial Evasion"
    tags: [domain-power, domain-power/aerial-evasion]
---

# Eagle Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

Your spirit soars with the mightiest and noblest of all winged creatures.

**Hawkeye (Su)**: As a swift action, you may add a bonus equal to half your druid level (minimum +1) on one ranged attack or on one Perception check. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Aerial evasion (Ex)**: At 6th level, you gain the evasion ability (as a rogue) when you are flying. At 12th level, you gain improved evasion while flying.

## Domain Spells

| Level | Spell                                                              | Brief Description                                                              |
| ----- | ------------------------------------------------------------------ | ------------------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Aspect of the Falcon\|Aspect of the Falcon]] | Gives bonuses on Perception and ranged attacks.                                |
| 2nd   | [[rangoric-srd/spells/Eagle’s Splendor\|Eagle’s Splendor]]         | Subject gains +4 to Cha for 1 min./level.                                      |
| 3rd   | [[rangoric-srd/spells/Fly\|Fly]]                                   | Subject flies at speed of 60 ft.                                               |
| 4th   | [[rangoric-srd/spells/River of Wind\|River of Wind]]               | A stream of wind causes nonlethal damage and can knock down or push creatures. |
| 5th   | [[rangoric-srd/spells/Overland Flight\|Overland Flight]]           | You fly at a speed of 40 ft. and can hustle over long distances.               |
| 6th   | [[rangoric-srd/spells/Eagle Aerie\|Eagle Aerie]]                   | Summon 1 giant eagle/3 levels.                                                 |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (birds only)  | One ally/level polymorphs into chosen animal.                                  |
| 8th   | [[rangoric-srd/spells/Sunburst\|Sunburst]]                         | Blinds all within 10 ft., deals 6d6 damage.                                    |
| 9th   | [[rangoric-srd/spells/Winds of Vengeance\|Winds of Vengeance]]     | Gives you the ability to fly and attack with wind.                             |
