---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-10-15
cards:
  - id: strength
    name: "Strength"
    tags: [ability]
    settable-values: [magnitude]
    of: Strength
    type: base
    magnitude: 10
  - id: dexterity
    name: "Dexterity"
    tags: [ability]
    settable-values: [magnitude]
    of: Dexterity
    type: base
    magnitude: 10
  - id: constitution
    name: "Constitution"
    tags: [ability]
    settable-values: [magnitude]
    of: Constitution
    type: base
    magnitude: 10
  - id: intelligence
    name: "Intelligence"
    tags: [ability]
    settable-values: [magnitude]
    of: Intelligence
    type: base
    magnitude: 10
  - id: wisdom
    name: "Wisdom"
    tags: [ability]
    settable-values: [magnitude]
    of: Wisdom
    type: base
    magnitude: 10
  - id: charisma
    name: "Charisma"
    tags: [ability]
    settable-values: [magnitude]
    of: Charisma
    type: base
    magnitude: 10
  - id: query-strength
    name: "Strength"
    tags: [query]
    steps:
      - add-value: Strength
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-strength-loss # points lost to ability damage and drain (rules/Special Abilities and Conditions)
      - at-least: 1 # "Ability penalties never reduce an ability score to less than 1, unlike ability damage"
      - multiply-query: query-strength-left # 0 once the loss alone takes every point
  - id: query-strength-modifier # -5 while paralyzed: the score counts as 0, whatever is left of it
    name: "Strength Modifier"
    tags: [query]
    steps:
      - add-query: query-strength
      - multiply-query: query-not-paralyzed
      - divide: 2
      - subtract: 5
  - id: query-strength-penalty
    name: "Strength Penalty"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - at-most: 0
  - id: query-dexterity
    name: "Dexterity"
    tags: [query]
    steps:
      - add-value: Dexterity
        best-of: [base, enhancement, morale, entangled]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-dexterity-loss
      - at-least: 1
      - multiply-query: query-dexterity-left
  - id: query-dexterity-modifier # -5 while helpless: the score counts as 0
    name: "Dexterity Modifier"
    tags: [query]
    steps:
      - add-query: query-dexterity
      - multiply-query: query-not-helpless
      - divide: 2
      - subtract: 5
  - id: query-dexterity-penalty
    name: "Dexterity Penalty"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - at-most: 0
  - id: query-constitution # 0 for a creature with no Constitution score (query-has-constitution), whatever its cards give
    name: "Constitution"
    tags: [query]
    steps:
      - add-value: Constitution
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-constitution-loss
      - at-least: 1
      - multiply-query: query-constitution-left
      - multiply-query: query-has-constitution # monsters/Monster Types, Sybtypes, and Special Abilities
  - id: query-constitution-modifier
    name: "Constitution Modifier"
    tags: [query]
    steps:
      - add-query: query-constitution
      - divide: 2
      - subtract: 5
      - multiply-query: query-has-constitution # the modifier for a score it lacks is +0
  - id: query-constitution-penalty
    name: "Constitution Penalty"
    tags: [query]
    steps:
      - add-query: query-constitution-modifier
      - at-most: 0
  - id: query-intelligence
    name: "Intelligence"
    tags: [query]
    steps:
      - add-value: Intelligence
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-intelligence-loss
      - at-least: 1
      - multiply-query: query-intelligence-left
  - id: query-intelligence-modifier
    name: "Intelligence Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence
      - divide: 2
      - subtract: 5
  - id: query-intelligence-penalty
    name: "Intelligence Penalty"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
      - at-most: 0
  - id: query-wisdom
    name: "Wisdom"
    tags: [query]
    steps:
      - add-value: Wisdom
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-wisdom-loss
      - at-least: 1
      - multiply-query: query-wisdom-left
  - id: query-wisdom-modifier
    name: "Wisdom Modifier"
    tags: [query]
    steps:
      - add-query: query-wisdom
      - divide: 2
      - subtract: 5
  - id: query-wisdom-penalty
    name: "Wisdom Penalty"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - at-most: 0
  - id: query-wisdom-bonus
    name: "Wisdom Bonus"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - at-least: 0
  - id: query-charisma-bonus
    name: "Charisma Bonus"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
      - at-least: 0
  - id: query-charisma
    name: "Charisma"
    tags: [query]
    steps:
      - add-value: Charisma
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped, penalty]
      - subtract-query: query-charisma-loss
      - at-least: 1
      - multiply-query: query-charisma-left
  - id: query-charisma-modifier
    name: "Charisma Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma
      - divide: 2
      - subtract: 5
  - id: query-charisma-penalty
    name: "Charisma Penalty"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
      - at-most: 0
  - id: query-strength-loss-cards # each card holding points lost from the score: ability damage and ability drain
    name: "Strength Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/strength
  - id: query-strength-loss # the points lost, damage and drain together
    name: "Strength Lost"
    tags: [query]
    within: query-strength-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-strength-left # 1 while the loss leaves points of the score, its penalties not counted, else 0; reads the types the score does but `penalty`
    name: "Strength Left"
    tags: [query]
    steps:
      - add-value: Strength
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-strength-loss
      - at-least: 0
      - at-most: 1
  - id: query-strength-gone # 1 when the loss took the score to 0; 0 with no loss, since a score not set yet, or one a creature lacks, reads 0 too
    name: "No Strength Left"
    tags: [query]
    steps:
      - add-query: query-strength-loss
      - at-most: 1
      - subtract-query: query-strength-left
      - at-least: 0
  - id: query-dexterity-loss-cards
    name: "Dexterity Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/dexterity
  - id: query-dexterity-loss
    name: "Dexterity Lost"
    tags: [query]
    within: query-dexterity-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-dexterity-left # as Strength; the entangled penalty is left out too
    name: "Dexterity Left"
    tags: [query]
    steps:
      - add-value: Dexterity
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-dexterity-loss
      - at-least: 0
      - at-most: 1
  - id: query-dexterity-gone
    name: "No Dexterity Left"
    tags: [query]
    steps:
      - add-query: query-dexterity-loss
      - at-most: 1
      - subtract-query: query-dexterity-left
      - at-least: 0
  - id: query-constitution-loss-cards
    name: "Constitution Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/constitution
  - id: query-constitution-loss
    name: "Constitution Lost"
    tags: [query]
    within: query-constitution-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-constitution-left
    name: "Constitution Left"
    tags: [query]
    steps:
      - add-value: Constitution
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-constitution-loss
      - at-least: 0
      - at-most: 1
  - id: query-intelligence-loss-cards
    name: "Intelligence Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/intelligence
  - id: query-intelligence-loss
    name: "Intelligence Lost"
    tags: [query]
    within: query-intelligence-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-intelligence-left
    name: "Intelligence Left"
    tags: [query]
    steps:
      - add-value: Intelligence
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-intelligence-loss
      - at-least: 0
      - at-most: 1
  - id: query-intelligence-gone
    name: "No Intelligence Left"
    tags: [query]
    steps:
      - add-query: query-intelligence-loss
      - at-most: 1
      - subtract-query: query-intelligence-left
      - at-least: 0
  - id: query-wisdom-loss-cards
    name: "Wisdom Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/wisdom
  - id: query-wisdom-loss
    name: "Wisdom Lost"
    tags: [query]
    within: query-wisdom-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-wisdom-left
    name: "Wisdom Left"
    tags: [query]
    steps:
      - add-value: Wisdom
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-wisdom-loss
      - at-least: 0
      - at-most: 1
  - id: query-wisdom-gone
    name: "No Wisdom Left"
    tags: [query]
    steps:
      - add-query: query-wisdom-loss
      - at-most: 1
      - subtract-query: query-wisdom-left
      - at-least: 0
  - id: query-charisma-loss-cards
    name: "Charisma Loss Cards"
    tags: [query]
    find:
      - cards-by-tags: ability-loss/charisma
  - id: query-charisma-loss
    name: "Charisma Lost"
    tags: [query]
    within: query-charisma-loss-cards
    steps:
      - add-scalar: points
      - at-least: 0
  - id: query-charisma-left
    name: "Charisma Left"
    tags: [query]
    steps:
      - add-value: Charisma
        best-of: [base, enhancement, morale]
        sum-of: [ancestry, untyped]
      - subtract-query: query-charisma-loss
      - at-least: 0
      - at-most: 1
  - id: query-charisma-gone
    name: "No Charisma Left"
    tags: [query]
    steps:
      - add-query: query-charisma-loss
      - at-most: 1
      - subtract-query: query-charisma-left
      - at-least: 0
  - id: query-charisma-at-least # 1 with a Charisma score of at least `score`, else 0
    name: "Charisma at Least"
    tags: [query]
    params: [score]
    steps:
      - add-query: query-charisma
      - divide: $score
      - at-most: 1
  - id: query-intelligence-or-charisma-at-least # 1 with an Intelligence or Charisma score of at least `score`
    name: "Intelligence or Charisma at Least"
    tags: [query]
    params: [score]
    steps:
      - add-query: query-intelligence
      - divide: $score
      - at-most: 1
      - add-query: query-charisma-at-least
        query-params:
          score: $score
      - at-most: 1
  - id: query-bonus-spells-intelligence
    name: "Bonus Spells (Intelligence)"
    tags: [query]
    params: [spell-level]
    steps:
      - add-query: query-intelligence-modifier
      - subtract: $spell-level
      - add: 4
      - at-least: 0
      - divide: 4
  - id: query-bonus-spells-wisdom
    name: "Bonus Spells (Wisdom)"
    tags: [query]
    params: [spell-level]
    steps:
      - add-query: query-wisdom-modifier
      - subtract: $spell-level
      - add: 4
      - at-least: 0
      - divide: 4
  - id: query-bonus-spells-charisma
    name: "Bonus Spells (Charisma)"
    tags: [query]
    params: [spell-level]
    steps:
      - add-query: query-charisma-modifier
      - subtract: $spell-level
      - add: 4
      - at-least: 0
      - divide: 4
  - id: query-bonus-spells-apply
    name: "Bonus Spells Apply"
    tags: [query]
    params: [highest-spell-level, spell-level]
    steps:
      - add-value: $highest-spell-level
        best-of: [base]
      - subtract: $spell-level
      - add: 1
      - at-most: $spell-level
      - at-most: 1
      - at-least: 0
  - id: query-spellcasting-ability-unswitched
    name: "Spellcasting Ability Unswitched"
    tags: [query]
    params: [ability-for]
    steps:
      - count-cards-by-tags: [$ability-for]
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-spellcasting-ability
    name: "Spellcasting Ability"
    tags: [query]
    params: [class, ability-for, ability]
    steps:
      - count-cards-by-tags: [$class, $ability]
      - at-most: 1
      - multiply-query: query-spellcasting-ability-unswitched
        query-params:
          ability-for: $ability-for
      - count-cards-by-tags: [$ability-for, $ability]
      - at-most: 1
  - id: query-spellcasting-bonus-spells-intelligence
    name: "Spellcasting Bonus Spells (Intelligence)"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add-query: query-bonus-spells-intelligence
        query-params:
          spell-level: $spell-level
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/intelligence
  - id: query-spellcasting-bonus-spells-wisdom
    name: "Spellcasting Bonus Spells (Wisdom)"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add-query: query-bonus-spells-wisdom
        query-params:
          spell-level: $spell-level
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/wisdom
  - id: query-spellcasting-bonus-spells-charisma
    name: "Spellcasting Bonus Spells (Charisma)"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add-query: query-bonus-spells-charisma
        query-params:
          spell-level: $spell-level
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/charisma
  - id: query-spells-per-day
    name: "Spells per Day"
    tags: [query]
    params: [class, ability-for, spells-per-day, highest-spell-level, spell-level]
    steps:
      - add-query: query-spellcasting-bonus-spells-intelligence
        query-params:
          class: $class
          ability-for: $ability-for
          spell-level: $spell-level
      - add-query: query-spellcasting-bonus-spells-wisdom
        query-params:
          class: $class
          ability-for: $ability-for
          spell-level: $spell-level
      - add-query: query-spellcasting-bonus-spells-charisma
        query-params:
          class: $class
          ability-for: $ability-for
          spell-level: $spell-level
      - multiply-query: query-bonus-spells-apply
        query-params:
          highest-spell-level: $highest-spell-level
          spell-level: $spell-level
      - add-value: $spells-per-day
        best-of: [base]
        sum-of: [untyped]
  - id: query-spellcasting-modifier-intelligence
    name: "Spellcasting Modifier (Intelligence)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-intelligence-modifier
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/intelligence
  - id: query-spellcasting-modifier-wisdom
    name: "Spellcasting Modifier (Wisdom)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-wisdom-modifier
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/wisdom
  - id: query-spellcasting-modifier-charisma
    name: "Spellcasting Modifier (Charisma)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-charisma-modifier
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/charisma
  - id: query-spellcasting-modifier
    name: "Spellcasting Modifier"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-spellcasting-modifier-intelligence
        query-params:
          class: $class
          ability-for: $ability-for
      - add-query: query-spellcasting-modifier-wisdom
        query-params:
          class: $class
          ability-for: $ability-for
      - add-query: query-spellcasting-modifier-charisma
        query-params:
          class: $class
          ability-for: $ability-for
  - id: query-spellcasting-score-intelligence
    name: "Spellcasting Score (Intelligence)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-intelligence
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/intelligence
  - id: query-spellcasting-score-wisdom
    name: "Spellcasting Score (Wisdom)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-wisdom
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/wisdom
  - id: query-spellcasting-score-charisma
    name: "Spellcasting Score (Charisma)"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-charisma
      - multiply-query: query-spellcasting-ability
        query-params:
          class: $class
          ability-for: $ability-for
          ability: spellcasting-ability/charisma
  - id: query-spellcasting-score
    name: "Spellcasting Score"
    tags: [query]
    params: [class, ability-for]
    steps:
      - add-query: query-spellcasting-score-intelligence
        query-params:
          class: $class
          ability-for: $ability-for
      - add-query: query-spellcasting-score-wisdom
        query-params:
          class: $class
          ability-for: $ability-for
      - add-query: query-spellcasting-score-charisma
        query-params:
          class: $class
          ability-for: $ability-for
  - id: query-spell-level-castable # the casting score less 10 and the spell's level: 0 or more casts it
    name: "Spell Level Castable"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add-query: query-spellcasting-score
        query-params:
          class: $class
          ability-for: $ability-for
      - subtract: 10
      - subtract: $spell-level
  - id: query-spell-level-reached # 1 when the class has reached the spell level, from its lowest, else 0
    name: "Spell Level Reached"
    tags: [query]
    params: [highest-spell-level, lowest-spell-level, spell-level]
    steps:
      - add-value: $highest-spell-level
        best-of: [base]
      - subtract: $spell-level
      - add: 1
      - at-least: 0
      - at-most: 1
      - multiply-query: query-spell-level-not-below
        query-params:
          lowest-spell-level: $lowest-spell-level
          spell-level: $spell-level
  - id: query-spell-level-not-below # 1 when the spell level is the class's lowest or higher, else 0
    name: "Spell Level Not Below"
    tags: [query]
    params: [lowest-spell-level, spell-level]
    steps:
      - add: $spell-level
      - subtract: $lowest-spell-level
      - add: 1
      - at-least: 0
      - at-most: 1
  - id: query-spell-level-score-met # 1 when the casting score is at least 10 plus the spell level, else 0
    name: "Spell Level Score Met"
    tags: [query]
    params: [class, ability-for, spell-level]
    steps:
      - add-query: query-spell-level-castable
        query-params:
          class: $class
          ability-for: $ability-for
          spell-level: $spell-level
      - add: 1
      - at-least: 0
      - at-most: 1
