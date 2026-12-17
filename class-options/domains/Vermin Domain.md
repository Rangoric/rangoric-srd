---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: vermin-domain
    name: "Vermin Domain"
    tags: [option-type/domain, druid-domain, domain/vermin, unique]
    decks:
      - id: vermin-domain-powers
        name: "Granted Powers"
        cards: [vermin-domain-vermin-whisperer]
      - id: vermin-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/sudden-sting
            value: query-domain-power-8
  - id: vermin-domain-vermin-whisperer
    name: "Vermin Whisperer"
    tags: [domain-power]
    effects:
      - on: Wild Empathy On Vermin
        type: base
        magnitude: 1
  - id: vermin-domain-sudden-sting
    name: "Sudden Sting"
    tags: [domain-power, domain-power/sudden-sting]
---

# Vermin Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You see the perfection of nature in the spindly limbs and strange forms of all vermin, great and small alike.

**Vermin Whisperer (Su)**: You can use your wild empathy ability on vermin. When you do so, you impart a modicum of implanted intelligence on the vermin, allowing you to interact with vermin as if they were animals. Vermin whisperer functions only on vermin that are mindless or have an Intelligence score of 2 or lower.

**Sudden Sting (Su)**: At 8th level, you can inflict a lingering, painful sting as a swift action that requires a successful melee touch attack. This sting deals 1d4 points of piercing damage plus 1 point for every 2 druid levels you have, and it attacks the target’s Fortitude at half your druid level + your Constitution modifier, and on a hit the target becomes staggered for 1 round. This is a pain effect. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Domain Spells

| Level | Spell                                                                                            | Brief Description                                                 |
| ----- | ------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Ant Haul\|Ant Haul]] (M)                                                   | Triples carrying capacity of a creature.                          |
| 2nd   | [[rangoric-srd/spells/Summon Swarm\|Summon Swarm]]                                               | Summons swarm of bats, rats, or spiders.                          |
| 3rd   | [[rangoric-srd/spells/Vermin Shape I\|Vermin Shape I]] (M)                                       | Take the form and some of the powers of a Small or Medium vermin. |
| 4th   | [[rangoric-srd/spells/Vermin Shape II\|Vermin Shape II]] (M)                                     | As vermin shape, but Tiny or Large.                               |
| 5th   | [[rangoric-srd/spells/Insect Plague\|Insect Plague]]                                             | Locust swarms attack creatures.                                   |
| 6th   | [[rangoric-srd/spells/Swarm Skin\|Swarm Skin]] (M)                                               | Turns your body into a swarm of vermin.                           |
| 7th   | [[rangoric-srd/spells/Creeping Doom\|Creeping Doom]]                                             | Four insect swarms attack at your command.                        |
| 8th   | Verminous Transformation                                                                         | Partially transform into a swarm.                                 |
| 9th   | [[rangoric-srd/spells/Summon Nature’s Ally IX\|Summon Nature’s Ally IX]] (1d3 purple worms only) | Calls creature to fight.                                          |
