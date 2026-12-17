---
srd-type: "class-option"
section: "Class Options"
option-type: "psychic-discipline"
class: ["Psychic"]
phrenic-pool-ability: "Charisma"
tags: [option-type/psychic-discipline]
status: draft
pi-review: 2026-11-17
cards:
  - id: pain-discipline
    name: "Pain Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: pain-discipline-powers
        name: "Discipline Powers"
        cards: [pain-discipline-painful-reminder, pain-discipline-power-from-pain]
      - id: pain-discipline-power-live-on
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/live-on
            value: query-psychic-discipline-power-5
      - id: pain-discipline-power-agonizing-wound
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/agonizing-wound
            value: query-psychic-discipline-power-13
  - id: pain-discipline-painful-reminder
    name: "Painful Reminder"
    tags: [psychic-discipline-power]
  - id: pain-discipline-power-from-pain
    name: "Power from Pain"
    tags: [psychic-discipline-power]
  - id: pain-discipline-live-on
    name: "Live On"
    tags: [psychic-discipline-power, psychic-discipline-power/live-on]
  - id: pain-discipline-agonizing-wound
    name: "Agonizing Wound"
    tags: [psychic-discipline-power, psychic-discipline-power/agonizing-wound]
---

# Pain Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

Mental blocks prevent your immense inborn psychic energies from flowing freely. They are unleashed only when you suffer pain.

**Phrenic Pool Ability**: Charisma.

**Bonus Spells**: _[[rangoric-srd/spells/Persuasive Goad|persuasive goad]]_ (1st), _[[rangoric-srd/spells/Pain Strike|pain strike]]_ (4th), _[[rangoric-srd/spells/Vampiric Touch|vampiric touch]]_ (6th), _[[rangoric-srd/spells/Pain Strike, Mass|mass pain strike]]_ (8th), _[[rangoric-srd/spells/Synapse Overload|synapse overload]]_ (10th), _[[rangoric-srd/spells/Inflict Pain, Mass|mass inflict pain]]_ (12th), _[[rangoric-srd/spells/Waves of Exhaustion|waves of exhaustion]]_ (14th), _[[rangoric-srd/spells/Horrid Wilting|horrid wilting]]_ (16th), _[[rangoric-srd/spells/Suffocation, Mass|mass suffocation]]_ (18th).

## Discipline Powers

Your powers allow you to cause and endure pain.

**Painful Reminder (Su)**: As a swift action, you can cause an enemy to take 1d6 points of nonlethal damage if you dealt damage to that enemy with a spell since the start of your previous turn. You can use this ability a number of times per day equal to 3 + your Charisma modifier. This damage increases to 2d6 at 8th level and to 3d6 at 15th level.

**Power from Pain (Su)**: If your painful reminder deals at least 5 points of damage, you regain 1 point in your phrenic pool. The maximum number of points you can regain in this way per day is equal to your Wisdom modifier.

**Live On (Sp)**: At 5th level, you can use [[rangoric-srd/classes/Paladin#^paladin-lay-on-hands|lay on hands]] as though you were a paladin of 3 levels lower than your psychic level. You also gain access to [[rangoric-srd/class-options/mercies/Mercies|mercies]] as though you were a paladin of 3 levels lower than your psychic level. You can target only yourself with lay on hands or mercies gained from this discipline. This stacks with lay on hands abilities gained from other sources.

**Agonizing Wound (Su)**: At 13th level, whenever you cast a spell that deals damage to a creature, you can also make that creature [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]] or [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]] (your choice) for a number of rounds equal to your Charisma modifier. If you expend two uses of this ability, you can instead have the creature become [[rangoric-srd/rules/Special Abilities and Conditions#^dazed|dazed]], [[rangoric-srd/rules/Special Abilities and Conditions#^nauseated|nauseated]], or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]] for 1 round. It attacks the creature’s Will, and a miss negates this effect. You can use this ability a number of times per day equal to 3 + your Charisma modifier. This is a mind-affecting pain effect.
