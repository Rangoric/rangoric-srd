---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Human|Human]]"
replaces: "bonus feat"
status: draft
pi-review: 2026-11-08
cards:
  - id: human-adoptive-parentage
    name: "Adoptive Parentage"
    tags: [ancestry-slot/human-bonus-feat]
    as-of-first: levels
    decks:
      - id: human-adoptive-parentage-ancestry
        name: "Adopting Ancestry"
        capacity:
          - tag: ancestry-choice/adoptive-parentage
            value: 1
  # One card per humanoid ancestry without the human subtype: its languages, and its weapon familiarity or the feat.
  - id: adoptive-parentage-catfolk
    name: "Adoptive Parentage (Catfolk)"
    short-name: "Catfolk"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [catfolk-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-changeling
    name: "Adoptive Parentage (Changeling)"
    short-name: "Changeling"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [changeling-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-dhampir
    name: "Adoptive Parentage (Dhampir)"
    short-name: "Dhampir"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [dhampir-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-dover
    name: "Adoptive Parentage (Dover)"
    short-name: "Dover"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [dover-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-drow
    name: "Adoptive Parentage (Drow)"
    short-name: "Drow"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [drow-languages, drow-weapon-familiarity]
  - id: adoptive-parentage-duergar
    name: "Adoptive Parentage (Duergar)"
    short-name: "Duergar"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [duergar-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-dwarf
    name: "Adoptive Parentage (Dwarf)"
    short-name: "Dwarf"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [dwarf-languages, dwarf-weapon-familiarity]
  - id: adoptive-parentage-elf
    name: "Adoptive Parentage (Elf)"
    short-name: "Elf"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [elf-languages, elf-weapon-familiarity]
  - id: adoptive-parentage-gillman
    name: "Adoptive Parentage (Gillman)"
    short-name: "Gillman"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [gillman-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-gnoll
    name: "Adoptive Parentage (Gnoll)"
    short-name: "Gnoll"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [gnoll-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-gnome
    name: "Adoptive Parentage (Gnome)"
    short-name: "Gnome"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [gnome-languages, gnome-weapon-familiarity]
  - id: adoptive-parentage-goblin
    name: "Adoptive Parentage (Goblin)"
    short-name: "Goblin"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [goblin-languages, goblin-weapon-familiarity]
  - id: adoptive-parentage-grippli
    name: "Adoptive Parentage (Grippli)"
    short-name: "Grippli"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [grippli-languages, grippli-weapon-familiarity]
  - id: adoptive-parentage-halfling
    name: "Adoptive Parentage (Halfling)"
    short-name: "Halfling"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [halfling-languages, halfling-weapon-familiarity]
  - id: adoptive-parentage-hobgoblin
    name: "Adoptive Parentage (Hobgoblin)"
    short-name: "Hobgoblin"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [hobgoblin-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-kitsune
    name: "Adoptive Parentage (Kitsune)"
    short-name: "Kitsune"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [kitsune-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-knuk
    name: "Adoptive Parentage (Knük)"
    short-name: "Knük"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [knuk-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-kobold
    name: "Adoptive Parentage (Kobold)"
    short-name: "Kobold"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [kobold-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-lizardfolk
    name: "Adoptive Parentage (Lizardfolk)"
    short-name: "Lizardfolk"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [lizardfolk-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-merfolk
    name: "Adoptive Parentage (Merfolk)"
    short-name: "Merfolk"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [merfolk-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-ogre
    name: "Adoptive Parentage (Ogre)"
    short-name: "Ogre"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [ogre-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-orc
    name: "Adoptive Parentage (Orc)"
    short-name: "Orc"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [orc-languages, orc-weapon-familiarity]
  - id: adoptive-parentage-picker
    name: "Adoptive Parentage (Picker)"
    short-name: "Picker"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [picker-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-ratfolk
    name: "Adoptive Parentage (Ratfolk)"
    short-name: "Ratfolk"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [ratfolk-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-strix
    name: "Adoptive Parentage (Strix)"
    short-name: "Strix"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [strix-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-svirfneblin
    name: "Adoptive Parentage (Svirfneblin)"
    short-name: "Svirfneblin"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [svirfneblin-languages, svirfneblin-weapon-familiarity]
  - id: adoptive-parentage-tengu
    name: "Adoptive Parentage (Tengu)"
    short-name: "Tengu"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [tengu-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-valco
    name: "Adoptive Parentage (Valco)"
    short-name: "Valco"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [valco-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-vanara
    name: "Adoptive Parentage (Vanara)"
    short-name: "Vanara"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [vanara-languages]
      - adoptive-parentage-feat
  - id: adoptive-parentage-vishkanya
    name: "Adoptive Parentage (Vishkanya)"
    short-name: "Vishkanya"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [vishkanya-languages, vishkanya-weapon-familiarity]
  - id: adoptive-parentage-vogel
    name: "Adoptive Parentage (Vogel)"
    short-name: "Vogel"
    tags: [ancestry-choice/adoptive-parentage]
    decks:
      - id: adoptive-parentage-traits
        name: "Ancestry Traits"
        cards: [vogel-languages]
      - adoptive-parentage-feat
decks:
  - id: adoptive-parentage-feat
    name: "Bonus Feat"
    granted: true # its prerequisites aren't asked
    capacity:
      - tag: ancestry-choice/adoptive-parentage-feat
        value: 1
---

# Adoptive Parentage

**Ancestry**: [[rangoric-srd/ancestries/Human|Human]]. **Replaces**: bonus feat.

Humans are sometimes orphaned and adopted by other ancestries. Choose one humanoid ancestry without the human subtype. You start play with that ancestry's languages and gain that ancestry's weapon familiarity ancestry trait (if any). If the ancestry does not have weapon familiarity, you gain either [[rangoric-srd/feats/Skill Focus|Skill Focus]] or [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] as a bonus feat that is appropriate for that ancestry instead.
