---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: air-element
    name: "Air Element"
    tags: [option-type/element, kinetic-element/air]
    decks:
      - id: air-element-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-nature]
      - id: air-element-features
        name: "Element Features"
        cards: [wild-talent-basic-aerokinesis]
      - id: air-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
  - id: expanded-element-air
    name: "Expanded Element (Air)"
    short-name: "Air"
    tags: [expanded-element, kinetic-element/air, unique]
    decks:
      - id: expanded-element-air-features
        name: "Element Features"
        cards: [wild-talent-basic-aerokinesis]
      - id: expanded-element-air-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
      - id: expanded-element-air-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-air-primary-utility-7
    name: "Expanded Element (Air, Primary): Utility Wild Talent"
    short-name: "Air, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: air-element
        count: 1
    decks:
      - id: expanded-element-air-primary-utility-7-talent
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
      - id: expanded-element-air-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
      - id: expanded-element-air-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-air-primary-infusion-7
    name: "Expanded Element (Air, Primary): Infusion"
    short-name: "Air, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: air-element
        count: 1
    decks:
      - id: expanded-element-air-primary-infusion-7-talent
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
      - id: expanded-element-air-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
      - id: expanded-element-air-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-air-primary-utility-15
    name: "Expanded Element (Air, Primary): Utility Wild Talent"
    short-name: "Air, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: air-element
        count: 1
    decks:
      - id: expanded-element-air-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-air-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
      - id: expanded-element-air-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-air-primary-infusion-15
    name: "Expanded Element (Air, Primary): Infusion"
    short-name: "Air, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: air-element
        count: 1
    decks:
      - id: expanded-element-air-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-air-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/air
            value: 1
      - id: expanded-element-air-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Air Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Kineticists who focus on the element of air are called aerokineticists. Aerokineticists often control air flow or electricity, specializing in mobility and ranged combat.

**Class Skills**: An aerokineticist adds [[rangoric-srd/skills/Acrobatics|Acrobatics]] and [[rangoric-srd/skills/Nature|Nature]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blasts: [[rangoric-srd/class-options/wild-talents/Air Blast|air blast]], [[rangoric-srd/class-options/wild-talents/Electric Blast|electric blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Blizzard Blast|blizzard blast]], [[rangoric-srd/class-options/wild-talents/Charged Water Blast|charged water blast]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma blast]], [[rangoric-srd/class-options/wild-talents/Sandstorm Blast|sandstorm blast]], [[rangoric-srd/class-options/wild-talents/Spring Blast|spring blast]], [[rangoric-srd/class-options/wild-talents/Thunderstorm Blast|thunderstorm blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Enveloping Winds|enveloping winds]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Aerial Adaptation|aerial adaptation]], [[rangoric-srd/class-options/wild-talents/Air Cushion|air cushion]], [[rangoric-srd/class-options/wild-talents/Air Shroud|air shroud]], [[rangoric-srd/class-options/wild-talents/Air's Leap|air’s leap]], [[rangoric-srd/class-options/wild-talents/Air's Reach|air’s reach]], [[rangoric-srd/class-options/wild-talents/Basic Aerokinesis|basic aerokinesis]], [[rangoric-srd/class-options/wild-talents/Gusting Infusion|gusting infusion]]†, [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing infusion]]†, [[rangoric-srd/class-options/wild-talents/Thundering Infusion|thundering infusion]]†, [[rangoric-srd/class-options/wild-talents/Voice of the Wind|voice of the wind]]; 2nd—[[rangoric-srd/class-options/wild-talents/Voice of the Wind, Greater|voice of the wind, greater]]; 3rd—[[rangoric-srd/class-options/wild-talents/Aerial Evasion|aerial evasion]], [[rangoric-srd/class-options/wild-talents/Celerity|celerity]], [[rangoric-srd/class-options/wild-talents/Engulfing Winds|engulfing winds]], [[rangoric-srd/class-options/wild-talents/Magnetic Infusion|magnetic infusion]]†, [[rangoric-srd/class-options/wild-talents/Torrent|torrent]]†, [[rangoric-srd/class-options/wild-talents/Windsight|windsight]], [[rangoric-srd/class-options/wild-talents/Wings of Air (Wild Talent)|wings of air]]; 4th—[[rangoric-srd/class-options/wild-talents/Cyclone|cyclone]]†; 5th—[[rangoric-srd/class-options/wild-talents/Air Shroud, Greater|air shroud, greater]], [[rangoric-srd/class-options/wild-talents/Chain|chain]]†, [[rangoric-srd/class-options/wild-talents/Windsight, Greater|windsight, greater]]; 6th—[[rangoric-srd/class-options/wild-talents/Suffocate|suffocate]], [[rangoric-srd/class-options/wild-talents/Wind Manipulator|wind manipulator]]; 7th—[[rangoric-srd/class-options/wild-talents/Cloud|cloud]]†; 8th—[[rangoric-srd/class-options/wild-talents/Weather Master|weather master]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
