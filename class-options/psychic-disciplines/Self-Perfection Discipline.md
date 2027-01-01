---
srd-type: "class-option"
section: "Class Options"
option-type: "psychic-discipline"
class: ["Psychic"]
phrenic-pool-ability: "Wisdom"
tags: [option-type/psychic-discipline]
status: draft
pi-review: 2026-11-17
cards:
  - id: self-perfection-discipline
    name: "Self-Perfection Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: self-perfection-discipline-powers
        name: "Discipline Powers"
        cards: [self-perfection-discipline-ac-bonus, self-perfection-discipline-physical-push]
      - id: self-perfection-discipline-power-bodily-purge
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/bodily-purge
            value: query-psychic-discipline-power-5
      - id: self-perfection-discipline-power-pure-body
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/pure-body
            value: query-psychic-discipline-power-13
  - id: self-perfection-discipline-ac-bonus
    name: "AC Bonus"
    tags: [psychic-discipline-power]
  - id: self-perfection-discipline-physical-push
    name: "Physical Push"
    tags: [psychic-discipline-power]
  - id: self-perfection-discipline-bodily-purge
    name: "Bodily Purge"
    tags: [psychic-discipline-power, psychic-discipline-power/bodily-purge]
  - id: self-perfection-discipline-pure-body
    name: "Pure Body"
    tags: [psychic-discipline-power, psychic-discipline-power/pure-body]
    on: Poison Immunity
    type: base
    magnitude: 1
---

# Self-Perfection Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

You take a holistic view of psychic power, believing that you must hone both your mental and physical attributes to remain in balance. The focus you find while exercising, fasting, and otherwise tending to your body broadens your psychic powers.

**Phrenic Pool Ability**: Wisdom.

**Bonus Spells**: _[[rangoric-srd/spells/Expeditious Retreat|expeditious retreat]]_ (1st), _[[rangoric-srd/spells/Bear’s Endurance|bear’s endurance]]_ (4th), _[[rangoric-srd/spells/Haste|haste]]_ (6th), _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_ (8th), _[[rangoric-srd/spells/Echolocation|echolocation]]_ (10th), _[[rangoric-srd/spells/Transformation|transformation]]_ (12th), _[[rangoric-srd/spells/Ethereal Jaunt|ethereal jaunt]]_ (14th), _[[rangoric-srd/spells/Iron Body|iron body]]_ (16th), _[[rangoric-srd/spells/Akashic Form|akashic form]]_ (18th).

## Discipline Powers

Your powers alter your body through your force of will.

**AC Bonus (Ex)**: When unarmored and unencumbered, you add your Wisdom bonus (if any) to your AC and CMD. The bonus to AC applies even against touch attacks or when you’re flat-footed. You lose these bonuses when you’re immobilized or helpless, when you wear any armor, when you carry a shield, or when you carry a medium or heavy load.

**Physical Push (Su)**: By channeling your psychic energy, you can make your body capable of greater physical feats. When you attempt a Strength-, Dexterity-, or Constitution-based ability check or skill check, you can gain a bonus on the check equal to your Wisdom bonus. You can use this ability a number of times per day equal to your Wisdom modifier. Using this ability is part of the action used to attempt the skill check (if any). If you succeed at the check, you regain 1 point in your phrenic pool.

**Bodily Purge (Su)**: You can heal your own wounds and maladies with the power of thought alone. At 5th level, you gain access to a daily pool of healing energy. This pool starts with 3 d8 dice per day, and gains 1 additional d8 for every 2 psychic levels you possess beyond 5th. As a standard action, you can use up any number of these dice to regain a number of hit points equal to the result of rolling that many d8s. For example, at 5th level you could regain 3d8 hit points all at once, 1d8 hit points three separate times, or 1d8 hit points once and 2d8 hit points at a different time.

In addition, you can expend 2 dice from this pool to instead gain the benefit of _[[rangoric-srd/spells/Restoration, Lesser|lesser restoration]]_ (affecting yourself only). At 7th level, you can expend 3 dice from this pool to instead gain the benefit of _[[rangoric-srd/spells/Neutralize Poison|neutralize poison]]_, _[[rangoric-srd/spells/Remove Disease|remove disease]]_, or _[[rangoric-srd/spells/Restoration|restoration]]_ (affecting yourself only). To use _restoration_ to dispel a permanent negative level, you must expend 4 dice from this pool instead of 3. Use your psychic level as your caster level for these effects.

**Pure Body (Ex)**: At 13th level, you gain immunity to diseases and poisons.
