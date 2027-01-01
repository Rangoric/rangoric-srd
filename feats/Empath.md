---
srd-type: "feat"
section: "Feats"
prerequisites: "Psychic Sensitivity or ability to cast psychic spells, Perception 1 rank or Sense Motive 1 rank."
status: draft
pi-review: 2026-11-17
kind: "Feat"
summary: "You can use either Perception or Sense Motive when reading an emotion aura with the read aura occult skill unlock."
cssclasses: [srd-card, srd-feat]
cards:
  - id: empath
    name: "Empath"
    tags: [feat, unique]
    prerequisites:
      - query: query-psychic-sensitivity-or-psychic-spells
        minimum: 1
        as-of: levels
      - query: query-empath-ranks
        minimum: 1
        as-of: levels
  - id: query-empath-ranks # 1 with 1 rank in Perception or in Sense Motive
    name: "Empath Ranks"
    tags: [query]
    steps:
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Perception
          ranks: 1
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Sense Motive
          ranks: 1
      - at-most: 1
---

# Empath

_Feat_

- **Prerequisites** [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] or the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]], [[rangoric-srd/skills/Perception|Perception]] 1 rank or [[rangoric-srd/skills/Sense Motive|Sense Motive]] 1 rank

You have learned how to psychically sense an individual’s mood or altered mental state.

**Benefit**: You can use either Perception or Sense Motive when reading an [[rangoric-srd/rules/Auras#Emotion Aura|emotion aura]] with the [[rangoric-srd/skills/Perception#Read Aura|read aura]] occult skill unlock. Reading a creature’s emotion aura takes you only a full action instead of 10 minutes, and if you succeed at your check, you also determine whether that creature is currently affected by a fear or mind-affecting effect and the relative strength of that effect (minor, moderate, strong, as defined in _[[rangoric-srd/spells/Detect Magic|detect magic]]_). You don’t learn the source of the effect or the actual effect.

You can also use the read aura occult skill unlock to read emotion auras more than once per day by opening your innate mental defenses. For 1 minute after you use this feat, you take a –4 penalty on defenses against fear and mind-affecting effects (regardless of whether you succeeded at the check). During this time, you’re also unable to attempt to read emotion auras. Using this feat doesn’t use up your one daily use of the read aura unlock, which you can still use either to read another type of aura or to read an emotion aura without taking the penalty associated with this feat.
