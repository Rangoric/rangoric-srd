---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: lore-spirit
    name: "Lore Spirit"
    tags: [option-type/spirit]
    decks:
      - id: lore-spirit-features
        name: "Spirit Features"
        cards: [lore-spirit-monstrous-insight, lore-spirit-animal]
  - id: lore-spirit-monstrous-insight
    name: "Monstrous Insight"
  - id: lore-spirit-animal
    name: "Spirit Animal (Lore)"
  - id: lore-spirit-automatic-writing
    name: "Automatic Writing"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: lore-spirit
          wandering: lore-wandering-spirit
        minimum: 1
  - id: lore-spirit-perfect-knowledge
    name: "Perfect Knowledge"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: lore-spirit
          wandering: lore-wandering-spirit
        minimum: 1
  - id: lore-spirit-manifestation
    name: "Manifestation (Lore)"
    short-name: "Lore"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        count: 1
    on: Knowledge Take 20 Where Not Allowed
    type: base
    magnitude: 1
  - id: lore-wandering-spirit
    name: "Lore Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: lore-spirit
        maximum: 0
    decks:
      - id: lore-wandering-spirit-features
        name: "Spirit Ability"
        cards: [lore-spirit-monstrous-insight]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Lore Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the lore spirit appears far wiser and more knowing than her age would suggest. Though she can seem unassuming, her eyes give the impression she is peering deep into all she looks at, seeing the secrets of the essential merely by concentrating.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Identify|identify]]_ (1st), _[[rangoric-srd/spells/Tongues|tongues]]_ (2nd), _[[rangoric-srd/spells/Locate Object|locate object]]_ (3rd), _[[rangoric-srd/spells/Legend Lore|legend lore]]_ (4th), _[[rangoric-srd/spells/Contact Other Plane|contact other plane]]_ (5th), _[[rangoric-srd/spells/Owl’s Wisdom, Mass|mass owl's wisdom]]_ (6th), _[[rangoric-srd/spells/Vision|vision]]_ (7th), _[[rangoric-srd/spells/Moment of Prescience|moment of prescience]]_ (8th), _[[rangoric-srd/spells/Time Stop|time stop]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Arcane Enlightenment (Hex)|arcane enlightenment]], [[rangoric-srd/class-options/hexes/Benefit of Wisdom (Hex)|benefit of wisdom]], [[rangoric-srd/class-options/hexes/Brain Drain (Hex)|brain drain]], [[rangoric-srd/class-options/hexes/Confusion Curse (Hex)|confusion curse]], [[rangoric-srd/class-options/hexes/Share Knowledge (Hex)|share knowledge]].

**Spirit Animal**: The shaman's spirit animal appears to be quiet and unassuming. It gains a +2 bonus on Initiative checks and a +4 bonus on Stealth checks.

## Spirit Ability

A shaman who chooses the lore spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Monstrous Insight (Su)**: The shaman can identify creatures and gain insight into their strengths and weaknesses. As a standard action, the shaman can attempt a [[rangoric-srd/skills/Knowledge|Knowledge]] skill check to identify a creature and its abilities (using the appropriate skill for the monster's type; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]]) with an insight bonus equal to her shaman level. Whether or not the check is successful, she also gains a +2 insight bonus for 1 minute on attack rolls made against that creature and a +2 insight bonus to her AC against attacks made by that creature. These bonuses last for 1 minute. The shaman can use this ability a number of times per day equal to 3 + her Charisma modifier.

## Greater Spirit Ability

A shaman who chooses the lore spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Automatic Writing (Su)**: Once per day, the shaman can spend 10 minutes in uninterrupted meditation to tap into greater understanding. During this period, her hands produce mysterious writings pertaining to the future. This writing takes the form of _[[rangoric-srd/spells/Divination|divination]]_ with 90% effectiveness. The shaman can use this ability an additional time per day at 12th, 16th, and 20th levels.

## True Spirit Ability

A shaman who chooses the lore spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Perfect Knowledge (Ex)**: The shaman gains the benefit of the _[[rangoric-srd/spells/Tongues|tongues]]_ spell permanently. She also gains a +10 competence bonus on all [[rangoric-srd/skills/Knowledge|Knowledge skill]] and [[rangoric-srd/skills/Linguistics|Linguistics]] checks.

## Manifestation

Upon reaching 20th level, the shaman becomes an unending font of knowledge and lore. She can take 20 on all [[rangoric-srd/skills/Knowledge|Knowledge]] skill checks, including those she isn't trained in. Her understanding of the fundamental underpinnings of reality has also become so advanced that she can cast _[[rangoric-srd/spells/Wish|wish]]_ once per day. This doesn't require a material component, but the _[[rangoric-srd/spells/Wish|wish]]_ cannot be used to grant ability score bonuses or replicate spells with expensive material components.
