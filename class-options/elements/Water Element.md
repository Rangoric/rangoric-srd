---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: water-element
    name: "Water Element"
    tags: [option-type/element, kinetic-element/water]
    decks:
      - id: water-element-class-skills
        name: "Class Skills"
        cards: [class-skill-nature, class-skill-athletics]
      - id: water-element-features
        name: "Element Features"
        cards: [wild-talent-basic-hydrokinesis]
      - id: water-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
  - id: expanded-element-water
    name: "Expanded Element (Water)"
    short-name: "Water"
    tags: [expanded-element, kinetic-element/water, unique]
    decks:
      - id: expanded-element-water-features
        name: "Element Features"
        cards: [wild-talent-basic-hydrokinesis]
      - id: expanded-element-water-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
      - id: expanded-element-water-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-water-primary-utility-7
    name: "Expanded Element (Water, Primary): Utility Wild Talent"
    short-name: "Water, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-element
        count: 1
    decks:
      - id: expanded-element-water-primary-utility-7-talent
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
      - id: expanded-element-water-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
      - id: expanded-element-water-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-water-primary-infusion-7
    name: "Expanded Element (Water, Primary): Infusion"
    short-name: "Water, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-element
        count: 1
    decks:
      - id: expanded-element-water-primary-infusion-7-talent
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
      - id: expanded-element-water-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
      - id: expanded-element-water-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-water-primary-utility-15
    name: "Expanded Element (Water, Primary): Utility Wild Talent"
    short-name: "Water, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-element
        count: 1
    decks:
      - id: expanded-element-water-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-water-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
      - id: expanded-element-water-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-water-primary-infusion-15
    name: "Expanded Element (Water, Primary): Infusion"
    short-name: "Water, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: water-element
        count: 1
    decks:
      - id: expanded-element-water-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-water-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/water
            value: 1
      - id: expanded-element-water-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Water Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Kineticists who focus on the element of water are called hydrokineticists. Hydrokineticists master the flow of water or the numbing chill of cold, and they are known for their versatility and flowing forms, like the ever-changing currents.

**Class Skills**: A hydrokineticist adds [[rangoric-srd/skills/Nature|Nature]] and [[rangoric-srd/skills/Athletics|Athletics]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blasts: [[rangoric-srd/class-options/wild-talents/Cold Blast|cold blast]], [[rangoric-srd/class-options/wild-talents/Water Blast|water blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard blast]], [[rangoric-srd/class-options/wild-talents/Charged Water Blast|charged water blast]], [[rangoric-srd/class-options/wild-talents/Ice Blast|ice blast]], [[rangoric-srd/class-options/wild-talents/Mud Blast|mud blast]], [[rangoric-srd/class-options/wild-talents/Steam Blast|steam blast]], [[rangoric-srd/class-options/wild-talents/Winter Blast|winter blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Shroud of Water|shroud of water]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Basic Hydrokinesis|basic hydrokinesis]], [[rangoric-srd/class-options/wild-talents/Cold Adaptation|cold adaptation]], [[rangoric-srd/class-options/wild-talents/Heat Adaptation|heat adaptation]], [[rangoric-srd/class-options/wild-talents/Icewalker|icewalker]], [[rangoric-srd/class-options/wild-talents/Kinetic Cover|kinetic cover]], [[rangoric-srd/class-options/wild-talents/Kinetic Healer|kinetic healer]], [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing infusion]]†, [[rangoric-srd/class-options/wild-talents/Quenching Infusion|quenching infusion]]†, [[rangoric-srd/class-options/wild-talents/Slick (Wild Talent)|slick]]; 2nd—[[rangoric-srd/class-options/wild-talents/Entangling Infusion|entangling infusion]]†, [[rangoric-srd/class-options/wild-talents/Veil of Mists|veil of mists]]; 3rd—[[rangoric-srd/class-options/wild-talents/Cold Snap|cold snap]], [[rangoric-srd/class-options/wild-talents/Impale|impale]]†, [[rangoric-srd/class-options/wild-talents/Torrent|torrent]]†, [[rangoric-srd/class-options/wild-talents/Water Manipulator|water manipulator]], [[rangoric-srd/class-options/wild-talents/Waterdancer|waterdancer]]; 4th—[[rangoric-srd/class-options/wild-talents/Healing Burst|healing burst]], [[rangoric-srd/class-options/wild-talents/Ice Sculptor|ice sculptor]], [[rangoric-srd/class-options/wild-talents/Spray|spray]]†, [[rangoric-srd/class-options/wild-talents/Watersense|watersense]]; 5th—[[rangoric-srd/class-options/wild-talents/Chilling Infusion|chilling infusion]]†, [[rangoric-srd/class-options/wild-talents/Shimmering Mirage|shimmering mirage]], [[rangoric-srd/class-options/wild-talents/Waterdancer, Greater|waterdancer, greater]], [[rangoric-srd/class-options/wild-talents/Watersense, Greater|watersense, greater]]; 6th—[[rangoric-srd/class-options/wild-talents/Ice Path|ice path]], [[rangoric-srd/class-options/wild-talents/Suffocate|suffocate]]; 7th—[[rangoric-srd/class-options/wild-talents/Cloud|cloud]]†, [[rangoric-srd/class-options/wild-talents/Fragmentation|fragmentation]]†; 9th—[[rangoric-srd/class-options/wild-talents/Tidal Wave|tidal wave]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
