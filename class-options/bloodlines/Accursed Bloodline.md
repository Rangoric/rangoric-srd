---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: accursed-bloodline
    name: "Accursed Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: accursed-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-perception]
      - id: accursed-bloodline-features
        name: "Bloodline Features"
        cards: [accursed-bloodline-arcana, accursed-bloodline-horrific-visage]
      - id: accursed-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/accursed
            value: query-sorcerer-bloodline-feats
  - id: accursed-bloodline-arcana
    name: "Accursed Bloodline Arcana"
  - id: accursed-bloodline-horrific-visage
    name: "Horrific Visage"
    tags: [sorcerer-bloodline-power/1]
  - id: accursed-bloodline-wretched-endurance
    name: "Wretched Endurance"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: accursed-bloodline
        count: 1
  - id: accursed-bloodline-dread-gaze
    name: "Dread Gaze"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: accursed-bloodline
        count: 1
  - id: accursed-bloodline-dream-walking
    name: "Dream Walking"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: accursed-bloodline
        count: 1
  - id: accursed-bloodline-fearsome-survival
    name: "Fearsome Survival"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: accursed-bloodline
        count: 1
---

# Accursed Bloodline

Misfortune, pestilence, and nightmares follow your family like vermin drawn to carrion. Somewhere in your family history, a hag's foul influence entered your bloodline. You may actually be related to the hag, or you may still be suffering the effects of a curse that a hag laid upon your kin in generations past. Now the hag's powers are part of your heritage.

**Class Skill**: [[rangoric-srd/skills/Perception|Perception]].

**Bonus Spells**: _[[rangoric-srd/spells/Ray of Enfeeblement|ray of enfeeblement]]_ (3rd), _[[rangoric-srd/spells/Touch of Idiocy|touch of idiocy]]_ (5th), _[[rangoric-srd/spells/Ray of Exhaustion|ray of exhaustion]]_ (7th), _[[rangoric-srd/spells/Bestow Curse|bestow curse]]_ (9th), _[[rangoric-srd/spells/Feeblemind|feeblemind]]_ (11th), _[[rangoric-srd/spells/Eyebite|eyebite]]_ (13th), _[[rangoric-srd/spells/Insanity (Spell)|insanity]]_ (15th), _[[rangoric-srd/spells/Dimensional Lock|dimensional lock]]_ (17th), _[[rangoric-srd/spells/Energy Drain|energy drain]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Defensive Combat Training|Defensive Combat Training]], [[rangoric-srd/feats/Endurance|Endurance]], [[rangoric-srd/feats/Great Fortitude|Great Fortitude]], [[rangoric-srd/feats/Mounted Combat|Mounted Combat]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Perception), [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Imitation or Perception).

**Bloodline Arcana**: You count as a hag for the purpose of joining a hag's coven. The coven must contain at least one hag. In addition, whenever you are within 30 feet of another sorcerer with this bloodline or a witch with the coven hex, you can use the aid another action to grant a +1 bonus to the other spellcaster's caster level for 1 round.

## Bloodline Powers

The source of your power isn't pretty, but it does allow you to emulate the preternatural ugliness and toughness of a hag—though doing so won't help you make friends.

**Horrific Visage (Su)**: At 1st level, you can draw upon your hag ancestor to cause one target to perceive you as having a horrifying appearance. As a standard action, you can attack the Will of one target within 30 feet at 1/2 your sorcerer level + your Charisma modifier, and on a hit it is shaken for 1 round for every 2 sorcerer levels you possess (minimum 1 round). This is a mind-affecting, fear-based ability. This fear does not stack with other fear effects. You may use this ability a number of times per day equal to 3 + your Charisma modifier.

**Wretched Endurance (Ex)**: At 3rd level, you gain a +2 bonus on all defenses against charm, cold, fear, fire, and sleep effects. And 9th level, these bonuses increase to +4.

**Dread Gaze (Su)**: At 9th level, you gain a form of the green hag's evil eye power. As a standard action, you may fix your gaze on any one creature within 60 feet. It attacks the target’s Will at 1/2 your sorcerer level + your Charisma modifier, and on a hit the target is staggered for 1 round for every 2 sorcerer levels you possess. You may use this ability once per day at 9th level. At 17th level, you can use this ability twice per day. At 20th level, you may use this ability three times per day.

**Dream Walking (Sp)**: At 15th level, you can enter the ethereal plane. This functions like _[[rangoric-srd/spells/Ethereal Jaunt|ethereal jaunt]]_, but with a duration of 1 minute for every 2 sorcerer levels you possess. Once during this trip, you may cast _[[rangoric-srd/spells/Nightmare (Spell)|nightmare]]_ as a spell-like ability on a creature you see on the Material Plane. (This is an exception to the normal rule that ethereal creatures cannot affect targets on the Material Plane).

**Fearsome Survival (Su)**: At 20th level, your hag-blood gives you considerable resilience. You gain DR 10/cold iron, and gain SR equal to 6 + your sorcerer level.