---

# Ability Scores

#### Ability Modifiers

Each ability, after changes made because of [[rangoric-srd/ancestries/PC Ancestries|ancestry]], has a modifier ranging from –5 to +5. Table: Ability Modifiers and Bonus Spells shows the modifier for each score. It also shows bonus spells, which you’ll need to know about if your character is a spellcaster.

The modifier is the number you apply to the die roll when your character tries to do something related to that ability. You also use the modifier with some numbers that aren’t die rolls. A positive modifier is called a bonus, and a negative modifier is called a penalty.

**Table: Ability Modifiers and Bonus Spells** ^table-ability-modifiers-and-bonus-spells

| Score | Modifier | Bonus Spells (by Spell Level): 0       | Bonus Spells (by Spell Level): 1st | Bonus Spells (by Spell Level): 2nd | Bonus Spells (by Spell Level): 3rd | Bonus Spells (by Spell Level): 4th | Bonus Spells (by Spell Level): 5th | Bonus Spells (by Spell Level): 6th | Bonus Spells (by Spell Level): 7th | Bonus Spells (by Spell Level): 8th | Bonus Spells (by Spell Level): 9th |
| ----- | -------- | -------------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- | ---------------------------------- |
| 1     | -5       | Can't cast spells tied to this ability |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |
| 2-3   | -4       | Can't cast spells tied to this ability |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |
| 4-5   | -3       | Can't cast spells tied to this ability |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |
| 6-7   | -2       | Can't cast spells tied to this ability |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |
| 8-9   | -1       | Can't cast spells tied to this ability |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |                                    |
| 10-11 | 0        | —                                      | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  |
| 12-13 | +1       | —                                      | 1                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  |
| 14-15 | +2       | —                                      | 1                                  | 1                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  |
| 16-17 | +3       | —                                      | 1                                  | 1                                  | 1                                  | —                                  | —                                  | —                                  | —                                  | —                                  | —                                  |
| 18-19 | +4       | —                                      | 1                                  | 1                                  | 1                                  | 1                                  | —                                  | —                                  | —                                  | —                                  | —                                  |
| 20-21 | +5       | —                                      | 2                                  | 1                                  | 1                                  | 1                                  | 1                                  | —                                  | —                                  | —                                  | —                                  |
| 22-23 | +6       | —                                      | 2                                  | 2                                  | 1                                  | 1                                  | 1                                  | 1                                  | —                                  | —                                  | —                                  |
| 24-25 | +7       | —                                      | 2                                  | 2                                  | 2                                  | 1                                  | 1                                  | 1                                  | 1                                  | —                                  | —                                  |
| 26-27 | +8       | —                                      | 2                                  | 2                                  | 2                                  | 2                                  | 1                                  | 1                                  | 1                                  | 1                                  | —                                  |
| 28-29 | +9       | —                                      | 3                                  | 2                                  | 2                                  | 2                                  | 2                                  | 1                                  | 1                                  | 1                                  | 1                                  |
| 30-31 | +10      | —                                      | 3                                  | 3                                  | 2                                  | 2                                  | 2                                  | 2                                  | 1                                  | 1                                  | 1                                  |
| 32-33 | +11      | —                                      | 3                                  | 3                                  | 3                                  | 2                                  | 2                                  | 2                                  | 2                                  | 1                                  | 1                                  |
| 34-35 | +12      | —                                      | 3                                  | 3                                  | 3                                  | 3                                  | 2                                  | 2                                  | 2                                  | 2                                  | 1                                  |
| 36-37 | +13      | —                                      | 4                                  | 3                                  | 3                                  | 3                                  | 3                                  | 2                                  | 2                                  | 2                                  | 2                                  |
| 38-39 | +14      | —                                      | 4                                  | 4                                  | 3                                  | 3                                  | 3                                  | 3                                  | 2                                  | 2                                  | 2                                  |
| 40-41 | +15      | —                                      | 4                                  | 4                                  | 4                                  | 3                                  | 3                                  | 3                                  | 3                                  | 2                                  | 2                                  |
| 42-43 | +16      | —                                      | 4                                  | 4                                  | 4                                  | 4                                  | 3                                  | 3                                  | 3                                  | 3                                  | 2                                  |
| 44-45 | +17      | —                                      | 5                                  | 4                                  | 4                                  | 4                                  | 4                                  | 3                                  | 3                                  | 3                                  | 3                                  |

