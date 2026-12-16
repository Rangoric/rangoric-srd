---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-02
cards:
  - id: arcane-bloodline
    name: "Arcane Bloodline"
    tags: [option-type/bloodline]
    decks:
      - id: arcane-bloodline-class-skills
        name: "Class Skills"
        capacity:
          - tag: class-skill/knowledge
            value: 1
      - id: arcane-bloodline-features
        name: "Bloodline Features"
        cards: [arcane-bloodline-arcana, arcane-bloodline-arcane-bond]
      - id: arcane-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/arcane
            value: query-sorcerer-bloodline-feats
  - id: arcane-bloodline-arcana
    name: "Arcane Bloodline Arcana"
  - id: arcane-bloodline-arcane-bond
    name: "Arcane Bond"
    tags: [sorcerer-bloodline-power/1]
    decks: [arcane-bond]
  - id: arcane-bloodline-metamagic-adept
    name: "Metamagic Adept"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-bloodline
        count: 1
  - id: arcane-bloodline-new-arcana
    name: "New Arcana"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-bloodline
        count: 1
  - id: arcane-bloodline-school-power
    name: "School Power"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-bloodline
        count: 1
  - id: arcane-bloodline-arcane-apotheosis
    name: "Arcane Apotheosis"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: arcane-bloodline
        count: 1
---

# Arcane Bloodline

Your family has always been skilled in the eldritch art of magic. While many of your relatives were accomplished wizards, your powers developed without the need for study and practice.

**Class Skill**: any one [[rangoric-srd/skills/Knowledge|Knowledge skill]].

**Bonus Spells**: _[[rangoric-srd/spells/Identify|identify]]_ (3rd), _[[rangoric-srd/spells/Invisibility|invisibility]]_ (5th), _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ (7th), _[[rangoric-srd/spells/Dimension Door|dimension door]]_ (9th), _[[rangoric-srd/spells/Overland Flight|overland flight]]_ (11th), _[[rangoric-srd/spells/True Seeing|true seeing]]_ (13th), _[[rangoric-srd/spells/Teleport, Greater|greater teleport]]_ (15th), _[[rangoric-srd/spells/Power Word Stun|power word stun]]_ (17th), _[[rangoric-srd/spells/Wish|wish]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Improved Counterspell|Improved Counterspell]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Iron Will|Iron Will]], [[rangoric-srd/feats/Scribe Scroll|Scribe Scroll]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Arcana), [[rangoric-srd/feats/Spell Focus|Spell Focus]], [[rangoric-srd/feats/Still Spell|Still Spell]].

**Bloodline Arcana**: Whenever you apply a metamagic feat to a spell that increases the slot used by at least one level, increase the spell's DC by +1. This bonus does not stack with itself and does not apply to spells modified by the Heighten Spell feat.

**Mutated Bloodline**: a [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] sorcerer with this bloodline can have its mutated version, the [[rangoric-srd/class-options/bloodlines/Sage (Mutated Bloodline)|sage mutated bloodline]].

## Bloodline Powers

Magic comes naturally to you, but as you gain levels you must take care to prevent the power from overwhelming you.

**Arcane Bond (Su)**: At 1st level, you gain an arcane bond, as a wizard equal to your sorcerer level. Your sorcerer levels stack with any wizard levels you possess when determining the powers of your familiar or bonded object. This ability does not allow you to have both a familiar and a bonded item. Once per day, your bond item allows you to cast any one of your spells known (unlike a wizard's bonded item, which allows him to cast any one spell in his spellbook).

**Metamagic Adept (Ex)**: At 3rd level, you can apply any one metamagic feat you know to a spell you are about to cast without increasing the casting time. You must still expend a higher-level spell slot to cast this spell. You can use this ability once per day at 3rd level and one additional time per day for every four sorcerer levels you possess beyond 3rd, up to five times per day at 19th level. At 20th level, this ability is replaced by arcane apotheosis.

**New Arcana (Ex)**: At 9th level, you can add any one spell from the sorcerer/wizard spell list to your list of spells known. This spell must be of a level that you are capable of casting. You can also add one additional spell at 13th level and 17th level.

**School Power (Ex)**: At 15th level, pick one school of magic. The DC for any spells you cast from that school increases by +2. This bonus stacks with the bonus granted by Spell Focus.

**Arcane Apotheosis (Ex)**: At 20th level, your body surges with arcane power. You can add any metamagic feats that you know to your spells without increasing their casting time, although you must still expend higher-level spell slots. Whenever you use magic items that require charges, you can instead expend spell slots to power the item. For every three levels of spell slots that you expend, you consume one less charge when using a magic item that expends charges.
