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
  - id: dream-discipline
    name: "Dream Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: dream-discipline-powers
        name: "Discipline Powers"
        cards: [dream-discipline-dream-leech, dream-discipline-oneiromancy]
      - id: dream-discipline-power-mind-heist
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/mind-heist
            value: query-psychic-discipline-power-5
      - id: dream-discipline-power-waking-dream
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/waking-dream
            value: query-psychic-discipline-power-13
  - id: dream-discipline-dream-leech
    name: "Dream Leech"
    tags: [psychic-discipline-power]
  - id: dream-discipline-oneiromancy
    name: "Oneiromancy"
    tags: [psychic-discipline-power]
  - id: dream-discipline-mind-heist
    name: "Mind Heist"
    tags: [psychic-discipline-power, psychic-discipline-power/mind-heist]
  - id: dream-discipline-waking-dream
    name: "Waking Dream"
    tags: [psychic-discipline-power, psychic-discipline-power/waking-dream]
---

# Dream Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

You discover deeper and more powerful corners of your mind through journeys you make in your dreams. Your consciousness expands outward into other dreaming minds, allowing you to explore the psychic landscapes of unconsciousness or regions of nightmare and horror.

**Phrenic Pool Ability**: Charisma.

**Bonus Spells**: _[[rangoric-srd/spells/Sleep|sleep]]_ (1st), _[[rangoric-srd/spells/Oneiric Horror|oneiric horror]]_ (4th), _[[rangoric-srd/spells/Deep Slumber|deep slumber]]_ (6th), _[[rangoric-srd/spells/Sleepwalk|sleepwalk]]_ (8th), _[[rangoric-srd/spells/Nightmare (Spell)|nightmare]]_ (10th), _[[rangoric-srd/spells/Cloak of Dreams|cloak of dreams]]_ (12th), _[[rangoric-srd/spells/Ethereal Jaunt|ethereal jaunt]]_ (14th), _[[rangoric-srd/spells/Dream Voyage|dream voyage]]_ (16th), _[[rangoric-srd/spells/Microcosm (Spell)|microcosm]]_ (18th).

## Discipline Powers

Your mind can powerfully influence dreaming consciousnesses.

**Dream Leech (Su)**: While adjacent to a sleeping or unconscious creature, you can take a swift action to siphon that creature’s dreams, thereby learning new things about your own mind. It attacks the creature’s Will, and a miss negates this effect; such creatures are never considered willing. Creatures that don’t dream are immune to this effect. On a hit, you gain a +4 bonus on your next [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Persuasion|Persuasion]], or [[rangoric-srd/skills/Intimidation|Intimidation]] check against the subject within the next 24 hours, and you regain 1 point in your phrenic pool. You can use this ability a number of times per day equal to your Charisma modifier, but no more than once per hour and no more than once per creature per day.

**Oneiromancy (Su)**: As a standard action, you can tamper with the minds of sleeping creatures. You plant a subconscious thought in a sleeping creature’s mind by attempting a [[rangoric-srd/skills/Persuasion|Persuasion]] or [[rangoric-srd/skills/Intimidation|Intimidation]] check to modify the sleeping creature’s attitude or request a service from it. If you succeed, when the creature wakes it behaves in the way you dictated with the normal restrictions for the Persuasion or Intimidation skill. The target of oneiromancy remains unaware of this manipulation, though if you fail your Persuasion check the subject might have its starting attitude toward you negatively impacted, as normal. You must be adjacent to the sleeping creature to use this ability. Alternatively, you can use this ability as part of the casting of _[[rangoric-srd/spells/Dream|dream]]_, _[[rangoric-srd/spells/Minor Dream|minor dream]]_, or _[[rangoric-srd/spells/Nightmare (Spell)|nightmare]]_. In this case, the oneiromancy effect takes place when the spell is cast. You can use this ability a number of times per day equal to 3 + your Charisma modifier. Creatures that don’t dream are immune to this effect.

**Mind Heist (Sp)**: At 5th level, you can delve into the subconscious mind of a sleeping target. You can cast _[[rangoric-srd/spells/Detect Thoughts|detect thoughts]]_ as a spell-like ability on any adjacent sleeping creature. Additionally, you can gain the benefit of _detect thoughts_ on a target of your _dream_, _minor dream_, or _nightmare_ spells as if you had studied the target for 3 rounds. If you cast _[[rangoric-srd/spells/Dream Scan|dream scan]]_, you know whether you received false information from the dream. Mind heist attacks the target’s Will, and a miss negates it. You can use this ability a number of times per day equal to your Charisma modifier.

**Waking Dream (Sp)**: At 13th level, as a standard action, you can take control of the body of a sleeping creature within 30 feet for 1 hour per level. This ability functions like _[[rangoric-srd/spells/Magic Jar|magic jar]]_, except that your soul travels directly into the sleeping target with no receptacle necessary and the target creature’s consciousness remains dreaming and unaware of its body’s actions. When waking dream ends or the host body is destroyed, you immediately wake up in your body regardless of the distance from the host body, provided your body hasn’t been destroyed. You can use this ability a number of times per day equal to your Charisma bonus. Creatures that don’t dream are immune to this effect.