etc...

#### Abilities and Spellcasters

The ability that governs bonus spells depends on what type of spellcaster your character is: Intelligence for [[rangoric-srd/classes/Wizard|wizards]]; Wisdom for [[rangoric-srd/classes/Cleric|clerics]], [[rangoric-srd/classes/Druid|druids]], and [[rangoric-srd/classes/Ranger|rangers]]; or Charisma for [[rangoric-srd/classes/Paladin|paladins]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Bard|bards]]. In addition to having a high ability score, a spellcaster must be of high enough class level to be able to cast spells of a given spell level. (See the [[rangoric-srd/classes/PC Classes|class descriptions]] for details.)

## The Abilities

Each ability partially describes your character and affects some of his or her actions.

#### Strength (Str)

Strength measures your character’s muscle and physical power. This ability is especially important for [[rangoric-srd/classes/Fighter|fighters]], [[rangoric-srd/classes/Barbarian|barbarians]], [[rangoric-srd/classes/Paladin|paladins]], [[rangoric-srd/classes/Ranger|rangers]], and [[rangoric-srd/classes/Monk|monks]] because it helps them prevail in combat. Strength also limits the amount of equipment your character can carry.

You apply your character’s Strength modifier to:

- Melee attack rolls.
- Damage rolls when using a melee weapon or a thrown weapon (including a sling). (Exceptions: Off-hand attacks receive only one-half the character’s Strength bonus, while two-handed attacks receive one and a half times the Strength bonus. A Strength penalty, but not a bonus, applies to attacks made with a bow that is not a composite bow.)
- [[rangoric-srd/skills/Athletics|Athletics]] checks. These are the skills that have Strength as their key ability.
- Strength checks (for breaking down doors and the like).

