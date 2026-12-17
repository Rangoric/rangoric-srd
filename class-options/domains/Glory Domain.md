---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: glory-domain
    name: "Glory Domain"
    tags: [option-type/domain, cleric-domain, domain/glory, unique]
    decks:
      - id: glory-domain-powers
        name: "Granted Powers"
        cards: [glory-domain-touch-of-glory]
      - id: glory-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/divine-presence
            value: query-domain-power-8
  - id: glory-domain-granted-power
    name: "Glory Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/glory, unique]
  - id: glory-domain-touch-of-glory
    name: "Touch of Glory"
    tags: [domain-power]
  - id: glory-domain-divine-presence
    name: "Divine Presence"
    tags: [domain-power, domain-power/divine-presence]
---

# Glory Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Heroism Subdomain|Heroism]], [[rangoric-srd/class-options/domains/Honor Subdomain|Honor]].

## Granted Powers

You are infused with the glory of the divine, and are a true foe of the undead. In addition, when you channel positive energy to harm undead creatures, the attack bonus of the channel is increased by 2.

**Touch of Glory (Sp)**: You can cause your hand to shimmer with divine radiance, allowing you to touch a creature as a standard action and give it a bonus equal to your cleric level on a single Charisma-based skill check or Charisma ability check. This ability lasts for 1 hour or until the creature touched elects to apply the bonus to a roll. You can use this ability to grant the bonus a number of times per day equal to 3 + your Wisdom modifier.

**Divine Presence (Su)**: At 8th level, you can emit a 30-foot aura of divine presence for a number of rounds per day equal to your cleric level. All allies within this aura are treated as if under the effects of a _[[rangoric-srd/spells/Sanctuary|sanctuary]]_ spell with an attack bonus equal to 1/2 your cleric level + your Wisdom modifier. These rounds do not need to be consecutive. Activating this ability is a standard action. If an ally leaves the area or makes an attack, the effect ends for that ally. If you make an attack, the effect ends for you and your allies.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Your [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]] gains a +2 bonus on its attack against undead (including the [[rangoric-srd/feats/Turn Undead|Turn Undead]] feat) and deals +1d6 damage to undead.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                        | Brief Description                                                                                    |
| ----- | ------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Disrupt Undead\|Disrupt Undead]]       | Deals 1d6 damage to one undead.                                                                      |
| 1st   | [[rangoric-srd/spells/Shield of Faith\|Shield of Faith]] (M) | Aura grants +2 or higher deflection bonus.                                                           |
| 2nd   | [[rangoric-srd/spells/Bless Weapon\|Bless Weapon]]           | Weapon strikes true against evil foes.                                                               |
| 3rd   | [[rangoric-srd/spells/Searing Light\|Searing Light]]         | Ray deals 1d8/two levels damage, more against undead.                                                |
| 4th   | [[rangoric-srd/spells/Holy Smite\|Holy Smite]]               | Damages and [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|blinds]] evil creatures. |
| 5th   | [[rangoric-srd/spells/Holy Sword\|Holy Sword]]               | Weapon becomes +5, deals +2d6 damage against evil.                                                   |
| 5th   | [[rangoric-srd/spells/Righteous Might\|Righteous Might]]     | Your size increases, and you gain combat bonuses.                                                    |
| 6th   | [[rangoric-srd/spells/Bolt Of Glory\|Bolt of Glory]]         | Fires a magical bolt that deal damage according to the target's type and origin.                     |
| 6th   | [[rangoric-srd/spells/Undeath to Death\|Undeath to Death]]   | Destroys 1d4 HD/level undead (max 20d4).                                                             |
| 7th   | [[rangoric-srd/spells/Sunbeam\|Sunbeam]]                     | Beam [[rangoric-srd/rules/Special Abilities and Conditions#^blinded\|blinds]] and deals 4d6 damage.  |
| 8th   | [[rangoric-srd/spells/Crown Of Glory\|Crown of Glory]]       | The caster is imbued with an aura of celestial authority, inspiring awe in all lesser creatures.     |
| 8th   | [[rangoric-srd/spells/Holy Aura\|Holy Aura]] (F)             | +4 to AC, +4 resistance, and SR 25 against evil spells.                                              |
| 9th   | [[rangoric-srd/spells/Gate\|Gate]]                           | Connects two planes for travel or summoning.                                                         |
