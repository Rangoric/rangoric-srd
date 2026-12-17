---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: war-domain
    name: "War Domain"
    tags: [option-type/domain, cleric-domain, domain/war, unique]
    decks:
      - id: war-domain-powers
        name: "Granted Powers"
        cards: [war-domain-battle-rage]
      - id: war-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/weapon-master
            value: query-domain-power-8
  - id: war-domain-granted-power
    name: "War Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/war, unique]
  - id: war-domain-battle-rage
    name: "Battle Rage"
    tags: [domain-power]
  - id: war-domain-weapon-master
    name: "Weapon Master"
    tags: [domain-power, domain-power/weapon-master]
---

# War Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Blood Subdomain|Blood]], [[rangoric-srd/class-options/domains/Tactics Subdomain|Tactics]].

## Granted Powers

You are a crusader for your god, always ready and willing to fight to defend your faith.

**Battle Rage (Sp)**: You can touch a creature as a standard action to give it a bonus on melee damage rolls equal to 1/2 your cleric level for 1 round (minimum +1). You can do so a number of times per day equal to 3 + your Wisdom modifier.

**Weapon Master (Su)**: At 8th level, as a swift action, you gain the use of one combat feat for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive and you can change the feat chosen each time you use this ability. You must meet the prerequisites to use this feat.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Free Martial Weapon Proficiency with deity’s favored weapon (if necessary) and Weapon Focus with the deity’s favored weapon.

## Domain Spells

| Level | Spell                                                      | Brief Description                                                                                      |
| ----- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------ |
| 1st   | [[rangoric-srd/spells/Magic Weapon\|Magic Weapon]]         | Weapon gains +1 bonus.                                                                                 |
| 2nd   | [[rangoric-srd/spells/Spiritual Weapon\|Spiritual Weapon]] | Magical weapon attacks on its own.                                                                     |
| 3rd   | [[rangoric-srd/spells/Magic Vestment\|Magic Vestment]]     | Armor or shield gains +1 enhancement per four levels.                                                  |
| 4th   | [[rangoric-srd/spells/Divine Power\|Divine Power]]         | You gain +1 per three levels on attacks, damage, and Str checks, 1 hp/level, and an extra attack.      |
| 5th   | [[rangoric-srd/spells/Flame Strike\|Flame Strike]]         | Smite foes with divine fire (1d6/level damage).                                                        |
| 6th   | [[rangoric-srd/spells/Blade Barrier\|Blade Barrier]]       | Wall of blades deals 1d6/level damage.                                                                 |
| 7th   | [[rangoric-srd/spells/Power Word Blind\|Power Word Blind]] | [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|Blinds]] creature with 200 hp or less. |
| 8th   | [[rangoric-srd/spells/Power Word Stun\|Power Word Stun]]   | Stuns creature with 150 hp or less.                                                                    |
| 9th   | [[rangoric-srd/spells/Power Word Kill\|Power Word Kill]]   | Kills creature with 100 hp or less.                                                                    |
