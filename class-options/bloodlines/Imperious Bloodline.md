---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
ancestry: "[[rangoric-srd/ancestries/Human|humans]]"
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-15
cards:
  - id: imperious-bloodline
    name: "Imperious Bloodline"
    tags: [option-type/bloodline]
    prerequisites:
      - query: query-ancestry-human
        count: 1
        as-of: levels
    decks:
      - id: imperious-bloodline-features
        name: "Bloodline Features"
        granted: true
        cards: [imperious-bloodline-performance-bonus, imperious-bloodline-arcana, imperious-bloodline-student-of-humanity]
      - id: imperious-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/imperious
            value: query-sorcerer-bloodline-feats
  - id: imperious-bloodline-performance-bonus
    name: "Performance Bonus (Oratory)"
  - id: imperious-bloodline-arcana
    name: "Imperious Bloodline Arcana"
  - id: imperious-bloodline-student-of-humanity
    name: "Student of Humanity"
    tags: [sorcerer-bloodline-power/1]
    prerequisites:
      - query: query-ancestry-human
        count: 1
        as-of: levels
  - id: imperious-bloodline-heroic-echo
    name: "Heroic Echo"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: imperious-bloodline
        count: 1
  - id: imperious-bloodline-take-your-best-shot
    name: "Take Your Best Shot"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: imperious-bloodline
        count: 1
  - id: imperious-bloodline-heroic-legends
    name: "Heroic Legends"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: imperious-bloodline
        count: 1
  - id: imperious-bloodline-immortal-legend
    name: "Immortal Legend"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: imperious-bloodline
        count: 1
---

# Imperious Bloodline

A scion of forgotten kings, with a lineage rich with the dust of ancient empires spanning every golden age of humanity's history, an imperious embodies the apex of human potential, as well as human temerity and uninhibited hubris.

**Ancestry**: a bloodline of [[rangoric-srd/ancestries/Human|human]] sorcerers, from the human's ancestry options.

**Class Skill**: none; you gain a +2 bonus on [[rangoric-srd/skills/Performance|Performance]] (oratory) checks instead.

**Bonus Spells**: _[[rangoric-srd/spells/Moment of Greatness|moment of greatness]]_ (3rd), _[[rangoric-srd/spells/Eagle’s Splendor|eagle's splendor]]_ (5th), _[[rangoric-srd/spells/Heroism|heroism]]_ (7th), _[[rangoric-srd/spells/Threefold Aspect|threefold aspect]]_ (9th), _[[rangoric-srd/spells/Command, Greater|greater command]]_ (11th), _[[rangoric-srd/spells/Repulsion|repulsion]]_ (13th), _[[rangoric-srd/spells/Age Resistance, Greater|greater age resistance]]_ (15th), _[[rangoric-srd/spells/Prediction of Failure|prediction of failure]]_ (17th), _[[rangoric-srd/spells/Overwhelming Presence|overwhelming presence]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Diehard|Diehard]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Heroic Defiance|Heroic Defiance]], [[rangoric-srd/feats/Heroic Recovery|Heroic Recovery]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lingering Spell|Lingering Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Arcana or Emulation), [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Persuasion or Intimidation).

**Bloodline Arcana**: Whenever you cast a harmful spell, you gain a bonus equal to the spell's level on [[rangoric-srd/skills/Intimidation|Intimidation]] checks made against any creature adversely affected by that spell until the end of your next turn. Adversely affected typically means damage, but it can also mean debilitating effects or conditions.

## Bloodline Powers

You draw upon ancestors both legendary and forgotten.

**Student of Humanity (Ex)**: At 1st level, you gain [[rangoric-srd/skills/Persuasion|Persuasion]] and [[rangoric-srd/skills/Society|Society]] as class skills and a +2 bonus on [[rangoric-srd/skills/Linguistics|Linguistics]] checks. In addition, when using these three skills to learn, study, or gather information about humans, you add an insight bonus equal to your Charisma bonus on such checks.

**Heroic Echo (Su)**: At 3rd level, when you receive a morale bonus from any spell, spell-like ability, or magic item, including those you cast on yourself, that bonus increases by +1. At 9th level, this ability also applies to competence bonuses. If you receive a morale effect (or a competence effect at 9th level) that affects an area or multiple targets, as an immediate action you can share your increased bonus with all other recipients. This increase to other participants lasts a number of rounds equal to your Charisma bonus. You can use this ability once per day, plus one time per three levels after 3rd.

**Take Your Best Shot (Su)**: At 9th level, if you are targeted by a harmful spell, spell-like ability, or supernatural ability and suffer no harm from it, whether because it missed your defense, spell resistance, the attack missing your AC, or some other protection, as an immediate action you can make an [[rangoric-srd/skills/Intimidation|Intimidation]] check to [[rangoric-srd/skills/Intimidation|demoralize]] the creature that produced the effect, but only if the creature that used the harmful effect is within 30 feet and can clearly see and hear you.

At 13th level, you can use this ability after an attack against your defense misses and so reduces its effects (if the effect doesn't attack a defense, you cannot use this ability).

**Heroic Legends (Su)**: At 15th level, you may [[rangoric-srd/classes/Bard#^inspire-greatness|inspire greatness]] or [[rangoric-srd/classes/Bard#^inspire-heroics|inspire heroics]] as a [[rangoric-srd/classes/Bard|bard]] of your sorcerer level by sacrificing a spell slot as a swift or move action. The effect lasts a number of rounds equal to the sacrificed spell's level; this duration is doubled for human recipients.

**Immortal Legend (Ex)**: At 20th level, you cease aging; no longer need to eat, drink, or sleep; and gain immunity to death effects and [[rangoric-srd/rules/Special Abilities and Conditions#Energy Drain and Negative Levels|energy drain]].
