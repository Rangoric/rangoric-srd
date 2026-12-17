---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: rune-domain
    name: "Rune Domain"
    tags: [option-type/domain, cleric-domain, domain/rune, unique]
    decks:
      - id: rune-domain-powers
        name: "Granted Powers"
        cards: [rune-domain-blast-rune]
      - id: rune-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/spell-rune
            value: query-domain-power-8
      - id: rune-domain-feat
        name: "Bonus Feat"
        granted: true
        cards: [scribe-scroll]
  - id: rune-domain-granted-power
    name: "Rune Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/rune, unique]
    decks:
      - id: rune-domain-granted-power-feat
        name: "Bonus Feat"
        granted: true
        cards: [scribe-scroll]
  - id: rune-domain-blast-rune
    name: "Blast Rune"
    tags: [domain-power]
  - id: rune-domain-spell-rune
    name: "Spell Rune"
    tags: [domain-power, domain-power/spell-rune]
---

# Rune Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Language Subdomain|Language]], [[rangoric-srd/class-options/domains/Wards Subdomain|Wards]].

## Granted Powers

In strange and eldritch runes you find potent magic. You gain [[rangoric-srd/feats/Scribe Scroll|Scribe Scroll]] as a bonus feat.

**Blast Rune (Sp)**: As a standard action, you can create a blast rune in any adjacent square. Any creature entering this square takes 1d6 points of damage + 1 point for every two cleric levels you possess. This rune deals either acid, cold, electricity, or fire damage, decided when you create the rune. The rune is invisible and lasts a number of rounds equal to your cleric level or until discharged. You cannot create a blast rune in a square occupied by another creature. This rune counts as a 1st-level spell for the purposes of dispelling. It can be discovered with a DC 26 [[rangoric-srd/skills/Perception|Perception]] check and disarmed with a DC 26 [[rangoric-srd/skills/Engineering|Engineering]] check. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Spell Rune (Sp)**: At 8th level, you can attach another spell that you cast to one of your blast runes, causing that spell to affect the creature that triggers the rune, in addition to the damage. This spell must be of at least one level lower than the highest-level cleric spell you can cast and it must target one or more creatures. Regardless of the number of targets the spell can normally affect, it only affects the creature that triggers the rune.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Free Scribe Scroll feat.

## Domain Spells

| Level | Spell                                                                       | Brief Description                                                    |
| ----- | --------------------------------------------------------------------------- | -------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Erase\|Erase]]                                        | Mundane or magical writing vanishes.                                 |
| 2nd   | [[rangoric-srd/spells/Secret Page\|Secret Page]]                            | Changes one page to hide its real content.                           |
| 3rd   | [[rangoric-srd/spells/Glyph of Warding\|Glyph of Warding]]                  | Inscription harms those who pass it.                                 |
| 4th   | [[rangoric-srd/spells/Explosive Runes\|Explosive Runes]]                    | Deals 6d6 damage when read.                                          |
| 5th   | [[rangoric-srd/spells/Planar Binding, Lesser\|Lesser Planar Binding]]       | Traps extraplanar creature of 6 HD or less until it performs a task. |
| 6th   | [[rangoric-srd/spells/Glyph of Warding, Greater\|Greater Glyph of Warding]] | As glyph of warding, but up to 10d8 damage or 6th-level spell.       |
| 7th   | [[rangoric-srd/spells/Instant Summons\|Instant Summons]]                    | Prepared object appears in your hand.                                |
| 8th   | [[rangoric-srd/spells/Symbol of Death\|Symbol of Death]]                    | Triggered rune slays nearby creatures.                               |
| 9th   | [[rangoric-srd/spells/Teleportation Circle\|Teleportation Circle]]          | Circle teleports any creature inside to designated spot.             |
