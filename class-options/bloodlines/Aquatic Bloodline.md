---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: aquatic-bloodline
    name: "Aquatic Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: aquatic-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics]
      - id: aquatic-bloodline-features
        name: "Bloodline Features"
        cards: [aquatic-bloodline-arcana, aquatic-bloodline-dehydrating-touch]
      - id: aquatic-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/aquatic
            value: query-sorcerer-bloodline-feats
  - id: aquatic-bloodline-arcana
    name: "Aquatic Bloodline Arcana"
  - id: aquatic-bloodline-dehydrating-touch
    name: "Dehydrating Touch"
    tags: [sorcerer-bloodline-power/1]
  - id: aquatic-bloodline-aquatic-adaptation
    name: "Aquatic Adaptation"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aquatic-bloodline
        count: 1
  - id: aquatic-bloodline-aquatic-telepathy
    name: "Aquatic Telepathy"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aquatic-bloodline
        count: 1
  - id: aquatic-bloodline-raise-the-deep
    name: "Raise the Deep"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aquatic-bloodline
        count: 1
  - id: aquatic-bloodline-deep-one
    name: "Deep One"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aquatic-bloodline
        count: 1
---

# Aquatic Bloodline

Your family traces its heritage back to the ocean depths, whether scions of undersea empires left in the wake of nomadic sea-tribes, or the spawn of creeping ichthyic infiltrators into remote seaside villages. The song of the sea hums in your blood, calling the waves and all those within to your command.

**Class Skill**: [[rangoric-srd/skills/Athletics|Athletics]].

**Bonus Spells**: \*hydraulic push\** (3rd), *slipstream\** (5th), *aqueous orb\** (7th), *geyser\*_ (9th), _[[rangoric-srd/spells/Control Water|control water]]_ (11th), _[[rangoric-srd/spells/Beast Shape IV|beast shape IV]]_ (13th), _[[rangoric-srd/spells/Summon Monster VII|summon monster VII]]* (15th), *seamantle\** (17th), *world wave\*\* (19th).

**Bonus Feats**: [[rangoric-srd/feats/Brew Potion|Brew Potion]], [[rangoric-srd/feats/Defensive Combat Training|Defensive Combat Training]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Athletics), [[rangoric-srd/feats/Toughness|Toughness]].

**Bloodline Arcana**: Whenever you cast a spell of the water type, your effective caster level is increased by one, and summoned creatures with a swim speed or the aquatic or water type gain a +1 morale bonus on attack and damage rolls.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Seaborn (Mutated Bloodline)|seaborn mutated bloodline]].

## Bloodline Powers

Your seaborn magical talents awaken changes in you, both mystical and physical, as you develop your powers.

**Dehydrating Touch (Sp)**: Starting at 1st level, you can make a melee touch attack as a standard action that inflicts 1d6 points of nonlethal damage + 1 for every two sorcerer levels you possess and sickens the target for 1 round. Oozes, plants, and creatures with the aquatic or water subtypes suffer lethal damage instead. You can use this ability a number of times per day equal to 3 + your Charisma modifier.

**Aquatic Adaptation (Ex)**: At 3rd level, you gain a swim speed of 30 feet. At 9th level, you gain the amphibious special quality and develop a fat layer that grants a +1 natural armor bonus and resist cold 5. When immersed in water, you gain blindsense 30 feet. At 15th level, you gain a swim speed of 60 feet and blindsense of 60 feet in water.

**Aquatic Telepathy (Su)**: At 9th level, you gain telepathy (100 feet) and can communicate with creatures with a swim speed or the aquatic or water types regardless of intelligence. You may cast _[[rangoric-srd/spells/Suggestion|suggestion]]_ on such creatures a number of times per day equal to your Charisma modifier. This ability is telepathic and does not require audible or visual components. At 15th level, once per day you can telepathically call and request a service from an aquatic, water, or swimming creature as if using _[[rangoric-srd/spells/Demand|demand]]_ or _greater planar ally_.

**Raise the Deep (Sp)**: At 15th level, you raise water as per _[[rangoric-srd/spells/Control Water|control water]]_, but no water need be present. This created water is stationary and does not flow out of the area where you create it; it lasts 1 round per sorcerer level and then disappears. At 20th level, the dimensions of the effect are doubled. You may use this ability once per day.

**Deep One (Ex)**: At 20th level, you gain blindsense 60 feet and your body is covered with fine, slippery scales granting DR 10/piercing, resist cold 20, and continuous _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_. Underwater, you gain evasion and blindsight 120 feet, and you are immune to pressure damage from deep water.
