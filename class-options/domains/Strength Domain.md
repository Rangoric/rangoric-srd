---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: strength-domain
    name: "Strength Domain"
    tags: [option-type/domain, cleric-domain, domain/strength, unique]
    decks:
      - id: strength-domain-powers
        name: "Granted Powers"
        cards: [strength-domain-strength-surge]
      - id: strength-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/might-of-the-gods
            value: query-domain-power-8
  - id: strength-domain-granted-power
    name: "Strength Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/strength, unique]
  - id: strength-domain-strength-surge
    name: "Strength Surge"
    tags: [domain-power]
  - id: strength-domain-might-of-the-gods
    name: "Might of the Gods"
    tags: [domain-power, domain-power/might-of-the-gods]
---

# Strength Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Ferocity Subdomain|Ferocity]], [[rangoric-srd/class-options/domains/Resolve Subdomain|Resolve]].

## Granted Powers

In strength and brawn there is truth—your faith gives you incredible might and power.

**Strength Surge (Sp)**: As a standard action, you can touch a creature to give it great strength. For 1 round, the target gains an enhancement bonus equal to 1/2 your cleric level (minimum +1) to melee attacks, combat maneuver checks that rely on Strength, Strength-based skills, and Strength checks. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Might of the Gods (Su)**: At 8th level, you can add your cleric level as an enhancement bonus to your Strength score for a number of rounds per day equal to your cleric level. This bonus only applies on Strength checks and Strength-based skill checks. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: You can perform a feat of strength as a supernatural ability. You gain an enhancement bonus to Strength equal to your cleric level. Activating the power is a free action, the power lasts 1 round, and it is usable once per day.

## Domain Spells

| Level | Spell                                                    | Brief Description                                                                                 |
| ----- | -------------------------------------------------------- | ------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Enlarge Person\|Enlarge Person]]   | Humanoid creature doubles in size.                                                                |
| 2nd   | [[rangoric-srd/spells/Bull’s Strength\|Bull’s Strength]] | Subject gains +4 to Str for 1 min./level.                                                         |
| 3rd   | [[rangoric-srd/spells/Magic Vestment\|Magic Vestment]]   | Armor or shield gains +1 enhancement per four levels.                                             |
| 4th   | [[rangoric-srd/spells/Spell Immunity\|Spell Immunity]]   | Subject is immune to one spell per four levels.                                                   |
| 5th   | [[rangoric-srd/spells/Righteous Might\|Righteous Might]] | Your size increases, and you gain combat bonuses.                                                 |
| 6th   | [[rangoric-srd/spells/Stoneskin\|Stoneskin]] (M)         | Ignore 10 points of damage per attack.                                                            |
| 7th   | [[rangoric-srd/spells/Grasping Hand\|Grasping Hand]]     | Large hand provides cover, pushes, or [[rangoric-srd/combat/Combat Maneuvers#Grapple\|grapples]]. |
| 8th   | [[rangoric-srd/spells/Clenched Fist\|Clenched Fist]]     | Large hand provides cover, pushes, or attacks your foes.                                          |
| 9th   | [[rangoric-srd/spells/Crushing Hand\|Crushing Hand]]     | Large hand provides cover, pushes, or crushes your foes.                                          |
