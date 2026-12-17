---
srd-type: "class-option"
section: "Class Options"
option-type: "spirit"
class: ["Shaman"]
tags: [option-type/spirit]
status: draft
pi-review: 2026-11-08
cards:
  - id: nature-spirit
    name: "Nature Spirit"
    tags: [option-type/spirit]
    decks:
      - id: nature-spirit-features
        name: "Spirit Features"
        cards: [nature-spirit-storm-burst, nature-spirit-animal]
  - id: nature-spirit-storm-burst
    name: "Storm Burst"
  - id: nature-spirit-animal
    name: "Spirit Animal (Nature)"
  - id: nature-spirit-spirit-of-nature
    name: "Spirit of Nature"
    tags: [shaman-spirit-power/greater, unique]
    prerequisites:
      - query: query-shaman-spirit-greater-bond
        query-params:
          spirit: nature-spirit
          wandering: nature-wandering-spirit
        minimum: 1
  - id: nature-spirit-companion-animal
    name: "Companion Animal"
    tags: [shaman-spirit-power/true, unique]
    prerequisites:
      - query: query-shaman-spirit-true-bond
        query-params:
          spirit: nature-spirit
          wandering: nature-wandering-spirit
        minimum: 1
    effects:
      - on: Animal Companion Link
        type: base
        magnitude: 1
  - id: nature-spirit-manifestation
    name: "Manifestation (Nature)"
    tags: [shaman-spirit-power/manifestation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-spirit
        count: 1
  - id: nature-wandering-spirit
    name: "Nature Spirit (Wandering)"
    tags: [shaman-wandering-spirit]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: nature-spirit
        maximum: 0
    decks:
      - id: nature-wandering-spirit-features
        name: "Spirit Ability"
        cards: [nature-spirit-storm-burst]
      - shaman-wandering-spirit-greater
      - shaman-wandering-spirit-true
---

# Nature Spirit

_A [[rangoric-srd/classes/Shaman#^shaman-spirit|shaman spirit]]._

A shaman who selects the nature spirit takes on an appearance that reflects the aspect of the natural world she has the closest connection to. A nature shaman from the forest has a green tinge to her skin and hair, with eyes of sparkling emerald and the scent of green leaves and flowers about her. A nature shaman from the tundra is typically alabaster pale, with platinum hair and crystal blue eyes, and her skin always seems strangely cold.

**Spirit Magic Spells**: _[[rangoric-srd/spells/Charm Animal|charm animal]]_ (1st), _[[rangoric-srd/spells/Barkskin|barkskin]]_ (2nd), _[[rangoric-srd/spells/Speak with Plants|speak with plants]]_ (3rd), _[[rangoric-srd/spells/Grove of Respite|grove of respite]]_ (4th), _[[rangoric-srd/spells/Awaken|awaken]]_ (5th), _[[rangoric-srd/spells/Stone Tell|stone tell]]_ (6th), _[[rangoric-srd/spells/Creeping Doom|creeping doom]]_ (7th), _[[rangoric-srd/spells/Animal Shapes|animal shapes]]_ (8th), _[[rangoric-srd/spells/World Wave|world wave]]_ (9th).

**Hexes**: [[rangoric-srd/class-options/hexes/Entangling Curse (Hex)|entangling curse]], [[rangoric-srd/class-options/hexes/Erosion Curse (Hex)|erosion curse]], [[rangoric-srd/class-options/hexes/Friend to Animals (Hex)|friend to animals]], [[rangoric-srd/class-options/hexes/Speak with Animals (Hex)|speak with animals]], [[rangoric-srd/class-options/hexes/Stormwalker (Hex)|stormwalker]].

**Spirit Animal**: The shaman's spirit animal looks feral, and appears to be in peak physical form. The animal can move through any sort of undergrowth or natural difficult terrain at its normal speed without taking damage or suffering any other impairment. If the animal has a fly speed, it can ignore the penalty on [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks to fly in winds up to windstorm strength (see [[rangoric-srd/rules/Wilderness, Weather, and Environment#Winds|winds]]).

## Spirit Ability

A shaman who chooses the nature spirit as her [[rangoric-srd/classes/Shaman#^shaman-spirit|spirit]] or [[rangoric-srd/classes/Shaman#^shaman-wandering-spirit|wandering spirit]] gains the following ability.

**Storm Burst (Su)**: As a standard action, the shaman causes a small storm of swirling wind and rain to form around one creature within 30 feet. This storm causes the target to treat all foes as if they had concealment, suffering a 20% miss chance for 1 round plus 1 round for every 4 shaman levels she possesses. The shaman can use this ability a number of times per day equal to 3 + her Charisma modifier. At 11th level, any weapon she wields is treated as a _[[rangoric-srd/magic-items/weapon-abilities/Thundering|thundering]]_ weapon.

## Greater Spirit Ability

A shaman who chooses the nature spirit as her spirit or wandering spirit gains the following ability upon having access to the greater version of that spirit.

**Spirit of Nature (Su)**: Whenever the shaman is reduced to below 0 hit points, she automatically stabilizes and gains fast healing 1 for 1d4 rounds. At 15th level, this increases to fast healing 3.

## True Spirit Ability

A shaman who chooses the nature spirit as her spirit or wandering spirit gains the following ability upon having access to the true version of that spirit.

**Companion Animal (Su)**: The shaman's spirit animal takes the form of an [[rangoric-srd/classes/Druid#^druid-animal-companion|animal companion]] of her choice, using her shaman level as her effective druid level. The animal retains all the special abilities and the Intelligence score of the spirit animal, but also has the statistics and abilities of an animal companion. If the animal is dismissed, is lost, or dies, it can be replaced in the same way as a normal spirit animal.

## Manifestation

Upon reaching 20th level, the shaman becomes a spirit of nature. Once per day, she can surround herself with an organic cocoon of silk as a full action. While enclosed in the cocoon, she's considered helpless. Eight hours later, she emerges, having changed her type to plant, animal, or humanoid, and having gained superficial physical characteristics of the chosen type as appropriate. She must choose a type that is different from her current type. This effect change doesn't alter her Hit Dice, hit points, defenses, skill ranks, class skills, or proficiencies. The effect is permanent, until the shaman chooses to transform again. Each time the transformation is made, the shaman is cleansed of all poisons or diseases, restored to full hit points, and healed of all ability damage.
