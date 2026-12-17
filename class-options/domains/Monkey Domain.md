---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: monkey-domain
    name: "Monkey Domain"
    tags: [option-type/domain, druid-domain, domain/monkey, unique]
    decks:
      - id: monkey-domain-powers
        name: "Granted Powers"
        cards: [monkey-domain-monkey-athletics]
      - id: monkey-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/ranged-legerdemain
            value: query-domain-power-6
  - id: monkey-domain-monkey-athletics
    name: "Monkey Athletics"
    tags: [domain-power]
  - id: monkey-domain-ranged-legerdemain
    name: "Ranged Legerdemain"
    tags: [domain-power, domain-power/ranged-legerdemain]
---

# Monkey Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

The balanced wisdom, skill, agility, and playfulness of the monkey are the model for your spiritual discipline.

**Monkey Athletics (Su)**: As a free action, you may add a competence bonus equal to half your druid level (minimum of +1) on one Acrobatics, Athletics, Engineering, or Sleight of Hand check. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Ranged Legerdemain (Su)**: At 6th level, you can use the Engineering and Sleight of Hand skills at a range of 30 feet. Working at a distance increases the normal skill check DC by 5, and you cannot take 10 on this check. Any object to be manipulated must weigh 5 pounds or less. You can only use this ability if you have at least 1 rank in the skill being used.

## Domain Spells

| Level | Spell                                                                                              | Brief Description                                        |
| ----- | -------------------------------------------------------------------------------------------------- | -------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Beguiling Gift\|Beguiling Gift]] (F)                                         | Subject immediately accepts an offered item and uses it. |
| 2nd   | [[rangoric-srd/spells/Spider Climb\|Spider Climb]] (M)                                             | Grants ability to walk on walls and ceilings.            |
| 3rd   | [[rangoric-srd/spells/Cacophonous Call\|Cacophonous Call]] (M)                                     | Nauseates target.                                        |
| 4th   | [[rangoric-srd/spells/Freedom of Movement\|Freedom of Movement]] (M)                               | Subject moves normally despite impediments.              |
| 5th   | [[rangoric-srd/spells/Summon Nature’s Ally V\|Summon Nature’s Ally V]] (dire ape or girallon only) | Calls creature to fight.                                 |
| 6th   | [[rangoric-srd/spells/Confusion\|Confusion]]                                                       | Subjects behave oddly for 1 round/level.                 |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (apes and monkeys only)                       | One ally/level polymorphs into chosen animal.            |
| 8th   | [[rangoric-srd/spells/Clenched Fist\|Clenched Fist]]                                               | Large hand provides cover, pushes, or attacks your foes. |
| 9th   | [[rangoric-srd/spells/Foresight\|Foresight]]                                                       | “Sixth sense” warns of impending danger.                 |