#### Dexterity (Dex)

Dexterity measures hand-eye coordination, agility, reflexes, and balance. This ability is the most important one for [[rangoric-srd/classes/Rogue|rogues]], but it’s also high on the list for characters who typically wear light or medium armor ([[rangoric-srd/classes/Ranger|rangers]] and [[rangoric-srd/classes/Barbarian|barbarians]]) or no armor at all ([[rangoric-srd/classes/Monk|monks]], [[rangoric-srd/classes/Wizard|wizards]], and [[rangoric-srd/classes/Sorcerer|sorcerers]]), and for anyone who wants to be a skilled archer.

You apply your character’s Dexterity modifier to:

- Ranged attack rolls, including those for attacks made with bows, crossbows, throwing axes, and other ranged weapons.
- Armor Class (AC), provided that the character can react to the attack.
- Reflex Defense, for avoiding fireballs and other attacks that you can escape by moving quickly.
- [[rangoric-srd/skills/Acrobatics|Acrobatics]], [[rangoric-srd/skills/Escape Artist|Escape Artist]], [[rangoric-srd/skills/Stealth|Stealth]], [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]], [[rangoric-srd/skills/Animal Handling|Animal Handling]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks. These are the skills that have Dexterity as their key ability.

#### Constitution (Con)

Constitution represents your character’s health and stamina. A Constitution bonus increases a character’s hit points, so the ability is important for all classes.

You apply your character’s Constitution modifier to:

- Each Hit Die (though a penalty can never drop a result below 1—that is, a character always gains at least 1 hit point each time he or she advances in level).
- Fortitude Defense, for resisting poison and similar threats.
- [[rangoric-srd/rules/Concentration (Check)|Concentration checks]], which spellcasters make with their caster level plus their Constitution modifier.

If a character’s Constitution score changes enough to alter his or her Constitution modifier, the character’s hit points also increase or decrease accordingly.

#### Intelligence (Int)

Intelligence determines how well your character learns and reasons. This ability is important for [[rangoric-srd/classes/Wizard|wizards]] because it affects how many spells they can cast, how hard their spells are to resist, and how powerful their spells can be. It’s also important for any character who wants to have a wide assortment of skills.

You apply your character’s Intelligence modifier to:

- The number of bonus languages your character knows at the start of the game. These are in addition to any starting ancestry languages. If you have a penalty, you can still read and speak your ancestry languages unless your Intelligence is lower than 3.
- The number of skill points gained each level. (But your character always gets at least 1 skill point per level.)
- [[rangoric-srd/skills/Appraise|Appraise]], [[rangoric-srd/skills/Background|Background]], [[rangoric-srd/skills/Linguistics|Linguistics]], [[rangoric-srd/skills/Engineering|Engineering]], [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Knowledge|Knowledge]], [[rangoric-srd/skills/Investigation|Investigation]], and [[rangoric-srd/skills/Mysticism|Mysticism]] checks. These are the skills that have Intelligence as their key ability.

