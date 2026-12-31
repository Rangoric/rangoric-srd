---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: serpentine-bloodline
    name: "Serpentine Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: serpentine-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-persuasion]
      - id: serpentine-bloodline-features
        name: "Bloodline Features"
        cards: [serpentine-bloodline-arcana, serpentine-bloodline-serpents-fang]
      - id: serpentine-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/serpentine
            value: query-sorcerer-bloodline-feats
  - id: serpentine-bloodline-arcana
    name: "Serpentine Bloodline Arcana"
  - id: serpentine-bloodline-serpents-fang
    name: "Serpent's Fang"
    tags: [sorcerer-bloodline-power/1]
  - id: serpentine-bloodline-serpentfriend
    name: "Serpentfriend"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: serpentine-bloodline
        count: 1
  - id: serpentine-bloodline-snakeskin
    name: "Snakeskin"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: serpentine-bloodline
        count: 1
  - id: serpentine-bloodline-den-of-vipers
    name: "Den of Vipers"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: serpentine-bloodline
        count: 1
  - id: serpentine-bloodline-scaled-soul
    name: "Scaled Soul"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: serpentine-bloodline
        count: 1
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Serpentine Bloodline

Your bloodline carries the lingering stain of ancient serpent ancestries that ruled when the world was young; your forebears were likely favored slaves anointed by their reptilian masters and gifted with their cold cunning and subtle manipulation. While deception and a mesmeric charm are your birthright, you may struggle for truth in spite of your heritage.

**Class Skill**: [[rangoric-srd/skills/Persuasion|Persuasion]].

**Bonus Spells**: _[[rangoric-srd/spells/Hypnotism|hypnotism]]_ (3rd), _[[rangoric-srd/spells/Delay Poison|delay poison]]_ (5th), _[[rangoric-srd/spells/Summon Monster III|summon monster III]]_ (reptiles only) (7th), _[[rangoric-srd/spells/Poison|poison]]_ (9th), _[[rangoric-srd/spells/Hold Monster|hold monster]]_ (11th), _mass suggestion_ (13th), _[[rangoric-srd/spells/Summon Monster VII|summon monster VII]]_ (reptiles only) (15th), _[[rangoric-srd/spells/Irresistible Dance|irresistible dance]]_ (17th), _[[rangoric-srd/spells/Dominate Monster|dominate monster]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Engineering, Imitation, Intimidation, Persuasion, Sleight of Hand or Stealth).

**Bloodline Arcana**: Your powers of compulsion can affect even bestial creatures. Whenever you cast a mind-affecting or language-dependent spell, it affects animals, magical beasts, and monstrous humanoids as if they were humanoids who understood your language.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Envenomed (Mutated Bloodline)|envenomed mutated bloodline]].

## Bloodline Powers

The treacherous and yet hypnotic serpent's blood that flows through you taints your magic with a sinuous and seductive grace.

**Serpent's Fang (Ex)**: At 1st level, you can grow fangs as a free action. These fangs are treated as a natural weapon inflicting 1d4 points of damage plus your Strength modifier (1d3 if you are Small) plus poison (Bite—injury; _attack_ 1/2 your sorcerer level + your Constitution modifier vs Fortitude; _frequency_ 1/round for 6 rounds; _effect_ 1 Con damage; _cure_ 1 miss). At 5th level, these fangs are considered magical for the purpose of overcoming DR and the poison damage increases to 1d2 Con. At 7th level, your poison requires 2 misses to cure. At 11th level, your poison damage increases to 1d4 Con. You can use your fangs for a number of rounds per day equal to 3 + your Charisma modifier.

**Serpentfriend (Ex)**: At 3rd level, you can use _[[rangoric-srd/spells/Speak with Animals|speak with animals]]_ at will with reptilian animals (including various forms of dinosaurs, lizards, and other cold-blooded creatures), and you gain a viper familiar using your sorcerer level –2 as your effective wizard level.

**Snakeskin (Ex)**: At 9th level, you gain a +1 bonus to natural armor, a +2 ancestry bonus on defenses against poison, and a +2 bonus on Escape Artist checks. At 13th level and 17th level, these bonuses increase by +1.

**Den of Vipers (Sp)**: At 15th level, you may summon a host of writhing serpents. This power acts as _[[rangoric-srd/spells/Creeping Doom|creeping doom]]_, but the swarms' poison inflicts Con damage and any creature other than you sharing a space with a swarm is entangled.

**Scaled Soul (Su)**: At 20th level, you gain the shapechanger subtype, and you can assume the form of a reptilian humanoid (as _[[rangoric-srd/spells/Alter Self|alter self]]_) or snake of Diminutive to Huge size (as _[[rangoric-srd/spells/Beast Shape III|beast shape III]]_) at will. You retain the power of speech and the ability to use somatic spell components when transformed. You also become immune to poison and paralysis. You may use serpent's fang as often as desired, and you may choose to inflict damage to any ability score.
