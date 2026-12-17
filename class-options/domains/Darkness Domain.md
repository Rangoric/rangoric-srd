---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: darkness-domain
    name: "Darkness Domain"
    tags: [option-type/domain, cleric-domain, domain/darkness, unique]
    decks:
      - id: darkness-domain-powers
        name: "Granted Powers"
        cards: [darkness-domain-touch-of-darkness]
      - id: darkness-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/eyes-of-darkness
            value: query-domain-power-8
      - id: darkness-domain-feat
        name: "Bonus Feat"
        granted: true
        cards: [blind-fight]
  - id: darkness-domain-granted-power
    name: "Darkness Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/darkness, unique]
    decks:
      - id: darkness-domain-granted-power-feat
        name: "Bonus Feat"
        granted: true
        cards: [blind-fight]
  - id: darkness-domain-touch-of-darkness
    name: "Touch of Darkness"
    tags: [domain-power]
  - id: darkness-domain-eyes-of-darkness
    name: "Eyes of Darkness"
    tags: [domain-power, domain-power/eyes-of-darkness]
---

# Darkness Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Loss Subdomain|Loss]], [[rangoric-srd/class-options/domains/Night Subdomain|Night]].

## Granted Powers

You manipulate shadows and darkness. In addition, you receive [[rangoric-srd/feats/Blind-Fight|Blind-Fight]] as a bonus feat.

**Touch of Darkness (Sp)**: As a melee touch attack, you can cause a creature's vision to be fraught with shadows and darkness. The creature touched treats all other creatures as if they had concealment, suffering a 20% miss chance on all attack rolls. This effect lasts for a number of rounds equal to 1/2 your cleric level (minimum 1). You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Eyes of Darkness (Su)**: At 8th level, your vision is not impaired by lighting conditions, even in absolute darkness and magic darkness. You can use this ability for a number of rounds per day equal to 1/2 your cleric level. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Free Blind-Fight feat.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                                                 | Brief Description                                                                        |
| ----- | ------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Obscuring Mist\|Obscuring Mist]]                                | Fog surrounds you.                                                                       |
| 2nd   | [[rangoric-srd/spells/Blindness-Deafness\|Blindness]] (only to cause blindness)       | Makes subject [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|blinded.]] |
| 3rd   | [[rangoric-srd/spells/Blacklight\|Blacklight]]                                        | Creats magical darkness that the caster can see through.                                 |
| 3rd   | [[rangoric-srd/spells/Deeper Darkness\|Deeper Darkness]]                              | Object sheds supernatural shadow in 60-ft. radius.                                       |
| 4th   | [[rangoric-srd/spells/Armor Of Darkness\|Armor of Darkness]]                          | Shroud obscures caster and grants darkvison and deflection bonus to AC.                  |
| 4th   | [[rangoric-srd/spells/Shadow Conjuration\|Shadow Conjuration]]                        | Mimics conjuration below 4th level, but only 20% real.                                   |
| 5th   | [[rangoric-srd/spells/Summon Monster V\|Summon monster V]] (only summons 1d3 shadows) | Calls extraplanar creature to fight for you.                                             |
| 6th   | [[rangoric-srd/spells/Prying Eyes\|Prying Eyes]]                                      | 1d4 +1/level floating eyes scout for you.                                                |
| 6th   | [[rangoric-srd/spells/Shadow Walk\|Shadow Walk]]                                      | Step into shadow to travel rapidly.                                                      |
| 7th   | [[rangoric-srd/spells/Nightmare (Spell)\|Nightmare]]                                  | Sends vision dealing 1d10 damage, fatigue.                                               |
| 7th   | [[rangoric-srd/spells/Power Word Blind\|Power Word Blind]]                            | Blinds creature with 200 hp or less.                                                     |
| 8th   | [[rangoric-srd/spells/Shadow Evocation, Greater\|Greater Shadow Evocation]]           | As shadow evocation, but up to 7th level and 60% real.                                   |
| 9th   | [[rangoric-srd/spells/Power Word Kill\|Power Word, Kill]]                             | Kills one creature with 100 hp or less.                                                  |
| 9th   | [[rangoric-srd/spells/Shades\|Shades]]                                                | As shadow conjuration, but up to 8th level and 80% real.                                 |