A [[rangoric-srd/classes/Wizard|wizard]] gains bonus spells based on her Intelligence score. The minimum Intelligence score needed to cast a wizard spell is 10 + the spell’s level.

An animal has an Intelligence score of 1 or 2. A creature of humanlike intelligence has a score of at least 3.

#### Wisdom (Wis)

Wisdom describes a character’s willpower, common sense, perception, and intuition. While Intelligence represents one’s ability to analyze information, Wisdom represents being in tune with and aware of one’s surroundings. Wisdom is the most important ability for [[rangoric-srd/classes/Cleric|clerics]] and [[rangoric-srd/classes/Druid|druids]], and it is also important for [[rangoric-srd/classes/Ranger|rangers]]. If you want your character to have acute senses, put a high score in Wisdom. Every creature has a Wisdom score.

You apply your character’s Wisdom modifier to:

- Will Defense (for negating the effect of charm person and other spells).
- [[rangoric-srd/skills/Fieldcraft|Fieldcraft]], [[rangoric-srd/skills/Perception|Perception]], and [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks. These are the skills that have Wisdom as their key ability.

[[rangoric-srd/classes/Cleric|Clerics]], [[rangoric-srd/classes/Druid|druids]], and [[rangoric-srd/classes/Ranger|rangers]] get bonus spells based on their Wisdom scores. The minimum Wisdom score needed to cast a cleric, druid, or ranger spell is 10 + the spell’s level.

#### Charisma (Cha)

Charisma measures a character’s force of personality, persuasiveness, personal magnetism, ability to lead, and physical attractiveness. This ability represents actual strength of personality, not merely how one is perceived by others in a social setting. Charisma is most important for [[rangoric-srd/classes/Paladin|paladins]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Bard|bards]]. It is also important for [[rangoric-srd/classes/Cleric|clerics]], since it affects their [[rangoric-srd/combat/Combat Special Attacks#Channel Energy|channel energy]]. Every creature has a Charisma score.

You apply your character’s Charisma modifier to:

- [[rangoric-srd/skills/Deception|Deception]], [[rangoric-srd/skills/Persuasion|Persuasion]], [[rangoric-srd/skills/Imitation|Imitation]], [[rangoric-srd/skills/Animal Handling|Animal Handling]], [[rangoric-srd/skills/Intimidation|Intimidation]], [[rangoric-srd/skills/Performance|Performance]], and [[rangoric-srd/skills/Emulation|Emulation]] checks. These are the skills that have Charisma as their key ability.
- Checks that represent attempts to influence others.

[[rangoric-srd/classes/Paladin|Paladins]], [[rangoric-srd/classes/Sorcerer|sorcerers]], and [[rangoric-srd/classes/Bard|bards]] get bonus spells based on their Charisma scores. The minimum Charisma score needed to cast a paladin, sorcerer, or bard spell is 10 + the spell’s level.

When an ability score changes, all attributes associated with that score change accordingly. A character does not retroactively get additional skill points for previous levels if she increases her intelligence.
