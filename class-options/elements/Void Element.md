---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: void-element
    name: "Void Element"
    tags: [option-type/element, kinetic-element/void]
    decks:
      - id: void-element-class-skills
        name: "Class Skills"
        cards: [class-skill-dungeoneering, class-skill-escape-artist]
      - id: void-element-features
        name: "Element Features"
        cards: [wild-talent-basic-chaokinesis]
      - id: void-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
  - id: expanded-element-void
    name: "Expanded Element (Void)"
    short-name: "Void"
    tags: [expanded-element, kinetic-element/void, unique]
    decks:
      - id: expanded-element-void-features
        name: "Element Features"
        cards: [wild-talent-basic-chaokinesis]
      - id: expanded-element-void-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
      - id: expanded-element-void-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-void-primary-utility-7
    name: "Expanded Element (Void, Primary): Utility Wild Talent"
    short-name: "Void, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: void-element
        count: 1
    decks:
      - id: expanded-element-void-primary-utility-7-talent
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
      - id: expanded-element-void-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
      - id: expanded-element-void-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-void-primary-infusion-7
    name: "Expanded Element (Void, Primary): Infusion"
    short-name: "Void, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: void-element
        count: 1
    decks:
      - id: expanded-element-void-primary-infusion-7-talent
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
      - id: expanded-element-void-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
      - id: expanded-element-void-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-void-primary-utility-15
    name: "Expanded Element (Void, Primary): Utility Wild Talent"
    short-name: "Void, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: void-element
        count: 1
    decks:
      - id: expanded-element-void-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-void-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
      - id: expanded-element-void-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-void-primary-infusion-15
    name: "Expanded Element (Void, Primary): Infusion"
    short-name: "Void, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: void-element
        count: 1
    decks:
      - id: expanded-element-void-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-void-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/void
            value: 1
      - id: expanded-element-void-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Void Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Like [[rangoric-srd/class-options/elements/Aether Element|aether]], void forms where elemental energy meets another material, in this case the substance of the [[rangoric-srd/rules/planes/Negative Energy Plane|Negative Energy Plane]]. Chaokineticists command this strange force in a way that in some respects resembles the manipulation of aether.

**Class Skills**: A chaokineticist adds [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] and [[rangoric-srd/skills/Escape Artist|Escape Artist]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blasts: [[rangoric-srd/class-options/wild-talents/Gravity Blast|gravity blast]], [[rangoric-srd/class-options/wild-talents/Negative Blast|negative blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Gravitic Boost|gravitic boost]], [[rangoric-srd/class-options/wild-talents/Negative Admixture|negative admixture]], [[rangoric-srd/class-options/wild-talents/Void Blast|void blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Emptiness|emptiness]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Basic Chaokinesis|basic chaokinesis]], [[rangoric-srd/class-options/wild-talents/Pulling Infusion|pulling infusion]]†, [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing infusion]]†, [[rangoric-srd/class-options/wild-talents/Void Healer|void healer]]; 2nd—[[rangoric-srd/class-options/wild-talents/Eyes of the Void (Wild Talent)|eyes of the void]], [[rangoric-srd/class-options/wild-talents/No Breath (Wild Talent)|no breath]]; 3rd—[[rangoric-srd/class-options/wild-talents/Darkness Infusion|darkness infusion]]†, [[rangoric-srd/class-options/wild-talents/Gravity Control|gravity control]]; 4th—[[rangoric-srd/class-options/wild-talents/Healing Burst|healing burst]], [[rangoric-srd/class-options/wild-talents/Singularity|singularity]]†; 5th—[[rangoric-srd/class-options/wild-talents/Eyes of the Void, Greater|eyes of the void, greater]], [[rangoric-srd/class-options/wild-talents/Gravity Control, Greater|gravity control, greater]]; 6th—[[rangoric-srd/class-options/wild-talents/Darkness Infusion, Greater|darkness infusion, greater]]†, [[rangoric-srd/class-options/wild-talents/Suffocate|suffocate]]; 7th—[[rangoric-srd/class-options/wild-talents/Enervating Infusion|enervating infusion]]†; 9th—[[rangoric-srd/class-options/wild-talents/Gravity Master|gravity master]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
