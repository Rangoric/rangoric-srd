---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: rakshasa-bloodline
    name: "Rakshasa Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: rakshasa-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-imitation]
      - id: rakshasa-bloodline-features
        name: "Bloodline Features"
        cards: [rakshasa-bloodline-arcana, rakshasa-bloodline-silver-tongue]
      - id: rakshasa-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/rakshasa
            value: query-sorcerer-bloodline-feats
  - id: rakshasa-bloodline-arcana
    name: "Rakshasa Bloodline Arcana"
  - id: rakshasa-bloodline-silver-tongue
    name: "Silver Tongue"
    tags: [sorcerer-bloodline-power/1]
  - id: rakshasa-bloodline-mind-reader
    name: "Mind Reader"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rakshasa-bloodline
        count: 1
  - id: rakshasa-bloodline-hide-aura
    name: "Hide Aura"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rakshasa-bloodline
        count: 1
  - id: rakshasa-bloodline-alter-self
    name: "Alter Self"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rakshasa-bloodline
        count: 1
  - id: rakshasa-bloodline-outsider
    name: "Outsider"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: rakshasa-bloodline
        count: 1
---

# Rakshasa Bloodline

At some point in your family's history, one of your ancestors was tainted by the influence of a rakshasa. Though most of your family seem entirely normal, you have always felt your own skin is a prison from which magic allows you to escape. Your birthright is a secret you may be forced to keep from societies that would never deal with you if your heritage were known.

**Class Skill**: [[rangoric-srd/skills/Imitation|Imitation]].

**Bonus Spells**: _[[rangoric-srd/spells/Charm Person|charm person]]_ (3rd), _[[rangoric-srd/spells/Invisibility|invisibility]]_ (5th), _[[rangoric-srd/spells/Suggestion|suggestion]]_ (7th), _[[rangoric-srd/spells/Detect Scrying|detect scrying]]_ (9th), _[[rangoric-srd/spells/Prying Eyes|prying eyes]]_ (11th), _mass suggestion_ (13th), _greater polymorph_ (15th), _[[rangoric-srd/spells/Mind Blank|mind blank]]_ (17th), _[[rangoric-srd/spells/Dominate Monster|dominate monster]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Arcane Armor Mastery|Arcane Armor Mastery]], [[rangoric-srd/feats/Arcane Armor Training|Arcane Armor Training]], [[rangoric-srd/feats/Detect Expertise|Detect Expertise]], [[rangoric-srd/feats/Empower Spell|Empower Spell]], [[rangoric-srd/feats/Armor Proficiency (Light)|Armor Proficiency (Light)]], [[rangoric-srd/feats/Martial Weapon Proficiency|Martial Weapon Proficiency]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Imitation or Stealth).

**Bloodline Arcana**: Add half your sorcerer level to the DC of the [[rangoric-srd/skills/Mysticism|Mysticism]] checks others make to identify spells you cast. If their checks fail by 5 or more, they mistakenly believe you are casting an entirely different spell (selected by you when you begin casting).

## Bloodline Powers

You can call upon the nearly divine power of your rakshasa ancestors, giving you the power to convincingly deceive your enemies.

**Silver Tongue (Su)**: At 1st level, you can draw upon your outsider heritage to spin amazingly convincing lies. Activating this ability is a swift action. You gain a +5 bonus on one Deception check made to convince another of the truth of your words (similar to using _[[rangoric-srd/spells/Glibness|glibness]]_). If a magical effect is used against you that would detect your lies or force you to speak the truth, the user of the effect must succeed on a caster level check (DC 10 + your sorcerer level) to succeed. Failure means the effect does not detect your lies or force you to speak only the truth. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Mind Reader (Sp)**: At 3rd level, you can read minds as a spell-like ability. This ability acts like _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_, except it lasts only 1 round, you use it on a single target as a standard action, and if it hits the target’s Will, you gain information as if you had concentrated on it for 3 rounds. You may use this ability once per day at 3rd level and one additional time per day for every four sorcerer levels you possess beyond 3rd, up to five times per day at 20th level.

**Hide Aura (Sp)**: At 9th level, you can conceal yourself from prying magic. This ability acts like a constant _[[rangoric-srd/spells/Nondetection|nondetection]]_ spell cast upon yourself. You can end or restore this protection as a move action.

**Alter Self (Sp)**: At 15th level, you can change your shape into that of any humanoid at will. This ability acts like _[[rangoric-srd/spells/Alter Self|alter self]]_, except you may remain in a chosen form as long as you want.

**Outsider (Su)**: At 20th level, your natural form becomes an animal-headed humanoid, like a true rakshasa. This does not affect your ability to speak or cast spells. You can use your _[[rangoric-srd/spells/Alter Self|alter self]]_ or other disguise and polymorph abilities to assume your original form or other forms when it suits you. You are forevermore treated as a native outsider rather than as a humanoid (or whatever your original type was) for the purpose of spells and other magical effects. Unlike other outsiders, you can still be brought back from the dead as if you were a member of your previous creature type. You gain DR 10/piercing.
