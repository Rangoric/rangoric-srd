---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: aether-element
    name: "Aether Element"
    tags: [option-type/element, kinetic-element/aether]
    decks:
      - id: aether-element-class-skills
        name: "Class Skills"
        cards: [class-skill-engineering, class-skill-sleight-of-hand]
      - id: aether-element-features
        name: "Element Features"
        cards: [wild-talent-basic-telekinesis]
      - id: aether-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
  - id: expanded-element-aether
    name: "Expanded Element (Aether)"
    short-name: "Aether"
    tags: [expanded-element, kinetic-element/aether, unique]
    decks:
      - id: expanded-element-aether-features
        name: "Element Features"
        cards: [wild-talent-basic-telekinesis]
      - id: expanded-element-aether-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
      - id: expanded-element-aether-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-aether-primary-utility-7
    name: "Expanded Element (Aether, Primary): Utility Wild Talent"
    short-name: "Aether, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aether-element
        count: 1
    decks:
      - id: expanded-element-aether-primary-utility-7-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/4
            value: 0
          - tag: wild-talent-level/5
            value: 0
          - tag: wild-talent-level/6
            value: 0
          - tag: wild-talent-level/7
            value: 0
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-aether-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
      - id: expanded-element-aether-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-aether-primary-infusion-7
    name: "Expanded Element (Aether, Primary): Infusion"
    short-name: "Aether, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aether-element
        count: 1
    decks:
      - id: expanded-element-aether-primary-infusion-7-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/4
            value: 0
          - tag: wild-talent-level/5
            value: 0
          - tag: wild-talent-level/6
            value: 0
          - tag: wild-talent-level/7
            value: 0
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-aether-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
      - id: expanded-element-aether-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-aether-primary-utility-15
    name: "Expanded Element (Aether, Primary): Utility Wild Talent"
    short-name: "Aether, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aether-element
        count: 1
    decks:
      - id: expanded-element-aether-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-aether-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
      - id: expanded-element-aether-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-aether-primary-infusion-15
    name: "Expanded Element (Aether, Primary): Infusion"
    short-name: "Aether, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aether-element
        count: 1
    decks:
      - id: expanded-element-aether-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-aether-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/aether
            value: 1
      - id: expanded-element-aether-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Aether Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Kineticists who focus on the element of aether—a rare substance formed when elemental energy affects the [[rangoric-srd/rules/planes/Ethereal Plane|Ethereal Plane]]—are called telekineticists. Telekineticists use strands of aether to move objects with their minds.

**Class Skills**: A telekineticist adds [[rangoric-srd/skills/Engineering|Engineering]] and [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blast: [[rangoric-srd/class-options/wild-talents/Telekinetic Blast|telekinetic blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Aetheric Boost|aetheric boost]], [[rangoric-srd/class-options/wild-talents/Force Blast|force blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Force Ward|force ward]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Basic Telekinesis|basic telekinesis]], [[rangoric-srd/class-options/wild-talents/Kinetic Cover|kinetic cover]], [[rangoric-srd/class-options/wild-talents/Kinetic Healer|kinetic healer]], [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing infusion]]†, [[rangoric-srd/class-options/wild-talents/Telekinetic Finesse|telekinetic finesse]]; 2nd—[[rangoric-srd/class-options/wild-talents/Bowling Infusion|bowling infusion]]†, [[rangoric-srd/class-options/wild-talents/Telekinetic Haul|telekinetic haul]]; 3rd—[[rangoric-srd/class-options/wild-talents/Foe Throw|foe throw]]†, [[rangoric-srd/class-options/wild-talents/Force Hook|force hook]]†, [[rangoric-srd/class-options/wild-talents/Self Telekinesis|self telekinesis]], [[rangoric-srd/class-options/wild-talents/Telekinetic Invisibility|telekinetic invisibility]], [[rangoric-srd/class-options/wild-talents/Touchsight (Wild Talent)|touchsight]]; 4th—[[rangoric-srd/class-options/wild-talents/Healing Burst|healing burst]], [[rangoric-srd/class-options/wild-talents/Spying Touchsight|spying touchsight]], [[rangoric-srd/class-options/wild-talents/Telekinetic Maneuvers|telekinetic maneuvers]]; 5th—[[rangoric-srd/class-options/wild-talents/Aether Puppet|aether puppet]], [[rangoric-srd/class-options/wild-talents/Force Barrier|force barrier]], [[rangoric-srd/class-options/wild-talents/Self Telekinesis, Greater|self telekinesis, greater]], [[rangoric-srd/class-options/wild-talents/Touchsight, Reactive|touchsight, reactive]]; 6th—[[rangoric-srd/class-options/wild-talents/Disintegrating Infusion|disintegrating infusion]]†, [[rangoric-srd/class-options/wild-talents/Suffocate|suffocate]]; 7th—[[rangoric-srd/class-options/wild-talents/Spell Deflection|spell deflection]]; 8th—[[rangoric-srd/class-options/wild-talents/Many Throw|many throw]]†, [[rangoric-srd/class-options/wild-talents/Telekinetic Deflection|telekinetic deflection]], [[rangoric-srd/class-options/wild-talents/Telekinetic Globe|telekinetic globe]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
