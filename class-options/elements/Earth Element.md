---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: earth-element
    name: "Earth Element"
    tags: [option-type/element, kinetic-element/earth]
    decks:
      - id: earth-element-class-skills
        name: "Class Skills"
        cards: [class-skill-athletics, class-skill-dungeoneering]
      - id: earth-element-features
        name: "Element Features"
        cards: [wild-talent-basic-geokinesis]
      - id: earth-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
  - id: expanded-element-earth
    name: "Expanded Element (Earth)"
    short-name: "Earth"
    tags: [expanded-element, kinetic-element/earth, unique]
    decks:
      - id: expanded-element-earth-features
        name: "Element Features"
        cards: [wild-talent-basic-geokinesis]
      - id: expanded-element-earth-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
      - id: expanded-element-earth-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-earth-primary-utility-7
    name: "Expanded Element (Earth, Primary): Utility Wild Talent"
    short-name: "Earth, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: earth-element
        count: 1
    decks:
      - id: expanded-element-earth-primary-utility-7-talent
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
      - id: expanded-element-earth-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
      - id: expanded-element-earth-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-earth-primary-infusion-7
    name: "Expanded Element (Earth, Primary): Infusion"
    short-name: "Earth, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: earth-element
        count: 1
    decks:
      - id: expanded-element-earth-primary-infusion-7-talent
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
      - id: expanded-element-earth-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
      - id: expanded-element-earth-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-earth-primary-utility-15
    name: "Expanded Element (Earth, Primary): Utility Wild Talent"
    short-name: "Earth, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: earth-element
        count: 1
    decks:
      - id: expanded-element-earth-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-earth-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
      - id: expanded-element-earth-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-earth-primary-infusion-15
    name: "Expanded Element (Earth, Primary): Infusion"
    short-name: "Earth, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: earth-element
        count: 1
    decks:
      - id: expanded-element-earth-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-earth-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/earth
            value: 1
      - id: expanded-element-earth-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Earth Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Kineticists who focus on the element of earth are called geokineticists. Geokineticists manipulate the earth itself, and they are masters of defensive techniques.

**Class Skills**: A geokineticist adds [[rangoric-srd/skills/Athletics|Athletics]] and [[rangoric-srd/skills/Dungeoneering|Dungeoneering]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blast: [[rangoric-srd/class-options/wild-talents/Earth Blast|earth blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Autumn Blast|autumn blast]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma blast]], [[rangoric-srd/class-options/wild-talents/Metal Blast|metal blast]], [[rangoric-srd/class-options/wild-talents/Mud Blast|mud blast]], [[rangoric-srd/class-options/wild-talents/Sandstorm Blast|sandstorm blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Flesh of Stone|flesh of stone]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Basic Geokinesis|basic geokinesis]], [[rangoric-srd/class-options/wild-talents/Earth Walk|earth walk]], [[rangoric-srd/class-options/wild-talents/Kinetic Cover|kinetic cover]], [[rangoric-srd/class-options/wild-talents/Pushing Infusion|pushing infusion]]†; 2nd—[[rangoric-srd/class-options/wild-talents/Bowling Infusion|bowling infusion]]†, [[rangoric-srd/class-options/wild-talents/Earth Climb|earth climb]], [[rangoric-srd/class-options/wild-talents/Entangling Infusion|entangling infusion]]†; 3rd—[[rangoric-srd/class-options/wild-talents/Impale|impale]]†, [[rangoric-srd/class-options/wild-talents/Jagged Flesh|jagged flesh]], [[rangoric-srd/class-options/wild-talents/Magnetic Infusion|magnetic infusion]]†, [[rangoric-srd/class-options/wild-talents/Rare-Metal Infusion|rare-metal infusion]]†, [[rangoric-srd/class-options/wild-talents/Tremorsense (Wild Talent)|tremorsense]]; 4th—[[rangoric-srd/class-options/wild-talents/Earthmeld|earthmeld]], [[rangoric-srd/class-options/wild-talents/Enduring Earth|enduring earth]], [[rangoric-srd/class-options/wild-talents/Shift Earth|shift earth]]; 5th—[[rangoric-srd/class-options/wild-talents/Earth Glide (Wild Talent)|earth glide]], [[rangoric-srd/class-options/wild-talents/Stone Sculptor|stone sculptor]], [[rangoric-srd/class-options/wild-talents/Tremorsense, Greater|tremorsense, greater]]; 6th—[[rangoric-srd/class-options/wild-talents/Deadly Earth|deadly earth]]†; 7th—[[rangoric-srd/class-options/wild-talents/Fragmentation|fragmentation]]†, [[rangoric-srd/class-options/wild-talents/Shift Earth, Greater|shift earth, greater]]; 9th—[[rangoric-srd/class-options/wild-talents/Seismic Master|seismic master]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
