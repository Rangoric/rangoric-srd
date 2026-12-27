---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-11-28
tags: [flavor, knowledge]
cards:
  - id: query-skill-background-trained
    name: "Background Trained"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-background-lore-untrained-use # asked with a lore subject only (its rank card is tagged knowledge): 0 holds the check to common knowledge
    name: "Background Lore Untrained Use"
    tags: [query]
    params: [skill]
    steps:
      - add-query: query-skill-background-trained
        query-params:
          skill: $skill
      - add-value: [Background Lore Untrained Use, Knowledge Untrained Use]
        best-of: [base]
      - at-most: 1
  - id: query-skill-background-lore-usable-untrained # 1 when a feature lets the character use lore subjects untrained, ranks or not
    name: "Background Lore Usable Untrained"
    tags: [query]
    steps:
      - add-value: Background Lore Untrained Use
        best-of: [base]
      - at-most: 1
  - id: query-skill-background-class-bonus
    name: "Background Class Skill Bonus"
    tags: [query]
    params: [skill]
    steps:
      - add-query: query-skill-background-trained
        query-params:
          skill: $skill
      - multiply: 3
  - id: query-skill-background-ability
    name: "Background Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-background
    name: "Background"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-value: Background
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-background-ability
      - add-query: query-skill-background-class-bonus
        query-params:
          skill: $skill
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-background-subjects
    name: "Background Subjects"
    tags: [query]
    find:
      - cards-by-tags: skill-subject/background
  - id: class-skill-background
    name: "Class Skill: Background"
    tags: [flavor-class-skill]
    effects:
      - on: Background (armorsmithing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (basketweaving)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (blacksmithing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (bookbinding)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (bowmaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (calligraphy)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (candlemaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (carpentry)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (clockmaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (cobbling)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (cook)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (dreamweaving)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (gemcutting)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (glassblowing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (gunsmithing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (instrument making)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (jewelcrafting)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (leatherworking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (locksmithing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (mirrormaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (origami)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (painting)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (pottery)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (puppetmaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (ropemaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (sculpting)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (shipmaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (siegecraft)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (stonemasonry)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (tailoring)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (tattooing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (trapmaking)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (weaponsmithing)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (weaving)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (accountant)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (apothecary)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (architect)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (barkeep)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (barrister)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (beekeeper)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (brewer)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (courtesan)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (driver)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (drover)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (educator)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (falconer)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (farmer)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (fisherman)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (fortune-teller)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (gambler)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (gardener)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (herbalist)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (librarian)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (medium)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (merchant)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (midwife)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (miner)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (sailor)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (scribe)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (showman)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (siege engineer)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (soldier)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (torturer)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (trapper)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (astrology)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (dragons)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (fey)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (folk tales)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (heraldry)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (poisons)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (runes)
        type: flavor-class-skill
        magnitude: 2
  - id: class-skill-background-lore
    name: "Class Skill: Background lore subjects"
    effects:
      - on: Background (astrology)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (dragons)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (fey)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (folk tales)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (heraldry)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (poisons)
        type: flavor-class-skill
        magnitude: 2
      - on: Background (runes)
        type: flavor-class-skill
        magnitude: 2
  - id: background-armorsmithing-rank
    name: "Background (armorsmithing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-armorsmithing-rank
        minimum: 1
    on: Background (armorsmithing)
    type: ranks
    magnitude: 1
  - id: background-basketweaving-rank
    name: "Background (basketweaving) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-basketweaving-rank
        minimum: 1
    on: Background (basketweaving)
    type: ranks
    magnitude: 1
  - id: background-blacksmithing-rank
    name: "Background (blacksmithing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-blacksmithing-rank
        minimum: 1
    on: Background (blacksmithing)
    type: ranks
    magnitude: 1
  - id: background-bookbinding-rank
    name: "Background (bookbinding) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-bookbinding-rank
        minimum: 1
    on: Background (bookbinding)
    type: ranks
    magnitude: 1
  - id: background-bowmaking-rank
    name: "Background (bowmaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-bowmaking-rank
        minimum: 1
    on: Background (bowmaking)
    type: ranks
    magnitude: 1
  - id: background-calligraphy-rank
    name: "Background (calligraphy) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-calligraphy-rank
        minimum: 1
    on: Background (calligraphy)
    type: ranks
    magnitude: 1
  - id: background-candlemaking-rank
    name: "Background (candlemaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-candlemaking-rank
        minimum: 1
    on: Background (candlemaking)
    type: ranks
    magnitude: 1
  - id: background-carpentry-rank
    name: "Background (carpentry) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-carpentry-rank
        minimum: 1
    on: Background (carpentry)
    type: ranks
    magnitude: 1
  - id: background-clockmaking-rank
    name: "Background (clockmaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-clockmaking-rank
        minimum: 1
    on: Background (clockmaking)
    type: ranks
    magnitude: 1
  - id: background-cobbling-rank
    name: "Background (cobbling) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-cobbling-rank
        minimum: 1
    on: Background (cobbling)
    type: ranks
    magnitude: 1
  - id: background-cook-rank
    name: "Background (cook) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-cook-rank
        minimum: 1
    on: Background (cook)
    type: ranks
    magnitude: 1
  - id: background-dreamweaving-rank
    name: "Background (dreamweaving) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-dreamweaving-rank
        minimum: 1
    on: Background (dreamweaving)
    type: ranks
    magnitude: 1
  - id: background-gemcutting-rank
    name: "Background (gemcutting) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-gemcutting-rank
        minimum: 1
    on: Background (gemcutting)
    type: ranks
    magnitude: 1
  - id: background-glassblowing-rank
    name: "Background (glassblowing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-glassblowing-rank
        minimum: 1
    on: Background (glassblowing)
    type: ranks
    magnitude: 1
  - id: background-gunsmithing-rank
    name: "Background (gunsmithing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-gunsmithing-rank
        minimum: 1
    on: Background (gunsmithing)
    type: ranks
    magnitude: 1
  - id: background-instrument-making-rank
    name: "Background (instrument making) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-instrument-making-rank
        minimum: 1
    on: Background (instrument making)
    type: ranks
    magnitude: 1
  - id: background-jewelcrafting-rank
    name: "Background (jewelcrafting) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-jewelcrafting-rank
        minimum: 1
    on: Background (jewelcrafting)
    type: ranks
    magnitude: 1
  - id: background-leatherworking-rank
    name: "Background (leatherworking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-leatherworking-rank
        minimum: 1
    on: Background (leatherworking)
    type: ranks
    magnitude: 1
  - id: background-locksmithing-rank
    name: "Background (locksmithing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-locksmithing-rank
        minimum: 1
    on: Background (locksmithing)
    type: ranks
    magnitude: 1
  - id: background-mirrormaking-rank
    name: "Background (mirrormaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-mirrormaking-rank
        minimum: 1
    on: Background (mirrormaking)
    type: ranks
    magnitude: 1
  - id: background-origami-rank
    name: "Background (origami) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-origami-rank
        minimum: 1
    on: Background (origami)
    type: ranks
    magnitude: 1
  - id: background-painting-rank
    name: "Background (painting) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-painting-rank
        minimum: 1
    on: Background (painting)
    type: ranks
    magnitude: 1
  - id: background-pottery-rank
    name: "Background (pottery) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-pottery-rank
        minimum: 1
    on: Background (pottery)
    type: ranks
    magnitude: 1
  - id: background-puppetmaking-rank
    name: "Background (puppetmaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-puppetmaking-rank
        minimum: 1
    on: Background (puppetmaking)
    type: ranks
    magnitude: 1
  - id: background-ropemaking-rank
    name: "Background (ropemaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-ropemaking-rank
        minimum: 1
    on: Background (ropemaking)
    type: ranks
    magnitude: 1
  - id: background-sculpting-rank
    name: "Background (sculpting) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-sculpting-rank
        minimum: 1
    on: Background (sculpting)
    type: ranks
    magnitude: 1
  - id: background-shipmaking-rank
    name: "Background (shipmaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-shipmaking-rank
        minimum: 1
    on: Background (shipmaking)
    type: ranks
    magnitude: 1
  - id: background-siegecraft-rank
    name: "Background (siegecraft) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-siegecraft-rank
        minimum: 1
    on: Background (siegecraft)
    type: ranks
    magnitude: 1
  - id: background-stonemasonry-rank
    name: "Background (stonemasonry) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-stonemasonry-rank
        minimum: 1
    on: Background (stonemasonry)
    type: ranks
    magnitude: 1
  - id: background-tailoring-rank
    name: "Background (tailoring) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-tailoring-rank
        minimum: 1
    on: Background (tailoring)
    type: ranks
    magnitude: 1
  - id: background-tattooing-rank
    name: "Background (tattooing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-tattooing-rank
        minimum: 1
    on: Background (tattooing)
    type: ranks
    magnitude: 1
  - id: background-trapmaking-rank
    name: "Background (trapmaking) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-trapmaking-rank
        minimum: 1
    on: Background (trapmaking)
    type: ranks
    magnitude: 1
  - id: background-weaponsmithing-rank
    name: "Background (weaponsmithing) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-weaponsmithing-rank
        minimum: 1
    on: Background (weaponsmithing)
    type: ranks
    magnitude: 1
  - id: background-weaving-rank
    name: "Background (weaving) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/artisan, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-weaving-rank
        minimum: 1
    on: Background (weaving)
    type: ranks
    magnitude: 1
  - id: background-accountant-rank
    name: "Background (accountant) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-accountant-rank
        minimum: 1
    on: Background (accountant)
    type: ranks
    magnitude: 1
  - id: background-apothecary-rank
    name: "Background (apothecary) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-apothecary-rank
        minimum: 1
    on: Background (apothecary)
    type: ranks
    magnitude: 1
  - id: background-architect-rank
    name: "Background (architect) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-architect-rank
        minimum: 1
    on: Background (architect)
    type: ranks
    magnitude: 1
  - id: background-barkeep-rank
    name: "Background (barkeep) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-barkeep-rank
        minimum: 1
    on: Background (barkeep)
    type: ranks
    magnitude: 1
  - id: background-barrister-rank
    name: "Background (barrister) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-barrister-rank
        minimum: 1
    on: Background (barrister)
    type: ranks
    magnitude: 1
  - id: background-beekeeper-rank
    name: "Background (beekeeper) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-beekeeper-rank
        minimum: 1
    on: Background (beekeeper)
    type: ranks
    magnitude: 1
  - id: background-brewer-rank
    name: "Background (brewer) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-brewer-rank
        minimum: 1
    on: Background (brewer)
    type: ranks
    magnitude: 1
  - id: background-courtesan-rank
    name: "Background (courtesan) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-courtesan-rank
        minimum: 1
    on: Background (courtesan)
    type: ranks
    magnitude: 1
  - id: background-driver-rank
    name: "Background (driver) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-driver-rank
        minimum: 1
    on: Background (driver)
    type: ranks
    magnitude: 1
  - id: background-drover-rank
    name: "Background (drover) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-drover-rank
        minimum: 1
    on: Background (drover)
    type: ranks
    magnitude: 1
  - id: background-educator-rank
    name: "Background (educator) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-educator-rank
        minimum: 1
    on: Background (educator)
    type: ranks
    magnitude: 1
  - id: background-falconer-rank
    name: "Background (falconer) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-falconer-rank
        minimum: 1
    on: Background (falconer)
    type: ranks
    magnitude: 1
  - id: background-farmer-rank
    name: "Background (farmer) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-farmer-rank
        minimum: 1
    on: Background (farmer)
    type: ranks
    magnitude: 1
  - id: background-fisherman-rank
    name: "Background (fisherman) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-fisherman-rank
        minimum: 1
    on: Background (fisherman)
    type: ranks
    magnitude: 1
  - id: background-fortune-teller-rank
    name: "Background (fortune-teller) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-fortune-teller-rank
        minimum: 1
    on: Background (fortune-teller)
    type: ranks
    magnitude: 1
  - id: background-gambler-rank
    name: "Background (gambler) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-gambler-rank
        minimum: 1
    on: Background (gambler)
    type: ranks
    magnitude: 1
  - id: background-gardener-rank
    name: "Background (gardener) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-gardener-rank
        minimum: 1
    on: Background (gardener)
    type: ranks
    magnitude: 1
  - id: background-herbalist-rank
    name: "Background (herbalist) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-herbalist-rank
        minimum: 1
    on: Background (herbalist)
    type: ranks
    magnitude: 1
  - id: background-librarian-rank
    name: "Background (librarian) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-librarian-rank
        minimum: 1
    on: Background (librarian)
    type: ranks
    magnitude: 1
  - id: background-medium-rank
    name: "Background (medium) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-medium-rank
        minimum: 1
    on: Background (medium)
    type: ranks
    magnitude: 1
  - id: background-merchant-rank
    name: "Background (merchant) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-merchant-rank
        minimum: 1
    on: Background (merchant)
    type: ranks
    magnitude: 1
  - id: background-midwife-rank
    name: "Background (midwife) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-midwife-rank
        minimum: 1
    on: Background (midwife)
    type: ranks
    magnitude: 1
  - id: background-miner-rank
    name: "Background (miner) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-miner-rank
        minimum: 1
    on: Background (miner)
    type: ranks
    magnitude: 1
  - id: background-sailor-rank
    name: "Background (sailor) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-sailor-rank
        minimum: 1
    on: Background (sailor)
    type: ranks
    magnitude: 1
  - id: background-scribe-rank
    name: "Background (scribe) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-scribe-rank
        minimum: 1
    on: Background (scribe)
    type: ranks
    magnitude: 1
  - id: background-showman-rank
    name: "Background (showman) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-showman-rank
        minimum: 1
    on: Background (showman)
    type: ranks
    magnitude: 1
  - id: background-siege-engineer-rank
    name: "Background (siege engineer) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-siege-engineer-rank
        minimum: 1
    on: Background (siege engineer)
    type: ranks
    magnitude: 1
  - id: background-soldier-rank
    name: "Background (soldier) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/militia-veteran, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-soldier-rank
        minimum: 1
    on: Background (soldier)
    type: ranks
    magnitude: 1
  - id: background-torturer-rank
    name: "Background (torturer) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-torturer-rank
        minimum: 1
    on: Background (torturer)
    type: ranks
    magnitude: 1
  - id: background-trapper-rank
    name: "Background (trapper) Rank"
    tags: [skill-rank, flavor, skill-subject/background, trait-skill/mentored, trait-skill/simple-disciple]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-trapper-rank
        minimum: 1
    on: Background (trapper)
    type: ranks
    magnitude: 1
  - id: background-astrology-rank
    name: "Background (astrology) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-astrology-rank
        minimum: 1
    on: Background (astrology)
    type: ranks
    magnitude: 1
  - id: background-dragons-rank
    name: "Background (dragons) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-dragons-rank
        minimum: 1
    on: Background (dragons)
    type: ranks
    magnitude: 1
  - id: background-fey-rank
    name: "Background (fey) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-fey-rank
        minimum: 1
    on: Background (fey)
    type: ranks
    magnitude: 1
  - id: background-folk-tales-rank
    name: "Background (folk tales) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-folk-tales-rank
        minimum: 1
    on: Background (folk tales)
    type: ranks
    magnitude: 1
  - id: background-heraldry-rank
    name: "Background (heraldry) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-heraldry-rank
        minimum: 1
    on: Background (heraldry)
    type: ranks
    magnitude: 1
  - id: background-poisons-rank
    name: "Background (poisons) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-poisons-rank
        minimum: 1
    on: Background (poisons)
    type: ranks
    magnitude: 1
  - id: background-runes-rank
    name: "Background (runes) Rank"
    tags: [skill-rank, flavor, skill-subject/background, knowledge]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: background-runes-rank
        minimum: 1
    on: Background (runes)
    type: ranks
    magnitude: 1
---

# Background

Background covers what a character knows and does outside adventuring: a craft they make things with, a profession they can work at, or a subject they know well. Each subject is its own skill, written with the subject in brackets, such as Background (weaponsmithing), Background (sailor) or Background (heraldry), and each has its own ranks. A subject is a craft when its main purpose is to make a thing, a profession when its main purpose is being a thing (knowing how to work as that job), and lore when it is knowing about something. Cooking makes food, so Background (cook) covers a cook's craft; a cook who runs a kitchen for a living knows the profession too. The kinds overlap, and that's fine: a subject says how a character acts and what they can do. Background is a Flavor skill (see [[rangoric-srd/skills/Skills Overview#^flavor-skills|Flavor Skills]]).

## Subjects

Every subject the SRD uses is listed here. A new subject goes on the list with a short description; use the nearest listed subject when one fits.

### Crafts

- **armorsmithing**: making armor and shields
- **basketweaving**: weaving baskets, mats and wicker
- **blacksmithing**: working iron and steel into tools, fittings and hardware
- **bookbinding**: binding pages into books and making covers
- **bowmaking**: making bows, arrows and bolts
- **calligraphy**: fine handwriting, illumination and decorated documents
- **candlemaking**: making candles, tapers and soap from wax and tallow
- **carpentry**: building in wood, from furniture and carts to houses and frames
- **clockmaking**: making clocks, gears and small clockwork devices
- **cobbling**: making and mending shoes and boots
- **cook**: preparing food and drink, from camp meals to feasts
- **dreamweaving**: shaping the stuff of dreams (a dream creature's art)
- **gemcutting**: cutting and polishing gems
- **glassblowing**: making glass, bottles, lenses and windows
- **gunsmithing**: making and repairing firearms
- **instrument making**: making musical instruments
- **jewelcrafting**: setting gems and making jewelry
- **leatherworking**: tanning hides and making leather goods
- **locksmithing**: making locks and keys
- **mirrormaking**: making mirrors
- **origami**: folding paper into shapes
- **painting**: painting pictures, portraits and decoration
- **pottery**: shaping and firing clay
- **puppetmaking**: making puppets and marionettes
- **ropemaking**: making rope, cord and nets
- **sculpting**: carving or modeling figures in stone, wood, clay, bone or ivory
- **shipmaking**: building boats and ships
- **siegecraft**: building siege engines
- **stonemasonry**: cutting and laying stone
- **tailoring**: making clothing
- **tattooing**: inking designs into skin
- **trapmaking**: building mechanical traps
- **weaponsmithing**: making weapons
- **weaving**: weaving cloth, from thread to bolts of fabric

### Professions

- **accountant**: keeping books and accounts
- **apothecary**: preparing and selling medicines
- **architect**: designing buildings and overseeing their building
- **barkeep**: running a bar, tavern or inn, or serving in one
- **barrister**: pleading cases before a court
- **beekeeper**: keeping bees for honey and wax
- **brewer**: brewing beer and ale
- **courtesan**: companionship, charm and court manners for hire
- **driver**: driving carts, wagons and carriages
- **drover**: herding livestock over long distances
- **educator**: teaching students
- **falconer**: keeping and flying hunting birds
- **farmer**: working the land and raising crops and livestock
- **fisherman**: catching fish with nets, lines and traps
- **fortune-teller**: reading omens and telling fortunes, often for pay
- **gambler**: making a living at games of chance
- **gardener**: tending gardens and grounds
- **herbalist**: gathering and using plants of every kind
- **librarian**: keeping and finding books and records
- **medium**: speaking with spirits for clients
- **merchant**: buying and selling goods
- **midwife**: delivering babies and tending mothers
- **miner**: digging for ore and stone
- **sailor**: working a ship, its rigging and its course
- **scribe**: writing, copying and keeping documents and records
- **showman**: putting on shows and drawing crowds
- **siege engineer**: crewing and aiming siege engines
- **soldier**: soldiering: drill, camp life and the chain of command
- **torturer**: extracting information and confessions by pain
- **trapper**: trapping animals for fur and food

### Lore

- **astrology**: the movements of the stars and constellations, the seasons in which each star rises and sets, birth signs, and reading the sky for good and bad days. It's what the astrologers of [[rangoric-srd/rules/star magic/Star Magic|star magic]] study.
- **dragons**: dragons, their kinds, lairs and hoards, and the history of [[rangoric-srd/rules/dragon-magic/Dragon Magic|dragon magic]]. It identifies dragons.
- **fey**: fey creatures and their courts, customs, bargains and weaknesses, the fey realm, and the places where it touches the world. A DC 15 check tells you whether a place is apt to be used as a [[rangoric-srd/rules/Fey Roads and Doorways#Doorways|doorway]] into the fey realm. It identifies fey, as Nature does.
- **folk tales**: the folklore and myths of one people or region, and where its uncommon place names come from.
- **heraldry**: coats of arms, noble houses, their lines and their badges
- **poisons**: poisons, their sources, signs and antidotes
- **runes**: the twenty-four runes of [[rangoric-srd/class-options/runes/Rune Magic|rune magic]], what each means, and how they are learned and inscribed.

## Making Things

**Check**: You can practice your trade and make a decent living, earning about half your check result in gold pieces per week of dedicated work. You know how to use the tools of your trade, how to perform the craft’s daily tasks, how to supervise untrained helpers, and how to handle common problems. (Untrained laborers and assistants earn an average of 1 silver piece per day.)

The basic function of a craft Background, however, is to allow you to make an item of the appropriate type. The DC depends on the complexity of the item to be created. The item’s price and DC determine how long it takes to make, and its price the cost of raw materials, as [[rangoric-srd/rules/Crafting|Crafting]] describes.

In some cases, the fabricate spell can be used to achieve the results of a Background check with no actual check involved. However, you must make an appropriate Background check when using the spell to make articles requiring a high degree of craftsmanship.

A successful Background check related to woodworking in conjunction with the casting of the ironwood spell enables you to make wooden items that have the strength of steel.

When casting the spell minor creation, you must succeed on an appropriate Background check to make a complex item.

All crafts require [[rangoric-srd/equipment/gear/Artisan's Tools|artisan’s tools]] to give the best chance of success: improvised tools make the check harder, and masterwork tools make it easier.

You make an item following the [[rangoric-srd/rules/Crafting|Crafting]] rules, with the making DC from the table below.

_Creating Masterwork Items_: You can make a masterwork item—a weapon, suit of armor, shield, or tool that conveys a bonus on its use through its exceptional craftsmanship, not through being magical. Its masterwork component costs 300 gp for a weapon or 150 gp for a suit of armor or a shield; see [[rangoric-srd/rules/Crafting#^crafting-masterwork|Crafting]] for making one.

_Repairing Items_: You can repair an item; see [[rangoric-srd/rules/Crafting#^crafting-repairing|Crafting]].

When you use a craft Background to make a particular sort of item, the DC for checks involving the creation of that item are typically as given on the following table.

| Item                                                              | Subject        | Making DC         |
| ----------------------------------------------------------------- | -------------- | ----------------- |
| Armor or shield                                                   | Armorsmithing  | 10 + AC bonus     |
| Longbow or shortbow                                               | Bowmaking      | 12                |
| Composite longbow or composite shortbow                           | Bowmaking      | 15                |
| Composite longbow or composite shortbow with high strength rating | Bowmaking      | 15 + (2 × rating) |
| Crossbow                                                          | Weaponsmithing | 15                |
| Simple melee or thrown weapon                                     | Weaponsmithing | 12                |
| Martial melee or thrown weapon                                    | Weaponsmithing | 15                |
| Exotic melee or thrown weapon                                     | Weaponsmithing | 18                |
| Mechanical trap                                                   | Trapmaking     | Varies (1)        |
| Very simple item (wooden spoon)                                   | Varies         | 5                 |
| Typical item (iron pot)                                           | Varies         | 10                |
| High-quality item (bell)                                          | Varies         | 15                |
| Complex or superior item (lock)                                   | Varies         | 20                |

1 _Traps have their own rules for construction._

**Action**: Does not apply. Background checks to make things are made each crafting session ([[rangoric-srd/rules/Crafting#Sessions|Crafting]]).

**Try Again**: Yes; see [[rangoric-srd/rules/Crafting#Failing|Crafting]] for what a failed check costs.

**Special**: Dwarves are better at Background checks related to stone or metal; see the [[rangoric-srd/ancestries/Dwarf|dwarf]].

Antitoxin and other remedies are made with [[rangoric-srd/skills/Medicine|Medicine]] instead.

Alchemical items are made with [[rangoric-srd/skills/Alchemy|Alchemy]] instead.

To make an item faster, raise its DC ([[rangoric-srd/rules/Crafting#^crafting-working-faster|Working Faster]]).

## Working at a Profession

Herbalist, apothecary and brewer are among the professions the [[rangoric-srd/rules/alchemy-and-herbalism/Alchemy and Herbalism|alchemy and herbalism]] rules use: Background (herbalist) covers all uses of plants, and Background (apothecary) their medicinal part.

**Check**: You can practice your trade and make a decent living, earning about half your Background check result in gold pieces per week of dedicated work. You know how to use the tools of your trade, how to perform the profession’s daily tasks, how to supervise helpers, and how to handle common problems.

**Action**: Not applicable. A single check generally represents a week of work.

**Try Again**: Varies. An attempt to use a profession Background to earn an income cannot be retried. You are stuck with whatever weekly wage your check result brought you. Another check may be made after a week to determine a new income for the next period of time. An attempt to accomplish some specific task can usually be retried.

**Untrained**: Untrained laborers and assistants (that is, characters without any ranks in a profession Background) earn an average of 1 silver piece per day.

## Knowing a Subject

A lore subject has to be narrow, far narrower than the Knowledge skill it sits inside. A good test is whether one person could know nearly everything about it. Heraldry, one city, one guild or one sport are narrow enough; cities, monsters or magic are not. A broad field such as [[rangoric-srd/skills/Society|Society]] covers a lore subject and much more besides. Background is how a character with only a spare point or two can still be the one who knows about it.

**Check**: Background checks about a lore subject work like any Knowledge check; see [[rangoric-srd/skills/Knowledge|Knowledge]] for the DCs, the action, trying again and untrained checks. Most questions about a narrow subject don’t get harder as you go up in level.

A lore subject about one kind of creature (dragons, undead, the giants of one range) can be used to identify creatures of that kind, as a Knowledge skill can.

A lore subject is a Knowledge skill: it counts wherever a rule says "any Knowledge skill". Craft and profession subjects aren't.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

### Making

**5 Ranks**: A successful check makes 50% more progress.

**10 Ranks**: You do not ruin any of your raw materials unless you fail a check by 10 or more.

**15 Ranks**: A successful check makes 100% more progress, instead of 50%.

**20 Ranks**: You can craft magic armor, magic weapons, magic rings, and wondrous items that fall under your craft subject using the normal rules for making things.

### Working

**5 Ranks**: When using Background checks to earn income, you earn gold pieces equal to the result of your check each week.

**10 Ranks**: When attempting Background checks with a profession, you can [[rangoric-srd/rules/Basics#Fortune and Misfortune|roll twice and take the better result]]. When answering questions about your profession, you can always take 10.

**15 Ranks**: You can attempt checks to earn income once per day instead of once per week.

**20 Ranks**: When attempting Background checks with a profession, you can choose to roll once instead of twice. If you do and the result of the roll is less than 10, replace it with 10. When answering questions about your profession, you can always take 20.

### Knowing

Lore subjects use the Knowledge skills' unlocks, in [[rangoric-srd/skills/Knowledge#Unlocks|Knowledge]].
