---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric", "Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: animal-domain
    name: "Animal Domain"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/animal, unique]
    decks:
      - id: animal-domain-powers
        name: "Granted Powers"
        cards: [animal-domain-speak-with-animals]
      - id: animal-domain-power-4
        name: "Granted Power"
        capacity:
          - tag: domain-power/animal-companion
            value: query-domain-power-4
  - id: animal-domain-granted-power
    name: "Animal Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, druid-domain, domain/animal, unique]
  - id: animal-domain-speak-with-animals
    name: "Speak with Animals"
    tags: [domain-power]
  - id: animal-domain-animal-companion
    name: "Animal Companion"
    tags: [domain-power, domain-power/animal-companion]
    effects:
      - on: Animal Companion Link
        type: base
        magnitude: 1
---

# Animal Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]], which a druid can also take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Feather Subdomain|Feather]], [[rangoric-srd/class-options/domains/Fur Subdomain|Fur]].

## Granted Powers

You can speak with and befriend animals with ease. In addition, you treat Nature as a class skill.

**Speak with Animals (Sp)**: You can _[[rangoric-srd/spells/Speak with Animals|speak with animals]]_, as per the spell, for a number of rounds per day equal to 3 + your cleric level.

**Animal Companion (Ex)**: At 4th level, you gain the service of an animal companion. Your effective druid level for this animal companion is equal to your cleric level – 3. (Druids who take this ability through their nature bond class feature use their druid level – 3 to determine the abilities of their animal companions).

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You can use speak with animals once per day as a spell-like ability.

Add [[rangoric-srd/skills/Nature|Nature]] to your list of cleric class skills.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                                  | Brief Description                                                                   |
| ----- | ------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Calm Animals\|Calm Animals]]                                                     | Calms (2d4 + level) HD of animals.                                                  |
| 2nd   | [[rangoric-srd/spells/Hold Animal\|Hold Animal]]                                                       | Paralyzes one animal for 1 round/level.                                             |
| 3rd   | [[rangoric-srd/spells/Dominate Animal\|Dominate Animal]]                                               | Subject animal obeys silent mental commands.                                        |
| 4th   | [[rangoric-srd/spells/Summon Nature’s Ally IV\|Summon Nature’s Ally IV]] (can only summon animals)     | Calls creature to fight.                                                            |
| 4th   | [[rangoric-srd/spells/Antilife Filter\|Antilife Filter]]                                               | Mobile shell hedges out one creature type.                                          |
| 5th   | [[rangoric-srd/spells/Commune with Nature\|Commune with Nature]]                                       | Learn about terrain for 1 mile/level.                                               |
| 5th   | [[rangoric-srd/spells/Beast Shape III\|Beast Shape III]] (M) (animals only)                            | You take the form of a Diminutive or Huge animal, or Small or Medium magical beast. |
| 6th   | [[rangoric-srd/spells/Antilife Shell\|Antilife Shell]]                                                 | 10-ft. field hedges out living creatures.                                           |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]]                                                   | One ally/level polymorphs into chosen animal.                                       |
| 8th   | [[rangoric-srd/spells/Summon Nature’s Ally VIII\|Summon Nature’s Ally VIII]] (can only summon animals) | Calls creature to fight.                                                            |
| 9th   | [[rangoric-srd/spells/Shapechange\|Shapechange]] (F)                                                   | Transforms you into certain creatures, and lets you change forms once per round.    |
