---
srd-type: "feat"
section: "Feats"
prerequisites: "Human."
status: draft
pi-review: 2026-11-10
tags: [ancestry-feat]
cards:
  - id: ancestral-heritage
    name: "Ancestral Heritage"
    tags: [feat, unique]
    prerequisites:
      - query: query-ancestry-human
        count: 1
        as-of: levels
    decks:
      - id: ancestral-heritage-ancestry
        name: "Ancestral Heritage"
        capacity:
          - tag: ancestry-choice/ancestral-heritage
            value: 1
  - id: ancestral-heritage-catfolk
    name: "Ancestral Heritage (Catfolk)"
    short-name: "Catfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/catfolk]
  - id: ancestral-heritage-changeling
    name: "Ancestral Heritage (Changeling)"
    short-name: "Changeling"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/changeling]
  - id: ancestral-heritage-deep-one-hybrid
    name: "Ancestral Heritage (Deep One Hybrid)"
    short-name: "Deep One Hybrid"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/deep-one-hybrid]
  - id: ancestral-heritage-dhampir
    name: "Ancestral Heritage (Dhampir)"
    short-name: "Dhampir"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dhampir]
  - id: ancestral-heritage-dover
    name: "Ancestral Heritage (Dover)"
    short-name: "Dover"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dover]
  - id: ancestral-heritage-drow
    name: "Ancestral Heritage (Drow)"
    short-name: "Drow"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/drow]
  - id: ancestral-heritage-duergar
    name: "Ancestral Heritage (Duergar)"
    short-name: "Duergar"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/duergar]
  - id: ancestral-heritage-dwarf
    name: "Ancestral Heritage (Dwarf)"
    short-name: "Dwarf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dwarf]
  - id: ancestral-heritage-elf
    name: "Ancestral Heritage (Elf)"
    short-name: "Elf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/elf]
  - id: ancestral-heritage-gillman
    name: "Ancestral Heritage (Gillman)"
    short-name: "Gillman"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gillman]
  - id: ancestral-heritage-gnoll
    name: "Ancestral Heritage (Gnoll)"
    short-name: "Gnoll"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnoll]
  - id: ancestral-heritage-gnome
    name: "Ancestral Heritage (Gnome)"
    short-name: "Gnome"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnome]
  - id: ancestral-heritage-goblin
    name: "Ancestral Heritage (Goblin)"
    short-name: "Goblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/goblin]
  - id: ancestral-heritage-grippli
    name: "Ancestral Heritage (Grippli)"
    short-name: "Grippli"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/grippli]
  - id: ancestral-heritage-half-elf
    name: "Ancestral Heritage (Half-Elf)"
    short-name: "Half-Elf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-elf]
  - id: ancestral-heritage-half-orc
    name: "Ancestral Heritage (Half-Orc)"
    short-name: "Half-Orc"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-orc]
  - id: ancestral-heritage-halfling
    name: "Ancestral Heritage (Halfling)"
    short-name: "Halfling"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/halfling]
  - id: ancestral-heritage-hobgoblin
    name: "Ancestral Heritage (Hobgoblin)"
    short-name: "Hobgoblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/hobgoblin]
  - id: ancestral-heritage-kitsune
    name: "Ancestral Heritage (Kitsune)"
    short-name: "Kitsune"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kitsune]
  - id: ancestral-heritage-knuk
    name: "Ancestral Heritage (Knük)"
    short-name: "Knük"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/knuk]
  - id: ancestral-heritage-kobold
    name: "Ancestral Heritage (Kobold)"
    short-name: "Kobold"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kobold]
  - id: ancestral-heritage-lizardfolk
    name: "Ancestral Heritage (Lizardfolk)"
    short-name: "Lizardfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/lizardfolk]
  - id: ancestral-heritage-merfolk
    name: "Ancestral Heritage (Merfolk)"
    short-name: "Merfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/merfolk]
  - id: ancestral-heritage-ogre
    name: "Ancestral Heritage (Ogre)"
    short-name: "Ogre"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ogre]
  - id: ancestral-heritage-orc
    name: "Ancestral Heritage (Orc)"
    short-name: "Orc"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/orc]
  - id: ancestral-heritage-picker
    name: "Ancestral Heritage (Picker)"
    short-name: "Picker"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/picker]
  - id: ancestral-heritage-ratfolk
    name: "Ancestral Heritage (Ratfolk)"
    short-name: "Ratfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ratfolk]
  - id: ancestral-heritage-strix
    name: "Ancestral Heritage (Strix)"
    short-name: "Strix"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/strix]
  - id: ancestral-heritage-svirfneblin
    name: "Ancestral Heritage (Svirfneblin)"
    short-name: "Svirfneblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/svirfneblin]
  - id: ancestral-heritage-tengu
    name: "Ancestral Heritage (Tengu)"
    short-name: "Tengu"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/tengu]
  - id: ancestral-heritage-valco
    name: "Ancestral Heritage (Valco)"
    short-name: "Valco"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/valco]
  - id: ancestral-heritage-vanara
    name: "Ancestral Heritage (Vanara)"
    short-name: "Vanara"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vanara]
  - id: ancestral-heritage-vishkanya
    name: "Ancestral Heritage (Vishkanya)"
    short-name: "Vishkanya"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vishkanya]
  - id: ancestral-heritage-vogel
    name: "Ancestral Heritage (Vogel)"
    short-name: "Vogel"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vogel]
---

# Ancestral Heritage

The blood of a non-human ancestor flows in your veins.

**Prerequisites**: [[rangoric-srd/ancestries/Human|Human]].

**Benefit**: Choose another humanoid ancestry. You count as both human and that ancestry for any effects related to ancestry. For example, if you choose [[rangoric-srd/ancestries/Dwarf|dwarf]], you are considered both a human and a dwarf for the purpose of taking traits, feats, how spells and magic items affect you, and so on.
