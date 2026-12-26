---
srd-type: "class-option"
section: "Class Options"
option-type: "medium-spirit"
class: ["Medium"]
tags: [option-type/medium-spirit]
status: draft
pi-review: 2026-11-17
cards:
  - id: champion-spirit
    name: "Champion Spirit"
    tags: [option-type/medium-spirit]
    decks:
      - id: medium-spirit-power-lesser
        name: "Lesser Spirit Power"
        cards: [champion-spirit-champions-prowess]
      - medium-spirit-power-intermediate
      - medium-spirit-power-greater
      - medium-spirit-power-supreme
  - id: champion-spirit-champions-prowess
    name: "Champion’s Prowess"
    tags: [medium-spirit-power/lesser, lent]
    decks:
      - id: proficiency
        name: "Proficiencies"
        cards: [martial-weapon-proficiency, champion-spirit-champions-prowess-exotic]
  - id: champion-spirit-sudden-attack
    name: "Sudden Attack"
    tags: [medium-spirit-power/intermediate]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: champion-spirit-champions-prowess
        count: 1
  - id: champion-spirit-fleet-charge
    name: "Fleet Charge"
    tags: [medium-spirit-power/greater]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: champion-spirit-sudden-attack
        count: 1
  - id: champion-spirit-legendary-champion
    name: "Legendary Champion"
    tags: [medium-spirit-power/supreme]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: champion-spirit-fleet-charge
        count: 1
  - id: champion-spirit-champions-prowess-exotic
    name: "Exotic Weapon (Champion’s Prowess)"
    tags: [proficiency]
    pick-tags: [weapon, exotic]
    on: Proficient
    type: base
    magnitude: 1
    for: pick
---

# Champion Spirit

_A legend of [[rangoric-srd/classes/Medium (Class)#^medium-spirit|spirits]] for the [[rangoric-srd/classes/Medium (Class)|medium]]._ A champion spirit is a paragon of skill at arms.

**Spirit Bonus**: When you channel a champion, your spirit bonus applies on attack rolls, non-spell damage rolls, Strength checks, Strength-based skill checks, and Fortitude Defense. ^champion-spirit-bonus

**Seance Boon**: You gain a +2 bonus on all non-spell damage rolls. ^champion-seance-boon

**Favored Locations**: Arenas, battlefields, places of violence, practice yards.

**Influence Penalty**: You take a penalty equal to your spirit bonus on Intelligence checks and Intelligence-based skill checks, and to your caster level (to a minimum of caster level 0); as usual, a [[rangoric-srd/spells/Magic Overview#^lowered-caster-level|reduced caster level]] may render you unable to cast spells. You can’t benefit from effects that increase your caster level. ^champion-influence-penalty

**Taboos**: Choose one: you are superstitious about arcane spellcasting, so you must not be the willing target of arcane spells or abilities and you can’t lower your Will Defense against even harmless arcane spells and abilities; you may not make an attack with any weapon except a specific manufactured weapon (such as "my father’s +2 falchion") that you choose when you take the taboo, and you may not choose unarmed strike for this taboo; you must accept any challenge to prove your prowess in battle, including challenges to single combat—if you or an ally breaks the rules of the challenge, you break this taboo. ^champion-taboos

## Spirit Powers

**Champion’s Prowess (Lesser, Su)**: You gain proficiency in all [[rangoric-srd/equipment/Equipment Weapons#Weapon Categories|martial weapons]] and in one exotic weapon of your choice, which you choose each time you channel a champion spirit. ^champions-prowess

**Sudden Attack (Intermediate, Su)**: Whenever you take a [[rangoric-srd/combat/Combat Actions#Full Attack|full-attack action]], you gain one additional attack at your highest base attack bonus. This ability stacks with the extra attack from _[[rangoric-srd/spells/Haste|haste]]_, but it doesn’t stack with special actions that grant extra attacks, such as [[rangoric-srd/classes/Monk#^monk-flurry-of-blows|flurry of blows]] or [[rangoric-srd/classes/Magus#^magus-spell-combat|spell combat]]. Sudden attack works as normal with full-attack options such as [[rangoric-srd/combat/Combat Special Attacks#Two-Weapon Fighting|two-weapon fighting]]. ^sudden-attack

**Fleet Charge (Greater, Su)**: You can take a swift action and a full action to move up to your speed and then make a full attack. This special action doesn’t combine with sudden attack, but works as normal with effects such as _haste_ and two-weapon fighting. As soon as you begin moving, you are considered to have begun the full action, even if circumstances prevent you from attacking at the end of your movement. ^fleet-charge

**Legendary Champion (Supreme, Su)**: You gain two combat feats of your choice, and you can choose different feats each time you channel a champion spirit. You can treat your base attack bonus from your medium levels as equal to your medium level for the purposes of qualifying for combat feats and determining their effects, and you can count your medium levels as levels of one other class whose base attack bonus equals its class level (such as [[rangoric-srd/classes/Fighter|fighter]], [[rangoric-srd/classes/Barbarian|barbarian]], or [[rangoric-srd/classes/Slayer|slayer]]) for the purpose of qualifying for the two new combat feats. ^legendary-champion
