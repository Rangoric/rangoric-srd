---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-11-29
cards:
  - id: ki-pool
    name: "Ki Pool"
    tags: [ki-pool, abstract]
    scalars:
      - id: ki-spent
        max: query-ki-points
        pool-tag: ki-pool
    decks:
      - id: ki-ability-choice
        name: "Ki Pool Ability"
        capacity:
          - tag: ki-ability-choice
            value: query-ki-ability-room
  - id: query-ki-pools
    name: "Ki Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: ki-pool
  - id: query-ki-pool-cards
    name: "Ki Pool Cards"
    tags: [query]
    find:
      - cards-by-tags: ki-pool
  - id: query-ki-spent
    name: "Ki Points Spent"
    tags: [query]
    within: query-ki-pool-cards
    steps:
      - add-scalar: ki-spent
  - id: query-class-ki-pools
    name: "Class Ki Pools"
    tags: [query]
    steps:
      - count-cards-by-tags: ki-pool/class
  - id: query-ki-points
    name: "Ki Points"
    tags: [query]
    steps:
      - add-value: Ki Pool Levels
        sum-of: [sixths]
      - divide: 6
      - add-query: query-ki-ability-modifier
      - add-query: query-ki-bonus-points
      - add-value: Ki Points
        sum-of: [untyped]
      - at-least: 0
  - id: query-ki-bonus-points
    name: "Ki Bonus Points"
    tags: [query]
    steps:
      - add: 0
  - id: query-ki-ability-modifier
    name: "Ki Pool Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - subtract-query: query-ki-wisdom-over-charisma
  - id: query-ki-wisdom-over-charisma
    name: "Wisdom over Charisma for Ki"
    tags: [query]
    steps:
      - add-query: query-wisdom-modifier
      - subtract-query: query-charisma-modifier
      - at-least: 0
  - id: query-ki-ability-wisdom
    name: "Ki Pool Ability Modifier (Wisdom)"
    tags: [query]
    overrides: query-ki-ability-modifier
    prerequisites:
      - query: query-ki-ability-choices
        maximum: 0
    steps:
      - add-query: query-wisdom-modifier
  - id: query-ki-ability-charisma
    name: "Ki Pool Ability Modifier (Charisma)"
    tags: [query]
    overrides: query-ki-ability-modifier
    prerequisites:
      - query: query-ki-ability-choices
        maximum: 0
    steps:
      - add-query: query-charisma-modifier
  - id: query-ki-ability-choices
    name: "Ki Pool Ability Choices"
    tags: [query]
    steps:
      - count-cards-by-tags: ki-ability-choice
  - id: query-ki-ability-room
    name: "Ki Pool Ability Room"
    tags: [query]
    steps:
      - add-query: query-class-ki-pools
      - subtract: 1
      - at-least: 0
      - at-most: 1
  - id: ki-ability-choice-wisdom
    name: "Ki Pool Ability: Wisdom"
    short-name: "Wisdom"
    tags: [ki-ability-choice]
    prerequisites:
      - query: query-class-ki-pools
        minimum: 2
      - query: query-ki-ability-choices
        maximum: 0
    override: query-ki-ability-chosen-wisdom
  - id: query-ki-ability-chosen-wisdom
    name: "Ki Pool Ability Modifier (Wisdom, chosen)"
    tags: [query]
    overrides: query-ki-ability-modifier
    steps:
      - add-query: query-wisdom-modifier
  - id: ki-ability-choice-charisma
    name: "Ki Pool Ability: Charisma"
    short-name: "Charisma"
    tags: [ki-ability-choice]
    prerequisites:
      - query: query-class-ki-pools
        minimum: 2
      - query: query-ki-ability-choices
        maximum: 0
    override: query-ki-ability-chosen-charisma
  - id: query-ki-ability-chosen-charisma
    name: "Ki Pool Ability Modifier (Charisma, chosen)"
    tags: [query]
    overrides: query-ki-ability-modifier
    steps:
      - add-query: query-charisma-modifier
---

# Ki Pool

A ki pool is a pool of ki points, supernatural energy a creature can use to accomplish amazing feats. Each class feature, archetype or talent that grants a ki pool says when it's gained, how many points it adds and what its points can be spent on; the rules here are the same for every ki pool. ^ki-pool

**Replenishing**: The ki pool is replenished each morning after 8 hours of rest or meditation; these hours do not need to be consecutive. ^ki-pool-replenishing

**Combining Pools**: A character with levels in more than one class that grants points to a ki pool has one combined pool. Each class adds the fraction of its level that it uses for its ki pool (1/2 of a monk's or ninja's level, 1/3 of a shigenjo's oracle level). These fractions stack, adding together and rounding down only at the end, as [[rangoric-srd/rules/Base Attack Bonus|base attack bonus]] does, to determine the total number of ki points in the combined pool, but only one ability score modifier is added to the total. A 3rd-level monk and 3rd-level ninja, for example, has 1 1/2 + 1 1/2 = 3 ki points plus one ability score modifier. The choice of which score to use is made when the second class ability is gained, and once made, the choice is set. The character can use ki points from this pool to power the abilities of every class she possesses that grants a ki pool. ^ki-pool-combining

**Needing a Ki Pool**: A feat, item or ability that requires a ki pool (or the ki pool class feature) accepts a ki pool from any source. ^ki-pool-requirements

Ki pools come from the [[rangoric-srd/classes/Monk#^monk-ki-pool|monk]] (3rd level), the [[rangoric-srd/classes/Ninja#^ninja-ki-pool|ninja]] (2nd), the [[rangoric-srd/class-options/archetypes/oracle/Shigenjo (Archetype)|shigenjo]] oracle and [[rangoric-srd/class-options/archetypes/warpriest/Sacred Fist (Archetype)|sacred fist]] warpriest (7th), and the [[rangoric-srd/class-options/rogue-talents/Ki Pool (Rogue Talent)|ki pool]] rogue talent.
