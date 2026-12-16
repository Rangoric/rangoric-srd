---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: dreamspun-bloodline
    name: "Dreamspun Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: dreamspun-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-sense-motive]
      - id: dreamspun-bloodline-features
        name: "Bloodline Features"
        cards: [dreamspun-bloodline-arcana, dreamspun-bloodline-lullaby]
      - id: dreamspun-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/dreamspun
            value: query-sorcerer-bloodline-feats
  - id: dreamspun-bloodline-arcana
    name: "Dreamspun Bloodline Arcana"
  - id: dreamspun-bloodline-lullaby
    name: "Lullaby"
    tags: [sorcerer-bloodline-power/1]
  - id: dreamspun-bloodline-combat-precognition
    name: "Combat Precognition"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dreamspun-bloodline
        count: 1
  - id: dreamspun-bloodline-dreamshaper
    name: "Dreamshaper"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dreamspun-bloodline
        count: 1
  - id: dreamspun-bloodline-eye-of-somnus
    name: "Eye of Somnus"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dreamspun-bloodline
        count: 1
  - id: dreamspun-bloodline-solipsism
    name: "Solipsism"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dreamspun-bloodline
        count: 1
---

# Dreamspun Bloodline

Your family is a long line of dreamers, who dream not as ordinary mortals do but rather as those who reach through and touch the supernal realm of dreams and the farthest shores of night. Whether it is a gift or curse is not always clear, but your visions of the past and future call you ineluctably to a life of adventure.

**Class Skill**: [[rangoric-srd/skills/Sense Motive|Sense Motive]].

**Bonus Spells**: _[[rangoric-srd/spells/Sleep|sleep]]_ (3rd), _[[rangoric-srd/spells/Augury|augury]]_ (5th), _[[rangoric-srd/spells/Deep Slumber|deep slumber]]_ (7th), _[[rangoric-srd/spells/Divination|divination]]_ (9th), _[[rangoric-srd/spells/Dream|dream]]_ (11th), _[[rangoric-srd/spells/Shadow Walk|shadow walk]]_ (13th), _[[rangoric-srd/spells/Vision|vision]]_ (15th), _[[rangoric-srd/spells/Moment of Prescience|moment of prescience]]_ (17th), _[[rangoric-srd/spells/Astral Projection|astral projection]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Blind-Fight|Blind-Fight]], [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], [[rangoric-srd/feats/Heighten Spell|Heighten Spell]], [[rangoric-srd/feats/Improved Feint|Improved Feint]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Deception, Imitation, Intimidation, Perception, Persuasion or Sense Motive).

**Bloodline Arcana**: Whenever you target a single creature with a spell, you gain an insight bonus equal to half the spell's level (minimum +1) for 1 round to your AC and defenses against any spell or attack made by that creature.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Visionary (Mutated Bloodline)|visionary mutated bloodline]].

## Bloodline Powers

You reach out into and through the world of dreams to touch the minds and destinies of those around you.

**Lullaby (Sp)**: At 1st level, you can use _[[rangoric-srd/spells/Lullaby|lullaby]]_ as a spell-like ability a number of times per day equal to 3 + your Charisma modifier. This effect lasts for 1 minute and does not require concentration. The penalty on defenses versus sleep effects increases to –4.

**Combat Precognition (Su)**: Your insight into the future grants you an advantage in combat. At 3rd level and every 4 levels thereafter, you gain a +1 insight bonus on initiative checks.

**Dreamshaper (Sp)**: At 9th level, you can manipulate the dreamscape of others, drawing forth or tampering with their subconscious minds. This power allows you to tamper with the target's memories as if using _[[rangoric-srd/spells/Modify Memory|modify memory]]_, or you may ask questions as if using _[[rangoric-srd/spells/Speak with Dead|speak with dead]]_ upon a corpse. It attacks Will, and a miss negates the effect. Its attack bonus is equal to 1/2 your sorcerer level + your Charisma modifier, with further modifiers as the _[[rangoric-srd/spells/Nightmare (Spell)|nightmare]]_ spell. You can use this ability once per day at 9th level. At 17th level you can use this ability twice per day, and at 20th, three times per day.

**Eye of Somnus (Sp)**: At 15th level, you can project your consciousness as if using _[[rangoric-srd/spells/Arcane Eye|arcane eye]]_. In addition, at any point you can cause the _[[rangoric-srd/spells/Arcane Eye|arcane eye]]_ to become visible. The eye can no longer be moved, but it acts as a _[[rangoric-srd/spells/Symbol of Sleep|symbol of sleep]]_ to all who see it. You may use this power once per day.

**Solipsism (Ex)**: At 20th level, you can drift into the dream world, fading from the world around you. You can become incorporeal for 1 minute per sorcerer level. You gain the incorporeal subtype and take only half damage from corporeal magical attacks (you take no damage from nonmagical weapons and objects). Your spells deal only half damage to corporeal creatures, but spells and abilities that do not deal damage function normally. The duration need not be continuous, but it must be used in 1-minute increments.
