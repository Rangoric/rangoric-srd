---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-12-05
cards:
  - id: vogel
    name: "Vogel"
    tags: [ancestry]
    size: small
    creature-type: humanoid
    creature-subtype: avian
    effects:
      - on: Speed
        type: base
        magnitude: 20
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-dover
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-draconic
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-elven
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-sylvan
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        cards: [vogel-dexterity, vogel-wisdom, vogel-constitution, vogel-natural-armor, vogel-fly-speed]
      - id: languages
        name: "Languages"
        capacity:
          - tag: language
            value: unlimited
        cards: [language-common, language-vogel]
  - id: vogel-dexterity
    name: "Vogel Dexterity +2"
    on: Dexterity
    type: ancestry
    magnitude: 2
  - id: vogel-wisdom
    name: "Vogel Wisdom +2"
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: vogel-constitution
    name: "Vogel Constitution -2"
    on: Constitution
    type: ancestry
    magnitude: -2
  - id: vogel-natural-armor
    name: "Natural Armor"
    on: AC
    type: natural-armor
    magnitude: 1
  - id: vogel-fly-speed
    name: "Fly Speed"
---

## Vogels

Type: [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^humanoid|Humanoid]] (avian)
Size: [[rangoric-srd/ancestries/PC Ancestries#Small Characters|Small]]
Base Speed: 20ft, fly 60ft (average)
Ability Scores: +2 Dexterity, +2 Wisdom, -2 Constitution
Ancestry Traits:

- Natural Armor: Vogels have a +1 natural armor bonus.
- Fly Speed: Vogels have a fly speed of 60 feet (average maneuverability), which works as described under [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^movement-modes|movement modes]], with flying as a use of [[rangoric-srd/skills/Acrobatics#Flying|Acrobatics]]. A vogel cannot carry more than a light load and still fly.

Languages:

- [[rangoric-srd/languages/Common|Common]]
- Vogel

Bonus Languages:

- Dover
- Draconic
- Elven
- Sylvan

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

### Description

Vogels are well suited as a PC ancestry. Most vogels advance as [[rangoric-srd/classes/Cleric|clerics]] or [[rangoric-srd/classes/Fighter|fighters]], although many become [[rangoric-srd/classes/Ranger|rangers]] and [[rangoric-srd/classes/Wizard|wizards]]. Other classes are always possible, but not within the normal vogel society. Their looks, ways and islands are described with the [[rangoric-srd/monsters/Vogel|vogel]].
