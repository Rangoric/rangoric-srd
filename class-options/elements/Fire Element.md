---
srd-type: "class-option"
section: "Class Options"
option-type: "element"
class: ["Kineticist"]
tags: [option-type/element]
status: draft
pi-review: 2026-11-16
cards:
  - id: fire-element
    name: "Fire Element"
    tags: [option-type/element, kinetic-element/fire]
    decks:
      - id: fire-element-class-skills
        name: "Class Skills"
        cards: [class-skill-escape-artist, class-skill-nature]
      - id: fire-element-features
        name: "Element Features"
        cards: [wild-talent-basic-pyrokinesis]
      - id: fire-element-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
  - id: expanded-element-fire
    name: "Expanded Element (Fire)"
    short-name: "Fire"
    tags: [expanded-element, kinetic-element/fire, unique]
    decks:
      - id: expanded-element-fire-features
        name: "Element Features"
        cards: [wild-talent-basic-pyrokinesis]
      - id: expanded-element-fire-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
      - id: expanded-element-fire-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-fire-primary-utility-7
    name: "Expanded Element (Fire, Primary): Utility Wild Talent"
    short-name: "Fire, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fire-element
        count: 1
    decks:
      - id: expanded-element-fire-primary-utility-7-talent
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
      - id: expanded-element-fire-primary-utility-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
      - id: expanded-element-fire-primary-utility-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-fire-primary-infusion-7
    name: "Expanded Element (Fire, Primary): Infusion"
    short-name: "Fire, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/7]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fire-element
        count: 1
    decks:
      - id: expanded-element-fire-primary-infusion-7-talent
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
      - id: expanded-element-fire-primary-infusion-7-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
      - id: expanded-element-fire-primary-infusion-7-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-fire-primary-utility-15
    name: "Expanded Element (Fire, Primary): Utility Wild Talent"
    short-name: "Fire, Primary: Utility Wild Talent"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fire-element
        count: 1
    decks:
      - id: expanded-element-fire-primary-utility-15-talent
        name: "Utility Wild Talent"
        capacity:
          - tag: wild-talent-type/utility
            value: 1
          - tag: wild-talent-level/8
            value: 0
          - tag: wild-talent-level/9
            value: 0
      - id: expanded-element-fire-primary-utility-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
      - id: expanded-element-fire-primary-utility-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
  - id: expanded-element-fire-primary-infusion-15
    name: "Expanded Element (Fire, Primary): Infusion"
    short-name: "Fire, Primary: Infusion"
    tags: [expanded-element, expanded-element-primary, expanded-element-primary/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: fire-element
        count: 1
    decks:
      - id: expanded-element-fire-primary-infusion-15-talent
        name: "Infusion"
        capacity:
          - tag: wild-talent-type/infusion
            value: 1
          - tag: wild-talent-level/8
            value: 0
      - id: expanded-element-fire-primary-infusion-15-kinetic-blast
        name: "Kinetic Blast"
        capacity:
          - tag: simple-blast/fire
            value: 1
      - id: expanded-element-fire-primary-infusion-15-composite-blasts
        name: "Composite Blasts"
        capacity:
          - tag: wild-talent-type/composite-blast
            value: unlimited
---

# Fire Element

_An [[rangoric-srd/class-options/elements/Elements|element]] a [[rangoric-srd/classes/Kineticist|kineticist]] can choose with [[rangoric-srd/classes/Kineticist#^kineticist-elemental-focus|elemental focus]] or [[rangoric-srd/classes/Kineticist#^kineticist-expanded-element|expanded element]]._

Kineticists who focus on the element of fire are called pyrokineticists. Pyrokineticists wield elemental fire as a potent weapon, and they possess a powerful offense. (The psionic [[rangoric-srd/psionics/Pyrokineticist|pyrokineticist]] prestige class is something else.)

**Class Skills**: A pyrokineticist adds [[rangoric-srd/skills/Escape Artist|Escape Artist]] and [[rangoric-srd/skills/Nature|Nature]] to her list of class skills.

**Kinetic Blasts and Defense**: Simple blast: [[rangoric-srd/class-options/wild-talents/Fire Blast|fire blast]]. Composite blasts: [[rangoric-srd/class-options/wild-talents/Blue Flame Blast|blue flame blast]], [[rangoric-srd/class-options/wild-talents/Magma Blast|magma blast]], [[rangoric-srd/class-options/wild-talents/Plasma Blast|plasma blast]], [[rangoric-srd/class-options/wild-talents/Steam Blast|steam blast]], [[rangoric-srd/class-options/wild-talents/Summer Blast|summer blast]]. Defense: [[rangoric-srd/class-options/wild-talents/Searing Flesh|searing flesh]].

**Wild Talents**: 1st—[[rangoric-srd/class-options/wild-talents/Basic Pyrokinesis|basic pyrokinesis]], [[rangoric-srd/class-options/wild-talents/Burning Infusion|burning infusion]]†, [[rangoric-srd/class-options/wild-talents/Cold Adaptation|cold adaptation]], [[rangoric-srd/class-options/wild-talents/Fan of Flames|fan of flames]]†, [[rangoric-srd/class-options/wild-talents/Fire Sculptor|fire sculptor]], [[rangoric-srd/class-options/wild-talents/Fire's Fury|fire’s fury]], [[rangoric-srd/class-options/wild-talents/Heat Adaptation|heat adaptation]]; 2nd—[[rangoric-srd/class-options/wild-talents/Flame Trap|flame trap]], [[rangoric-srd/class-options/wild-talents/Foxfire|foxfire]], [[rangoric-srd/class-options/wild-talents/Searing Flame|searing flame]]; 3rd—[[rangoric-srd/class-options/wild-talents/Eruption|eruption]]†, [[rangoric-srd/class-options/wild-talents/Firesight (Wild Talent)|firesight]], [[rangoric-srd/class-options/wild-talents/Flame Jet|flame jet]], [[rangoric-srd/class-options/wild-talents/Foxfire Infusion|foxfire infusion]]†, [[rangoric-srd/class-options/wild-talents/Heat Wave|heat wave]], [[rangoric-srd/class-options/wild-talents/Smoke Storm|smoke storm]], [[rangoric-srd/class-options/wild-talents/Torrent|torrent]]†; 4th—[[rangoric-srd/class-options/wild-talents/Flash Infusion|flash infusion]]†; 5th—[[rangoric-srd/class-options/wild-talents/Flame Jet, Greater|flame jet, greater]], [[rangoric-srd/class-options/wild-talents/Flame Shield|flame shield]], [[rangoric-srd/class-options/wild-talents/Trail of Flames|trail of flames]], [[rangoric-srd/class-options/wild-talents/Unraveling Infusion|unraveling infusion]]†; 6th—[[rangoric-srd/class-options/wild-talents/Brilliant Infusion|brilliant infusion]]†; 7th—[[rangoric-srd/class-options/wild-talents/Explosion|explosion]]†, [[rangoric-srd/class-options/wild-talents/Pure-Flame Infusion|pure-flame infusion]]†; 9th—[[rangoric-srd/class-options/wild-talents/From the Ashes|from the ashes]]. Infusion wild talents are marked with a dagger (†); the others are utility wild talents.
