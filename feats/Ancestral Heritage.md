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
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/catfolk]
  - id: ancestral-heritage-changeling
    name: "Ancestral Heritage (Changeling)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/changeling]
  - id: ancestral-heritage-deep-one-hybrid
    name: "Ancestral Heritage (Deep One Hybrid)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/deep-one-hybrid]
  - id: ancestral-heritage-dhampir
    name: "Ancestral Heritage (Dhampir)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dhampir]
  - id: ancestral-heritage-dover
    name: "Ancestral Heritage (Dover)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dover]
  - id: ancestral-heritage-drow
    name: "Ancestral Heritage (Drow)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/drow]
  - id: ancestral-heritage-duergar
    name: "Ancestral Heritage (Duergar)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/duergar]
  - id: ancestral-heritage-dwarf
    name: "Ancestral Heritage (Dwarf)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dwarf]
  - id: ancestral-heritage-elf
    name: "Ancestral Heritage (Elf)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/elf]
  - id: ancestral-heritage-gillman
    name: "Ancestral Heritage (Gillman)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gillman]
  - id: ancestral-heritage-gnoll
    name: "Ancestral Heritage (Gnoll)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnoll]
  - id: ancestral-heritage-gnome
    name: "Ancestral Heritage (Gnome)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnome]
  - id: ancestral-heritage-goblin
    name: "Ancestral Heritage (Goblin)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/goblin]
  - id: ancestral-heritage-grippli
    name: "Ancestral Heritage (Grippli)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/grippli]
  - id: ancestral-heritage-half-elf
    name: "Ancestral Heritage (Half-Elf)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-elf]
  - id: ancestral-heritage-half-orc
    name: "Ancestral Heritage (Half-Orc)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-orc]
  - id: ancestral-heritage-halfling
    name: "Ancestral Heritage (Halfling)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/halfling]
  - id: ancestral-heritage-hobgoblin
    name: "Ancestral Heritage (Hobgoblin)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/hobgoblin]
  - id: ancestral-heritage-kitsune
    name: "Ancestral Heritage (Kitsune)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kitsune]
  - id: ancestral-heritage-knuk
    name: "Ancestral Heritage (Knük)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/knuk]
  - id: ancestral-heritage-kobold
    name: "Ancestral Heritage (Kobold)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kobold]
  - id: ancestral-heritage-lizardfolk
    name: "Ancestral Heritage (Lizardfolk)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/lizardfolk]
  - id: ancestral-heritage-merfolk
    name: "Ancestral Heritage (Merfolk)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/merfolk]
  - id: ancestral-heritage-ogre
    name: "Ancestral Heritage (Ogre)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ogre]
  - id: ancestral-heritage-orc
    name: "Ancestral Heritage (Orc)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/orc]
  - id: ancestral-heritage-picker
    name: "Ancestral Heritage (Picker)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/picker]
  - id: ancestral-heritage-ratfolk
    name: "Ancestral Heritage (Ratfolk)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ratfolk]
  - id: ancestral-heritage-strix
    name: "Ancestral Heritage (Strix)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/strix]
  - id: ancestral-heritage-svirfneblin
    name: "Ancestral Heritage (Svirfneblin)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/svirfneblin]
  - id: ancestral-heritage-tengu
    name: "Ancestral Heritage (Tengu)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/tengu]
  - id: ancestral-heritage-valco
    name: "Ancestral Heritage (Valco)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/valco]
  - id: ancestral-heritage-vanara
    name: "Ancestral Heritage (Vanara)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vanara]
  - id: ancestral-heritage-vishkanya
    name: "Ancestral Heritage (Vishkanya)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vishkanya]
  - id: ancestral-heritage-vogel
    name: "Ancestral Heritage (Vogel)"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vogel]
---

# Ancestral Heritage

The blood of a non-human ancestor flows in your veins.

**Prerequisites**: [[rangoric-srd/ancestries/Human|Human]].

**Benefit**: Choose another humanoid ancestry. You count as both human and that ancestry for any effects related to ancestry. For example, if you choose [[rangoric-srd/ancestries/Dwarf|dwarf]], you are considered both a human and a dwarf for the purpose of taking traits, feats, how spells and magic items affect you, and so on.
