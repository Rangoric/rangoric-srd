---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: artifice-domain
    name: "Artifice Domain"
    tags: [option-type/domain, cleric-domain, domain/artifice, unique]
    decks:
      - id: artifice-domain-powers
        name: "Granted Powers"
        cards: [artifice-domain-artificers-touch]
      - id: artifice-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/dancing-weapons
            value: query-domain-power-8
  - id: artifice-domain-granted-power
    name: "Artifice Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/artifice, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: subschool/creation
  - id: artifice-domain-artificers-touch
    name: "Artificer's Touch"
    tags: [domain-power]
  - id: artifice-domain-dancing-weapons
    name: "Dancing Weapons"
    tags: [domain-power, domain-power/dancing-weapons]
---

# Artifice Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Construct Subdomain|Construct]], [[rangoric-srd/class-options/domains/Toil Subdomain|Toil]].

## Granted Powers

You can repair damage to objects, animate objects with life, and create objects from nothing.

**Artificer's Touch (Sp)**: You can cast _[[rangoric-srd/spells/Mending|mending]]_ at will, using your cleric level as the caster level to repair damaged objects. In addition, you can cause damage to objects and construct creatures by striking them with a melee touch attack. Objects and constructs take 1d6 points of damage +1 for every two cleric levels you possess. This attack bypasses an amount of damage reduction and hardness equal to your cleric level. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Dancing Weapons (Su)**: At 8th level, you can give a weapon touched the _[[rangoric-srd/magic-items/weapon-abilities/Dancing|dancing]]_ special weapon quality for 4 rounds. You can use this ability once per day at 8th level, and an additional time per day for every four levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Gain +4 bonus on Background checks to make things. The character casts conjuration (creation) spells at +1 caster level. (Those with access to both the Artifice and Creation domains cast conjuration \[creation\] spells at +3 caster level.)

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                        | Brief Description                               |
| ----- | ------------------------------------------------------------ | ----------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Animate Rope\|Animate Rope]]           | Makes a rope move at your command.              |
| 2nd   | [[rangoric-srd/spells/Wood Shape\|Wood Shape]]               | Rearranges wooden objects to suit you.          |
| 3rd   | [[rangoric-srd/spells/Stone Shape\|Stone Shape]]             | Sculpts stone into any shape.                   |
| 4th   | [[rangoric-srd/spells/Minor Creation\|Minor Creation]]       | Creates one cloth or wood object.               |
| 5th   | [[rangoric-srd/spells/Fabricate\|Fabricate]]                 | Transforms raw materials into finished items.   |
| 6th   | [[rangoric-srd/spells/Major Creation\|Major Creation]]       | As minor creation, plus stone and metal.        |
| 7th   | [[rangoric-srd/spells/Hardening\|Hardening]]                 | Increases hardness of target by 1 per 2 levels. |
| 7th   | [[rangoric-srd/spells/Wall of Iron\|Wall of Iron]] (M)       | 30 hp/four levels; can topple onto foes.        |
| 8th   | [[rangoric-srd/spells/True Creation (Spell)\|True Creation]] | Creates permanent non-magical object.           |
| 8th   | [[rangoric-srd/spells/Statue\|Statue]] (M)                   | Subject can become a statue at will.            |
| 9th   | [[rangoric-srd/spells/Prismatic Sphere\|Prismatic sphere]]   | As prismatic wall, but surrounds on all sides.  |
