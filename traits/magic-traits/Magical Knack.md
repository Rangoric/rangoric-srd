---
srd-type: "trait"
section: "Traits"
trait-type: "magic"
tags: [trait-type/magic]
status: draft
pi-review: 2026-11-24
kind: "Magic trait"
summary: "Pick a class when you gain this trait—your caster level in that class gains a +2 trait bonus as long as this bonus doesn't raise your caster level above your current Hit Dice."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-magical-knack
    name: "Magical Knack"
    tags: [trait, trait-type/magic]
    decks:
      - id: trait-magical-knack-choice
        name: "Choice"
        capacity:
          - tag: trait-choice/magical-knack
            value: 1
  - id: trait-magical-knack-adept
    name: "Magical Knack (Adept)"
    short-name: "Adept"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Adept Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/adept, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-adept
      - on: Adept Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/adept, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-adept
        conditional-minimum: 2
  - id: trait-magical-knack-alchemist
    name: "Magical Knack (Alchemist)"
    short-name: "Alchemist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Alchemist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/alchemist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-alchemist
      - on: Alchemist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/alchemist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-alchemist
        conditional-minimum: 2
  - id: trait-magical-knack-antipaladin
    name: "Magical Knack (Antipaladin)"
    short-name: "Antipaladin"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Antipaladin Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/antipaladin, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-antipaladin
      - on: Antipaladin Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/antipaladin, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-antipaladin
        conditional-minimum: 2
  - id: trait-magical-knack-arcanist
    name: "Magical Knack (Arcanist)"
    short-name: "Arcanist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Arcanist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/arcanist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-arcanist
      - on: Arcanist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/arcanist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-arcanist
        conditional-minimum: 2
  - id: trait-magical-knack-bard
    name: "Magical Knack (Bard)"
    short-name: "Bard"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Bard Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/bard, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-bard
      - on: Bard Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/bard, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-bard
        conditional-minimum: 2
  - id: trait-magical-knack-bloodrager
    name: "Magical Knack (Bloodrager)"
    short-name: "Bloodrager"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Bloodrager Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/bloodrager, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-bloodrager
      - on: Bloodrager Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/bloodrager, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-bloodrager
        conditional-minimum: 2
  - id: trait-magical-knack-cleric
    name: "Magical Knack (Cleric)"
    short-name: "Cleric"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Cleric Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/cleric, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-cleric
      - on: Cleric Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/cleric, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-cleric
        conditional-minimum: 2
  - id: trait-magical-knack-druid
    name: "Magical Knack (Druid)"
    short-name: "Druid"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Druid Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/druid, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-druid
      - on: Druid Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/druid, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-druid
        conditional-minimum: 2
  - id: trait-magical-knack-hunter
    name: "Magical Knack (Hunter)"
    short-name: "Hunter"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Hunter Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/hunter, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-hunter
      - on: Hunter Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/hunter, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-hunter
        conditional-minimum: 2
  - id: trait-magical-knack-inquisitor
    name: "Magical Knack (Inquisitor)"
    short-name: "Inquisitor"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Inquisitor Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/inquisitor, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-inquisitor
      - on: Inquisitor Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/inquisitor, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-inquisitor
        conditional-minimum: 2
  - id: trait-magical-knack-investigator
    name: "Magical Knack (Investigator)"
    short-name: "Investigator"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Investigator Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/investigator, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-investigator
      - on: Investigator Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/investigator, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-investigator
        conditional-minimum: 2
  - id: trait-magical-knack-kineticist
    name: "Magical Knack (Kineticist)"
    short-name: "Kineticist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Kineticist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: class-level/kineticist
        conditional-when-query: query-magical-knack-room-kineticist
      - on: Kineticist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: class-level/kineticist
        conditional-when-query: query-magical-knack-room-kineticist
        conditional-minimum: 2
  - id: trait-magical-knack-magus
    name: "Magical Knack (Magus)"
    short-name: "Magus"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Magus Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/magus, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-magus
      - on: Magus Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/magus, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-magus
        conditional-minimum: 2
  - id: trait-magical-knack-medium
    name: "Magical Knack (Medium)"
    short-name: "Medium"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Medium Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/medium, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-medium
      - on: Medium Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/medium, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-medium
        conditional-minimum: 2
  - id: trait-magical-knack-mesmerist
    name: "Magical Knack (Mesmerist)"
    short-name: "Mesmerist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Mesmerist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/mesmerist, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-mesmerist
      - on: Mesmerist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/mesmerist, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-mesmerist
        conditional-minimum: 2
  - id: trait-magical-knack-occultist
    name: "Magical Knack (Occultist)"
    short-name: "Occultist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Occultist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/occultist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-occultist
      - on: Occultist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/occultist, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-occultist
        conditional-minimum: 2
  - id: trait-magical-knack-oracle
    name: "Magical Knack (Oracle)"
    short-name: "Oracle"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Oracle Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/oracle, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-oracle
      - on: Oracle Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/oracle, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-oracle
        conditional-minimum: 2
  - id: trait-magical-knack-paladin
    name: "Magical Knack (Paladin)"
    short-name: "Paladin"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Paladin Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/paladin, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-paladin
      - on: Paladin Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/paladin, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-paladin
        conditional-minimum: 2
  - id: trait-magical-knack-psychic
    name: "Magical Knack (Psychic)"
    short-name: "Psychic"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Psychic Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/psychic, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-psychic
      - on: Psychic Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/psychic, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-psychic
        conditional-minimum: 2
  - id: trait-magical-knack-ranger
    name: "Magical Knack (Ranger)"
    short-name: "Ranger"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Ranger Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/ranger, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-ranger
      - on: Ranger Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/ranger, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-ranger
        conditional-minimum: 2
  - id: trait-magical-knack-shaman
    name: "Magical Knack (Shaman)"
    short-name: "Shaman"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Shaman Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/shaman, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-shaman
      - on: Shaman Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/shaman, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-shaman
        conditional-minimum: 2
  - id: trait-magical-knack-skald
    name: "Magical Knack (Skald)"
    short-name: "Skald"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Skald Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/skald, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-skald
      - on: Skald Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/skald, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-skald
        conditional-minimum: 2
  - id: trait-magical-knack-sorcerer
    name: "Magical Knack (Sorcerer)"
    short-name: "Sorcerer"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Sorcerer Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/sorcerer, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-sorcerer
      - on: Sorcerer Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/sorcerer, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-sorcerer
        conditional-minimum: 2
  - id: trait-magical-knack-spiritualist
    name: "Magical Knack (Spiritualist)"
    short-name: "Spiritualist"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Spiritualist Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/spiritualist, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-spiritualist
      - on: Spiritualist Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/spiritualist, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-spiritualist
        conditional-minimum: 2
  - id: trait-magical-knack-summoner
    name: "Magical Knack (Summoner)"
    short-name: "Summoner"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Summoner Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/summoner, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-summoner
      - on: Summoner Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/summoner, spellcasting-ability/charisma]
        conditional-when-query: query-magical-knack-room-summoner
        conditional-minimum: 2
  - id: trait-magical-knack-warpriest
    name: "Magical Knack (Warpriest)"
    short-name: "Warpriest"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Warpriest Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/warpriest, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-warpriest
      - on: Warpriest Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/warpriest, spellcasting-ability/wisdom]
        conditional-when-query: query-magical-knack-room-warpriest
        conditional-minimum: 2
  - id: trait-magical-knack-witch
    name: "Magical Knack (Witch)"
    short-name: "Witch"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Witch Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/witch, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-witch
      - on: Witch Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/witch, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-witch
        conditional-minimum: 2
  - id: trait-magical-knack-wizard
    name: "Magical Knack (Wizard)"
    short-name: "Wizard"
    tags: [trait-choice/magical-knack]
    effects:
      - on: Wizard Caster Level
        type: trait
        magnitude: 1
        conditional-when-tags: [spellcasting/wizard, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-wizard
      - on: Wizard Caster Level
        type: trait
        magnitude: 2
        conditional-when-tags: [spellcasting/wizard, spellcasting-ability/intelligence]
        conditional-when-query: query-magical-knack-room-wizard
        conditional-minimum: 2
  - id: query-magical-knack-room # how far a class's caster level is below the character's Hit Dice, Magical Knack left out: its rows that give a caster level, and what every class's caster level adds
    name: "Magical Knack Room"
    tags: [query]
    params: [class, ability]
    steps:
      - count-cards-by-tags: [$class, $ability]
      - add-value: Caster Level
        best-of: [alchemical, competence, enhancement, inherent, insight, luck, morale, profane, sacred, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-negative-level-penalty
      - at-least: 0
      - multiply: -1
      - add-query: query-hit-dice
  - id: query-sorcerous-blood-levels # the levels Sorcerous Blood adds to a sorcerer's caster level (Half-Dragon Paragon)
    name: "Sorcerous Blood Levels"
    tags: [query]
    steps:
      - count-cards-by-template: half-dragon-paragon-sorcerous-blood
      - multiply-query: query-class-levels
        query-params:
          class: class-level/half-dragon-paragon
  - id: query-magical-knack-room-adept
    name: "Magical Knack Room (Adept)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/adept
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-alchemist
    name: "Magical Knack Room (Alchemist)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/alchemist
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-antipaladin
    name: "Magical Knack Room (Antipaladin)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/antipaladin
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-arcanist
    name: "Magical Knack Room (Arcanist)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/arcanist
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-bard
    name: "Magical Knack Room (Bard)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/bard
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-bloodrager
    name: "Magical Knack Room (Bloodrager)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/bloodrager
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-cleric
    name: "Magical Knack Room (Cleric)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/cleric
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-druid
    name: "Magical Knack Room (Druid)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/druid
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-hunter
    name: "Magical Knack Room (Hunter)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/hunter
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-inquisitor
    name: "Magical Knack Room (Inquisitor)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/inquisitor
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-investigator
    name: "Magical Knack Room (Investigator)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/investigator
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-kineticist
    name: "Magical Knack Room (Kineticist)"
    tags: [query]
    steps:
      - add-query: query-hit-dice
      - subtract-query: query-kineticist-level
      - subtract-query: query-negative-level-penalty
  - id: query-magical-knack-room-magus
    name: "Magical Knack Room (Magus)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/magus
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-medium
    name: "Magical Knack Room (Medium)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/medium
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-mesmerist
    name: "Magical Knack Room (Mesmerist)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/mesmerist
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-occultist
    name: "Magical Knack Room (Occultist)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/occultist
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-oracle
    name: "Magical Knack Room (Oracle)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/oracle
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-paladin
    name: "Magical Knack Room (Paladin)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/paladin
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-psychic
    name: "Magical Knack Room (Psychic)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/psychic
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-ranger
    name: "Magical Knack Room (Ranger)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/ranger
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-shaman
    name: "Magical Knack Room (Shaman)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/shaman
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-skald
    name: "Magical Knack Room (Skald)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/skald
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-sorcerer
    name: "Magical Knack Room (Sorcerer)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/sorcerer
          ability: spellcasting-ability/charisma
      - subtract-query: query-sorcerous-blood-levels # a half-dragon paragon adds to it without a row
  - id: query-magical-knack-room-spiritualist
    name: "Magical Knack Room (Spiritualist)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/spiritualist
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-summoner
    name: "Magical Knack Room (Summoner)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/summoner
          ability: spellcasting-ability/charisma
  - id: query-magical-knack-room-warpriest
    name: "Magical Knack Room (Warpriest)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/warpriest
          ability: spellcasting-ability/wisdom
  - id: query-magical-knack-room-witch
    name: "Magical Knack Room (Witch)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/witch
          ability: spellcasting-ability/intelligence
  - id: query-magical-knack-room-wizard
    name: "Magical Knack Room (Wizard)"
    tags: [query]
    steps:
      - add-query: query-magical-knack-room
        query-params:
          class: spellcasting/wizard
          ability: spellcasting-ability/intelligence
---

# Magical Knack

_[[rangoric-srd/traits/Character Traits#Magic Traits|Magic trait]]_

You were raised, either wholly or in part, by a magical creature, either after it found you abandoned in the woods or because your parents often left you in the care of a magical minion. This constant exposure to magic has made its mysteries easy for you to understand, even when you turn your mind to other devotions and tasks. Pick a class when you gain this trait—your caster level in that class gains a +2 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] as long as this bonus doesn't raise your caster level above your current Hit Dice.
