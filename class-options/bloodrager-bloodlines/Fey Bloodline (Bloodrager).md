---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-fey-bloodline
    name: "Fey Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-fey-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-fey-bloodline-confusing-critical]
      - id: bloodrager-fey-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/fey
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-fey-bloodline-confusing-critical
    name: "Confusing Critical"
    tags: [bloodrager-bloodline-power/1]
  - id: bloodrager-fey-bloodline-leaping-charger
    name: "Leaping Charger"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-fey-bloodline
        count: 1
  - id: bloodrager-fey-bloodline-blurring-movement
    name: "Blurring Movement"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-fey-bloodline
        count: 1
  - id: bloodrager-fey-bloodline-quickling-bloodrage
    name: "Quickling Bloodrage"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-fey-bloodline
        count: 1
  - id: bloodrager-fey-bloodline-one-with-nature
    name: "One with Nature"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-fey-bloodline
        count: 1
    scalars:
      - id: uses-spent
        max: query-bloodrager-fey-bloodline-one-with-nature-uses
  - id: query-bloodrager-fey-bloodline-one-with-nature-uses
    name: "One with Nature Uses"
    tags: [query]
    steps:
      - add: 3
  - id: bloodrager-fey-bloodline-fury-of-the-fey
    name: "Fury of the Fey"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-fey-bloodline
        count: 1
---

# Fey Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Fey Bloodline|sorcerer’s fey bloodline]] shares the name but not the powers._

One of your ancestors was fey, or the fey realm somehow intermixed with your bloodline. It affects your bloodrage in tricky and surprising ways.

**Bonus Feats**: [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Mobility|Mobility]], [[rangoric-srd/feats/Step Up|Step Up]], [[rangoric-srd/feats/Intimidating Prowess|Intimidating Prowess]].

**Bonus Spells**: _[[rangoric-srd/spells/Entangle|Entangle]]_ (7th), _[[rangoric-srd/spells/Hideous Laughter|hideous laughter]]_ (10th), _[[rangoric-srd/spells/Haste|haste]]_ (13th), _[[rangoric-srd/spells/Confusion|confusion]]_ (16th).

## Bloodline Powers

The power of the natural world saturates your being, and manifests itself when you bloodrage.

**Confusing Critical (Su)**: At 1st level, fey power courses through your attacks. Each time you confirm a critical hit, it attacks the target’s Will, and on a hit the target is [[rangoric-srd/rules/Special Abilities and Conditions#^confused|confused]] for 1 round. Its attack bonus is equal to 1/2 your bloodrager level + your Constitution modifier. This is a mind-affecting compulsion effect.

**Leaping Charger (Su)**: At 4th level, you are able to leap over overgrowth and similar impediments with ease while charging. When you charge, you ignore difficult terrain (but not other creatures). You can move through it at normal speed, and it does not impede your charge.

**Blurring Movement (Su)**: At 8th level, you become a blur of motion when you move. As long as you move at least 10 feet, you gain the effects of _[[rangoric-srd/spells/Blur|blur]]_ for 1 round.

**[[rangoric-srd/monsters/Quickling|Quickling]] Bloodrage (Sp)**: At 12th level, while bloodraging you’re treated as if you are under the effects of _[[rangoric-srd/spells/Haste|haste]]_.

**One with Nature (Su)**: At 16th level, creatures of the animal or plant types don’t attack you unless compelled to do so by magic or you attack them first. Three times per day, you can transport yourself from one tree to another tree, as _[[rangoric-srd/spells/Tree Stride|tree stride]]_ with half the transport range. Moving from one tree to another in this manner is a move action. You gain these abilities even while not bloodraging.

**Fury of the Fey (Su)**: At 20th level, when entering a bloodrage you can choose one type of creature (and subtype for humanoids or outsiders) that can be affected by the _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ weapon special ability. All of your melee attacks are considered to have _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_ against that type. This ability doesn’t stack with other forms of _[[rangoric-srd/magic-items/weapon-abilities/Bane (Weapon Special Ability)|bane]]_.
