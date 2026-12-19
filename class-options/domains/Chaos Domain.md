---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: chaos-domain
    name: "Chaos Domain"
    tags: [option-type/domain, cleric-domain, domain/chaos, unique]
    decks:
      - id: chaos-domain-powers
        name: "Granted Powers"
        cards: [chaos-domain-touch-of-chaos]
      - id: chaos-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/chaos-blade
            value: query-domain-power-8
  - id: chaos-domain-granted-power
    name: "Chaos Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/chaos, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: chaotic
  - id: chaos-domain-touch-of-chaos
    name: "Touch of Chaos"
    tags: [domain-power]
  - id: chaos-domain-chaos-blade
    name: "Chaos Blade"
    tags: [domain-power, domain-power/chaos-blade]
---

# Chaos Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Azata Subdomain|Azata]], [[rangoric-srd/class-options/domains/Demon Subdomain|Demon]], [[rangoric-srd/class-options/domains/Protean Subdomain|Protean]].

## Granted Powers

Your touch infuses life and weapons with chaos, and you revel in all things anarchic.

**Touch of Chaos (Sp)**: You can imbue a target with chaos as a melee touch attack. For the next round, anytime the target rolls a d20, he must [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the less favorable result]]. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Chaos Blade (Su)**: At 8th level, you can give a weapon touched the _[[rangoric-srd/magic-items/weapon-abilities/Anarchic|anarchic]]_ special weapon quality for a number of rounds equal to 1/2 your cleric level. You can use this ability once per day at 8th level, and an additional time per day for every four levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You cast chaotic spells at +1 caster level.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                       | Brief Description                                                                |
| ----- | ------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Protection from Law\|Protection from Law]]                            | +2 to AC and defenses, counter mind control, hedge out elementals and outsiders. |
| 2nd   | [[rangoric-srd/spells/Shatter\|Shatter]]                                                    | Sonic vibration damages objects or crystalline creatures.                        |
| 2nd   | [[rangoric-srd/spells/Align Weapon\|Align Weapon]] (chaos only)                             | Weapon becomes good, evil, lawful, or chaotic.                                   |
| 3rd   | [[rangoric-srd/spells/Magic Circle against Law\|Magic Circle against Law]]                  | As protection spells, but 10-ft. radius and 10 min./level.                       |
| 4th   | [[rangoric-srd/spells/Chaos Hammer\|Chaos Hammer]]                                          | Damages and staggers lawful creatures.                                           |
| 5th   | [[rangoric-srd/spells/Dispel Law\|Dispel Law]]                                              | +4 bonus against attacks by lawful creatures.                                    |
| 6th   | [[rangoric-srd/spells/Animate Objects\|Animate Objects]]                                    | Objects attack your foes.                                                        |
| 7th   | [[rangoric-srd/spells/Word of Chaos\|Word of Chaos]]                                        | Kills, confuses, stuns, or deafens nonchaotic subjects.                          |
| 8th   | [[rangoric-srd/spells/Cloak of Chaos\|Cloak of Chaos]] (F)                                  | +4 to AC, +4 resistance, SR 25 against lawful spells.                            |
| 9th   | [[rangoric-srd/spells/Summon Monster IX\|Summon Monster IX]] (cast as a chaotic spell only) | Calls extraplanar creature to fight for you.                                     |
