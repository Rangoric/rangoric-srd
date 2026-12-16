---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: celestial-bloodline
    name: "Celestial Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: celestial-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-fieldcraft, class-skill-medicine]
      - id: celestial-bloodline-features
        name: "Bloodline Features"
        cards: [celestial-bloodline-arcana, celestial-bloodline-heavenly-fire]
      - id: celestial-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/celestial
            value: query-sorcerer-bloodline-feats
  - id: celestial-bloodline-arcana
    name: "Celestial Bloodline Arcana"
  - id: celestial-bloodline-heavenly-fire
    name: "Heavenly Fire"
    tags: [sorcerer-bloodline-power/1]
  - id: celestial-bloodline-celestial-resistances
    name: "Celestial Resistances"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: celestial-bloodline
        count: 1
  - id: celestial-bloodline-wings-of-heaven
    name: "Wings of Heaven"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: celestial-bloodline
        count: 1
  - id: celestial-bloodline-conviction
    name: "Conviction"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: celestial-bloodline
        count: 1
  - id: celestial-bloodline-ascension
    name: "Ascension"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: celestial-bloodline
        count: 1
---

# Celestial Bloodline

Your bloodline is blessed by a celestial power, either from a celestial ancestor or through divine intervention. Although this power drives you along the path of good, your fate (and alignment) is your own to determine.

**Class Skill**: [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] and [[rangoric-srd/skills/Medicine|Medicine]].

**Bonus Spells**: _[[rangoric-srd/spells/Bless|bless]]_ (3rd), _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (5th), _[[rangoric-srd/spells/Magic Circle against Evil|magic circle against evil]]_ (7th), _[[rangoric-srd/spells/Remove Curse|remove curse]]_ (9th),_[[rangoric-srd/spells/Flame Strike|flame strike]]_ (11th), _[[rangoric-srd/spells/Dispel Magic, Greater|greater dispel magic]]_ (13th), _[[rangoric-srd/spells/Banishment|banishment]]_ (15th), _[[rangoric-srd/spells/Sunburst|sunburst]]_ (17th),_[[rangoric-srd/spells/Gate|gate]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Extend Spell|Extend Spell]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Ride-By Attack|Ride-By Attack]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Theology), [[rangoric-srd/feats/Weapon Finesse|Weapon Finesse]].

**Bloodline Arcana**: Whenever you cast a spell of the summoning subschool, the creatures summoned gain DR/evil equal to 1/2 your sorcerer level (minimum 1). This does not stack with any DR the creature might have.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Empyreal (Mutated Bloodline)|empyreal mutated bloodline]].

## Bloodline Powers

Your celestial heritage grants you a great many powers, but they come at a price. The lords of the higher planes are watching you and your actions closely.

**Heavenly Fire (Sp)**: Starting at 1st level, you can unleash a ray of heavenly fire as a standard action, targeting any foe within 30 feet as a ranged touch attack. Against evil creatures, this ray deals 1d4 points of damage + 1 for every two sorcerer levels you possess. This damage is divine and not subject to energy resistance or immunity. This ray heals good creatures of 1d4 points of damage + 1 for every two sorcerer levels you possess. A good creature cannot benefit from your heavenly fire more than once per day. Neutral creatures are neither harmed nor healed by this effect. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Celestial Resistances (Ex)**: At 3rd level, you gain resist acid 5 and resist cold 5. At 9th level, your resistances increase to 10.

**Wings of Heaven (Su)**: At 9th level, you can sprout feathery wings and fly for a number of minutes per day equal to your sorcerer level, with a speed of 60 feet and good maneuverability. This duration does not need to be consecutive, but it must be used in 1 minute increments.

**Conviction (Su)**: At 15th level, you can reroll any one ability check, attack roll, or skill check you just made, or make one attack that just hit your defense reroll. You must decide to use this ability after the die is rolled, but before the results are revealed by the GM. You must take the second result, even if it is worse. You can use this ability once per day.

**Ascension (Su)**: At 20th level, you become infused with the power of the heavens. You gain immunity to acid, cold, and petrification. You also gain resist electricity 10, resist fire 10, and a +4 ancestry bonus on defenses against poison. Finally, you gain unlimited use of the wings of heaven ability. Finally, you gain the ability to speak with any creature that has a language (as per the _[[rangoric-srd/spells/Tongues|tongues]]_ spell).
