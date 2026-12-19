---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: evil-domain
    name: "Evil Domain"
    tags: [option-type/domain, cleric-domain, domain/evil, unique]
    decks:
      - id: evil-domain-powers
        name: "Granted Powers"
        cards: [evil-domain-touch-of-evil]
      - id: evil-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/scythe-of-evil
            value: query-domain-power-8
  - id: evil-domain-granted-power
    name: "Evil Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/evil, unique]
    effects:
      - on: Caster Level
        type: untyped
        magnitude: 1
        for-tags: evil
  - id: evil-domain-touch-of-evil
    name: "Touch of Evil"
    tags: [domain-power]
  - id: evil-domain-scythe-of-evil
    name: "Scythe of Evil"
    tags: [domain-power, domain-power/scythe-of-evil]
---

# Evil Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Daemon Subdomain|Daemon]], [[rangoric-srd/class-options/domains/Demon Subdomain|Demon]], [[rangoric-srd/class-options/domains/Devil Subdomain|Devil]].

## Granted Powers

You are sinister and cruel, and have wholly pledged your soul to the cause of evil.

**Touch of Evil (Sp)**: You can cause a creature to become sickened as a melee touch attack. Creatures sickened by your touch count as good for the purposes of spells with the evil descriptor. This ability lasts for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Scythe of Evil (Su)**: At 8th level, you can give a weapon touched the _[[rangoric-srd/magic-items/weapon-abilities/Unholy|unholy]]_ special weapon quality for a number of rounds equal to 1/2 your cleric level. You can use this ability once per day at 8th level, and an additional time per day for every four levels beyond 8th.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You cast evil spells at +1 caster level.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                     | Brief Description                                                                |
| ----- | ----------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Protection from Good\|Protection from Good]]                        | +2 to AC and defenses, counter mind control, hedge out elementals and outsiders. |
| 2nd   | [[rangoric-srd/spells/Desecrate\|Desecrate]] (M)                                          | Fills area with negative energy, making undead stronger.                         |
| 2nd   | [[rangoric-srd/spells/Align Weapon\|Align Weapon]] (evil only)                            | Weapon becomes good, evil, lawful, or chaotic.                                   |
| 3rd   | [[rangoric-srd/spells/Magic Circle against Good\|Magic Circle against Good]]              | As protection spells, but 10-ft. radius and 10 min./level.                       |
| 4th   | [[rangoric-srd/spells/Unholy Blight\|Unholy Blight]]                                      | Damages and sickens good creatures.                                              |
| 5th   | [[rangoric-srd/spells/Dispel Good\|Dispel Good]]                                          | +4 bonus against attacks by good creatures.                                      |
| 6th   | [[rangoric-srd/spells/Create Undead\|Create Undead]] (M)                                  | Create ghouls, ghasts, mummies, or mohrgs.                                       |
| 7th   | [[rangoric-srd/spells/Blasphemy\|Blasphemy]]                                              | Kills, paralyzes, weakens, or dazes nonevil subjects.                            |
| 8th   | [[rangoric-srd/spells/Unholy Aura\|Unholy Aura]] (F)                                      | +4 to AC, +4 resistance, SR 25 against good spells.                              |
| 9th   | [[rangoric-srd/spells/Summon Monster IX\|Summon Monster IX]] (cast as an evil spell only) | Calls extraplanar creature to fight for you.                                     |
