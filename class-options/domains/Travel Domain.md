---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: travel-domain
    name: "Travel Domain"
    tags: [option-type/domain, cleric-domain, domain/travel, unique]
    decks:
      - id: travel-domain-powers
        name: "Granted Powers"
        cards: [travel-domain-agile-feet]
      - id: travel-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dimensional-hop
            value: query-domain-power-8
  - id: travel-domain-granted-power
    name: "Travel Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/travel, unique]
  - id: travel-domain-agile-feet
    name: "Agile Feet"
    tags: [domain-power]
  - id: travel-domain-dimensional-hop
    name: "Dimensional Hop"
    tags: [domain-power, domain-power/dimensional-hop]
---

# Travel Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Exploration Subdomain|Exploration]], [[rangoric-srd/class-options/domains/Trade Subdomain|Trade]].

## Granted Powers

You are an explorer and find enlightenment in the simple joy of travel, be it by foot or conveyance or magic. Increase your base speed by 10 feet.

**Agile Feet (Su)**: As a free action, you can gain increased mobility for 1 round. For the next round, you ignore all difficult terrain and do not take any penalties for moving through it. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Dimensional Hop (Sp)**: At 8th level, you can teleport up to 10 feet per cleric level per day as a move action. This teleportation must be used in 5-foot increments and such movement does not provoke attacks of opportunity. You must have line of sight to your destination to use this ability. You can bring other willing creatures with you, but you must expend an equal amount of distance for each creature brought.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: For a total time per day of 1 round per cleric level you possess, you can act normally regardless of magical effects that impede movement as if you were affected by the spell freedom of movement. This effect occurs automatically as soon as it applies, lasts until it runs out or is no longer needed, and can operate multiple times per day (up to the total daily limit of rounds).

This granted power is a supernatural ability.

Add [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to your list of cleric class skills.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                            | Brief Description                                          |
| ----- | ---------------------------------------------------------------- | ---------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Longstrider\|Longstrider]]                 | Increases your speed.                                      |
| 2nd   | [[rangoric-srd/spells/Locate Object\|Locate Object]]             | Senses direction toward object (specific or type).         |
| 3rd   | [[rangoric-srd/spells/Fly\|Fly]]                                 | Subject flies at speed of 60 ft.                           |
| 4th   | [[rangoric-srd/spells/Dimension Door\|Dimension Door]]           | Teleports you short distance.                              |
| 4th   | [[rangoric-srd/spells/Swift Journey\|Swift Journey]]             | Subjects travel overland at twice their speed.             |
| 5th   | [[rangoric-srd/spells/Teleport\|Teleport]]                       | Instantly transports you as far as 100 miles/level.        |
| 6th   | [[rangoric-srd/spells/Find the Path\|Find the Path]]             | Shows most direct way to a location.                       |
| 7th   | [[rangoric-srd/spells/Teleport, Greater\|Teleport, Greater]]     | As teleport, but no range limit and no off-target arrival. |
| 8th   | [[rangoric-srd/spells/Phase Door\|Phase Door]]                   | Creates an invisible passage through wood or stone.        |
| 9th   | [[rangoric-srd/spells/Astral Projection\|Astral Projection]] (M) | Projects you and companions onto Astral Plane.             |
