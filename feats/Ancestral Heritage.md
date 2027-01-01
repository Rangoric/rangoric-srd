---
srd-type: "feat"
section: "Feats"
prerequisites: "Human."
status: draft
pi-review: 2026-11-10
tags: [ancestry-feat]
kind: "Ancestry feat"
summary: "Choose another humanoid ancestry. You count as both human and that ancestry for any effects related to ancestry."
cssclasses: [srd-card, srd-feat]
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
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/catfolk, creature-type/humanoid, creature-subtype/catfolk]
  - id: ancestral-heritage-changeling
    name: "Ancestral Heritage (Changeling)"
    short-name: "Changeling"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/changeling, creature-type/humanoid, creature-subtype/changeling]
  - id: ancestral-heritage-deep-one-hybrid
    name: "Ancestral Heritage (Deep One Hybrid)"
    short-name: "Deep One Hybrid"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/deep-one-hybrid, creature-type/humanoid, creature-subtype/human, creature-subtype/deep-one]
  - id: ancestral-heritage-dhampir
    name: "Ancestral Heritage (Dhampir)"
    short-name: "Dhampir"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dhampir, creature-type/humanoid, creature-subtype/dhampir]
  - id: ancestral-heritage-dover
    name: "Ancestral Heritage (Dover)"
    short-name: "Dover"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dover, creature-type/humanoid, creature-subtype/canine]
  - id: ancestral-heritage-drow
    name: "Ancestral Heritage (Drow)"
    short-name: "Drow"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/drow, creature-type/humanoid, creature-subtype/elf]
  - id: ancestral-heritage-duergar
    name: "Ancestral Heritage (Duergar)"
    short-name: "Duergar"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/duergar, creature-type/humanoid, creature-subtype/dwarf]
  - id: ancestral-heritage-dwarf
    name: "Ancestral Heritage (Dwarf)"
    short-name: "Dwarf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/dwarf, creature-type/humanoid, creature-subtype/dwarf]
  - id: ancestral-heritage-elf
    name: "Ancestral Heritage (Elf)"
    short-name: "Elf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/elf, creature-type/humanoid, creature-subtype/elf]
  - id: ancestral-heritage-gillman
    name: "Ancestral Heritage (Gillman)"
    short-name: "Gillman"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gillman, creature-type/humanoid, creature-subtype/aquatic]
  - id: ancestral-heritage-gnoll
    name: "Ancestral Heritage (Gnoll)"
    short-name: "Gnoll"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnoll, creature-type/humanoid, creature-subtype/gnoll]
  - id: ancestral-heritage-gnome
    name: "Ancestral Heritage (Gnome)"
    short-name: "Gnome"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/gnome, creature-type/humanoid, creature-subtype/gnome]
  - id: ancestral-heritage-goblin
    name: "Ancestral Heritage (Goblin)"
    short-name: "Goblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/goblin, creature-type/humanoid, creature-subtype/goblinoid]
  - id: ancestral-heritage-grippli
    name: "Ancestral Heritage (Grippli)"
    short-name: "Grippli"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/grippli, creature-type/humanoid, creature-subtype/grippli]
  - id: ancestral-heritage-half-elf
    name: "Ancestral Heritage (Half-Elf)"
    short-name: "Half-Elf"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-elf, creature-type/humanoid, creature-subtype/elf, creature-subtype/human]
  - id: ancestral-heritage-half-orc
    name: "Ancestral Heritage (Half-Orc)"
    short-name: "Half-Orc"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/half-orc, creature-type/humanoid, creature-subtype/human, creature-subtype/orc]
  - id: ancestral-heritage-halfling
    name: "Ancestral Heritage (Halfling)"
    short-name: "Halfling"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/halfling, creature-type/humanoid, creature-subtype/halfling]
  - id: ancestral-heritage-hobgoblin
    name: "Ancestral Heritage (Hobgoblin)"
    short-name: "Hobgoblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/hobgoblin, creature-type/humanoid, creature-subtype/goblinoid]
  - id: ancestral-heritage-kitsune
    name: "Ancestral Heritage (Kitsune)"
    short-name: "Kitsune"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kitsune, creature-type/humanoid, creature-subtype/kitsune, creature-subtype/shapechanger]
  - id: ancestral-heritage-knuk
    name: "Ancestral Heritage (Knük)"
    short-name: "Knük"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/knuk, creature-type/humanoid, creature-subtype/feline]
  - id: ancestral-heritage-kobold
    name: "Ancestral Heritage (Kobold)"
    short-name: "Kobold"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/kobold, creature-type/humanoid, creature-subtype/reptilian]
  - id: ancestral-heritage-lizardfolk
    name: "Ancestral Heritage (Lizardfolk)"
    short-name: "Lizardfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/lizardfolk, creature-type/humanoid, creature-subtype/reptilian]
  - id: ancestral-heritage-merfolk
    name: "Ancestral Heritage (Merfolk)"
    short-name: "Merfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/merfolk, creature-type/humanoid, creature-subtype/aquatic]
  - id: ancestral-heritage-ogre
    name: "Ancestral Heritage (Ogre)"
    short-name: "Ogre"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ogre, creature-type/humanoid, creature-subtype/giant]
  - id: ancestral-heritage-orc
    name: "Ancestral Heritage (Orc)"
    short-name: "Orc"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/orc, creature-type/humanoid, creature-subtype/orc]
  - id: ancestral-heritage-picker
    name: "Ancestral Heritage (Picker)"
    short-name: "Picker"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/picker, creature-type/humanoid, creature-subtype/reptilian]
  - id: ancestral-heritage-ratfolk
    name: "Ancestral Heritage (Ratfolk)"
    short-name: "Ratfolk"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/ratfolk, creature-type/humanoid, creature-subtype/ratfolk]
  - id: ancestral-heritage-strix
    name: "Ancestral Heritage (Strix)"
    short-name: "Strix"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/strix, creature-type/humanoid, creature-subtype/strix]
  - id: ancestral-heritage-svirfneblin
    name: "Ancestral Heritage (Svirfneblin)"
    short-name: "Svirfneblin"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/svirfneblin, creature-type/humanoid, creature-subtype/gnome]
  - id: ancestral-heritage-tengu
    name: "Ancestral Heritage (Tengu)"
    short-name: "Tengu"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/tengu, creature-type/humanoid, creature-subtype/tengu]
  - id: ancestral-heritage-valco
    name: "Ancestral Heritage (Valco)"
    short-name: "Valco"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/valco, creature-type/humanoid, creature-subtype/caprine]
  - id: ancestral-heritage-vanara
    name: "Ancestral Heritage (Vanara)"
    short-name: "Vanara"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vanara, creature-type/humanoid, creature-subtype/vanara]
  - id: ancestral-heritage-vishkanya
    name: "Ancestral Heritage (Vishkanya)"
    short-name: "Vishkanya"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vishkanya, creature-type/humanoid, creature-subtype/vishkanya]
  - id: ancestral-heritage-vogel
    name: "Ancestral Heritage (Vogel)"
    short-name: "Vogel"
    tags: [ancestry-choice/ancestral-heritage, counts-as-ancestry/vogel, creature-type/humanoid, creature-subtype/avian]
---

# Ancestral Heritage

_Ancestry feat_

- **Prerequisites** [[rangoric-srd/ancestries/Human|Human]]

The blood of a non-human ancestor flows in your veins.

**Benefit**: Choose another humanoid ancestry. You count as both human and that ancestry for any effects related to ancestry. For example, if you choose [[rangoric-srd/ancestries/Dwarf|dwarf]], you are considered both a human and a dwarf for the purpose of taking traits, feats, how spells and magic items affect you, and so on.
