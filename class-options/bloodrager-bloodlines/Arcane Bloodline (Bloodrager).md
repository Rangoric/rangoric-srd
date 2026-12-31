---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Bloodrager"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-09
cards:
  - id: bloodrager-arcane-bloodline
    name: "Arcane Bloodline (Bloodrager)"
    tags: [bloodrager-choice/bloodline]
    decks:
      - id: bloodrager-arcane-bloodline-features
        name: "Bloodline Features"
        cards: [bloodrager-arcane-bloodline-disruptive-bloodrage]
      - id: bloodrager-arcane-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: bloodrager-bonus/arcane
            value: query-bloodrager-bloodline-feats
  - id: bloodrager-arcane-bloodline-disruptive-bloodrage
    name: "Disruptive Bloodrage"
    tags: [bloodrager-bloodline-power/1]
    on: Defensive Casting DC # stacks with Disruptive's
    type: untyped
    magnitude: 2
    conditional-when-card: bloodrager-bloodraging
  - id: bloodrager-arcane-bloodline-arcane-bloodrage
    name: "Arcane Bloodrage"
    tags: [bloodrager-bloodline-power/4]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-arcane-bloodline
        count: 1
  - id: bloodrager-arcane-bloodline-greater-arcane-bloodrage
    name: "Greater Arcane Bloodrage"
    tags: [bloodrager-bloodline-power/8]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-arcane-bloodline
        count: 1
  - id: bloodrager-arcane-bloodline-casters-scourge
    name: "Caster’s Scourge"
    tags: [bloodrager-bloodline-power/12]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-arcane-bloodline
        count: 1
  - id: bloodrager-arcane-bloodline-true-arcane-bloodrage
    name: "True Arcane Bloodrage"
    tags: [bloodrager-bloodline-power/16]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-arcane-bloodline
        count: 1
  - id: bloodrager-arcane-bloodline-casters-bane
    name: "Caster’s Bane"
    tags: [bloodrager-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: bloodrager-arcane-bloodline
        count: 1
---

# Arcane Bloodline (Bloodrager)

_A [[rangoric-srd/classes/Bloodrager#^bloodrager-bloodline|bloodrager bloodline]]. The [[rangoric-srd/class-options/bloodlines/Arcane Bloodline|sorcerer’s arcane bloodline]] shares the name but not the powers._

While others of your kin may be powerful wizards and sorcerers, the eldritch nature of the blood coursing through your veins transforms you into a spell-breaking terror.

**Bonus Feats**: [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Disruptive|Disruptive]]\*, [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Power Attack|Power Attack]], [[rangoric-srd/feats/Quick Draw|Quick Draw]], [[rangoric-srd/feats/Spellbreaker|Spellbreaker]]\*. (Your bloodrager levels count as fighter levels for the purposes of qualifying for any feats marked with an asterisk \[\*\].) This stacks with any levels in fighter you have.

**Bonus Spells**: _[[rangoric-srd/spells/Magic Missile|Magic missile]]_ (7th), _[[rangoric-srd/spells/Invisibility|invisibility]]_ (10th), _[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_ (13th), _[[rangoric-srd/spells/Dimension Door|dimension door]]_ (16th).

## Bloodline Powers

When you bloodrage, arcane power transforms you into an arcane juggernaut who can cut down even the most careful caster.

**Disruptive Bloodrage (Su)**: At 1st level, the DC to cast spells defensively increases by 2 for enemies within your threatened area. This increase stacks with that granted by the Disruptive feat.

**Arcane Bloodrage (Sp)**: At 4th level, when entering a bloodrage you can choose one of the following spells and apply its effects to yourself: _[[rangoric-srd/spells/Blur|blur]]_, _[[rangoric-srd/spells/Protection from Arrows|protection from arrows]]_, _[[rangoric-srd/spells/Resist Energy|resist energy]]_ (choose one energy type), or _[[rangoric-srd/spells/Spider Climb|spider climb]]_. These effects last for as long as you continue bloodraging, regardless of the spell’s normal duration.

**Greater Arcane Bloodrage (Sp)**: At 8th level, when entering a bloodrage, you can choose to apply the effects of either _[[rangoric-srd/spells/Displacement|displacement]]_ or _[[rangoric-srd/spells/Haste|haste]]_ to yourself. This is in addition to arcane bloodrage, and otherwise works as that ability.

**Caster’s Scourge (Ex)**: At 12th level, you gain a number of extra attacks of opportunity equal to your Dexterity modifier (minimum 1). You can use these attacks of opportunity only against spellcasters in your threatened area who cast or attempt to cast defensively. The Spellbreaker feat, the caster’s bane bloodrage power (see below), or some similar effect is still required to make attacks of opportunity against spellcasters who are casting defensively. You have this ability constantly, even while not bloodraging.

**True Arcane Bloodrage (Sp)**: At 16th level, when entering a bloodrage you can choose one of the following spells and apply its effects to yourself: _[[rangoric-srd/spells/Beast Shape IV|beast shape IV]]_ (choose a creature your size or larger only), _[[rangoric-srd/spells/Form of the Dragon I|form of the dragon I]]_, or _[[rangoric-srd/spells/Transformation|transformation]]_. This is in addition to arcane bloodrage and greater arcane bloodrage, and otherwise works as those abilities.

**Caster’s Bane (Ex)**: At 20th level, spellcasters with a caster level lower than your bloodrager level always provoke attacks of opportunity within your threatened area, even when casting defensively. You have this ability constantly, even while not bloodraging.
