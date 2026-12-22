---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-11-30
cards:
  - id: character-sheet
    name: "Character Sheet"
    tags: [sheet]
    decks:
      - id: character
        name: "Character"
        cards: [row-class, row-character-level, row-effective-character-level, row-ancestry, row-templates, row-experience]
      - id: abilities
        name: "Abilities"
        cards: [row-strength, row-strength-modifier, row-dexterity, row-dexterity-modifier, row-constitution, row-constitution-modifier, row-intelligence, row-intelligence-modifier, row-wisdom, row-wisdom-modifier, row-charisma, row-charisma-modifier]
      - id: hit-points
        name: "Hit Points"
        cards: [row-hit-points, row-current-hit-points, row-temporary-hit-points, row-nonlethal-damage]
      - id: armor-class
        name: "Armor Class"
        cards: [row-ac, row-ac-touch, row-ac-flat-footed]
      - id: defenses
        name: "Defenses"
        cards: [row-fortitude, row-reflex, row-will]
      - id: attacks
        name: "Attacks"
        cards: [row-base-attack-bonus, row-melee, row-ranged, row-cmb, row-cmd, row-weapon-attacks, row-natural-attacks]
      - id: initiative
        name: "Initiative"
        cards: [row-initiative]
      - id: movement
        name: "Movement"
        cards: [row-speed, row-running-speed, row-reach, row-weight-carried, row-load, row-heavy-load-limit, row-lift-off-ground, row-push-or-drag]
      - id: skills
        name: "Skills"
        cards: [row-armor-check-penalty, row-skill-athletics, row-skill-perception, row-skill-stealth]
      - id: feats
        name: "Feats"
        cards: [row-feats]
      - id: ancestry-traits
        name: "Ancestry Traits"
        cards: [row-ancestry-traits]
      - id: traits
        name: "Traits"
        cards: [row-traits]
      - id: proficiencies
        name: "Proficiencies"
        cards: [row-proficiencies]
      - id: equipped
        name: "Equipped"
        cards: [row-equipped]
      - id: carried
        name: "Carried"
        cards: [row-carried]
      - id: money
        name: "Money"
        cards: [row-money]
      - id: languages
        name: "Languages"
        cards: [row-languages]
      - id: active-effects
        name: "Active Effects"
        cards: [row-buffs, row-penalties]
  - id: row-class
    name: "Class & Level"
    row: list
    query: query-classes
  - id: row-character-level
    name: "Character Level"
    row: value
    query: query-character-level
  - id: row-effective-character-level
    name: "Effective Character Level"
    row: value
    query: query-effective-character-level
  - id: row-ancestry
    name: "Ancestry"
    row: deck
    deck: ancestry
  - id: row-templates
    name: "Templates"
    row: deck
    deck: templates
  - id: row-experience
    name: "Experience"
    row: value
    query: query-experience
  - id: row-strength
    name: "STR"
    row: value
    query: query-strength
  - id: row-strength-modifier
    name: "STR mod"
    row: value
    query: query-strength-modifier
  - id: row-dexterity
    name: "DEX"
    row: value
    query: query-dexterity
  - id: row-dexterity-modifier
    name: "DEX mod"
    row: value
    query: query-dexterity-modifier
  - id: row-constitution
    name: "CON"
    row: value
    query: query-constitution
  - id: row-constitution-modifier
    name: "CON mod"
    row: value
    query: query-constitution-modifier
  - id: row-intelligence
    name: "INT"
    row: value
    query: query-intelligence
  - id: row-intelligence-modifier
    name: "INT mod"
    row: value
    query: query-intelligence-modifier
  - id: row-wisdom
    name: "WIS"
    row: value
    query: query-wisdom
  - id: row-wisdom-modifier
    name: "WIS mod"
    row: value
    query: query-wisdom-modifier
  - id: row-charisma
    name: "CHA"
    row: value
    query: query-charisma
  - id: row-charisma-modifier
    name: "CHA mod"
    row: value
    query: query-charisma-modifier
  - id: row-hit-points
    name: "HP"
    row: value
    query: query-hit-points
  - id: row-current-hit-points
    name: "Current HP"
    row: value
    query: query-current-hit-points
  - id: row-temporary-hit-points
    name: "Temp HP"
    row: value
    query: query-temporary-hit-points
  - id: row-nonlethal-damage
    name: "Nonlethal"
    row: value
    query: query-nonlethal-damage
  - id: row-ac
    name: "AC"
    row: value
    query: query-ac
  - id: row-ac-touch
    name: "Touch"
    row: value
    query: query-ac-touch
  - id: row-ac-flat-footed
    name: "Flat-footed"
    row: value
    query: query-ac-flat-footed
  - id: row-fortitude
    name: "Fortitude Defense"
    row: value
    query: query-fortitude
  - id: row-reflex
    name: "Reflex Defense"
    row: value
    query: query-reflex
  - id: row-will
    name: "Will Defense"
    row: value
    query: query-will
  - id: row-base-attack-bonus
    name: "Base Attack Bonus"
    row: value
    query: query-base-attack-bonus
  - id: row-melee
    name: "Melee"
    row: value
    query: query-melee
  - id: row-ranged
    name: "Ranged"
    row: value
    query: query-ranged
  - id: row-cmb
    name: "CMB"
    row: value
    query: query-cmb
  - id: row-cmd
    name: "CMD"
    row: value
    query: query-cmd
  - id: row-weapon-attacks
    name: "Weapons"
    row: attacks
    deck: equipped
    threat-query: query-weapon-threat
    multiplier-query: query-weapon-multiplier
    confirm-query: query-weapon-automatic-confirmation
    hands-query: query-weapon-hands
    nonlethal-query: query-weapon-nonlethal
  - id: row-natural-attacks
    name: "Natural Attacks"
    row: attacks
    deck: natural-weapons
    threat-query: query-weapon-threat
    multiplier-query: query-weapon-multiplier
    confirm-query: query-weapon-automatic-confirmation
    hands-query: query-weapon-hands
    nonlethal-query: query-weapon-nonlethal
  - id: row-initiative
    name: "Initiative"
    row: value
    query: query-initiative
  - id: row-speed
    name: "Speed"
    row: value
    query: query-speed
  - id: row-running-speed
    name: "Running Speed"
    row: value
    query: query-running-speed
  - id: row-reach
    name: "Reach"
    row: value
    query: query-reach
  - id: row-weight-carried
    name: "Weight Carried (tenths of a lb.)"
    row: value
    query: query-weight-carried
  - id: row-load
    name: "Load (1 medium, 2 heavy, 3 overloaded)"
    row: value
    query: query-load
  - id: row-heavy-load-limit
    name: "Maximum Load (tenths of a lb.)"
    row: value
    query: query-heavy-load-limit
  - id: row-lift-off-ground
    name: "Lift Off the Ground (tenths of a lb.)"
    row: value
    query: query-lift-off-ground-limit
  - id: row-push-or-drag
    name: "Push or Drag (tenths of a lb.)"
    row: value
    query: query-push-or-drag-limit
  - id: row-armor-check-penalty
    name: "Armor Check Penalty"
    row: value
    query: query-armor-check-penalty
  - id: row-skill-athletics
    name: "Athletics"
    row: value
    query: query-skill-athletics
  - id: row-skill-perception
    name: "Perception"
    row: value
    query: query-skill-perception
  - id: row-skill-stealth
    name: "Stealth"
    row: value
    query: query-skill-stealth
  - id: row-feats
    name: "Feats"
    row: list
    query: query-feats
  - id: query-feats
    name: "Feats"
    tags: [query]
    find:
      - cards-by-tags: feat
  - id: row-ancestry-traits
    name: "Ancestry Traits"
    row: deck
    deck: ancestry-traits
  - id: row-traits
    name: "Traits"
    row: deck
    deck: character-traits
  - id: row-proficiencies
    name: "Proficiencies"
    row: deck
    deck: proficiencies
  - id: row-equipped
    name: "Equipped"
    row: deck
    deck: equipped
  - id: row-carried
    name: "Carried"
    row: deck
    deck: carried
  - id: row-money
    name: "Money (copper pieces)"
    row: value
    query: query-money
  - id: row-languages
    name: "Languages"
    row: deck
    deck: languages
  - id: row-buffs
    name: "Buffs"
    row: deck
    deck: buffs
  - id: row-penalties
    name: "Penalties"
    row: deck
    deck: penalties
---

# Character Sheet

What a character sheet shows, in order. Each section lists numbers worked out from a character's cards, such as ability scores, Armor Class and defenses, the cards in one of the character's decks, such as gear, or the cards of one kind, such as feats. How a sheet card is written is in [[rangoric-srd/Card Frontmatter#Character sheets|Card Frontmatter]].
