---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Catfolk|Catfolk]]"
replaces: "natural hunter"
status: draft
pi-review: 2026-11-10
cards:
  - id: catfolk-cats-claws
    name: "Cat's Claws"
    tags: [ancestry-slot/catfolk-natural-hunter]
    on: Proficient # equipment/weapons/Claw Blades
    type: base
    magnitude: 1
    for: claw-blades
    decks:
      - id: natural-weapons
        name: "Natural Weapons"
        cards: [claw, claw-second]
  - id: query-catfolk-cats-claws # 1 for a catfolk, or one who counts as it, with this trait itself: claws from elsewhere don't count
    name: "Catfolk with Cat's Claws"
    tags: [query]
    steps:
      - add-query: query-ancestry-catfolk
      - at-most: 1
      - multiply-query: query-card-by-id
        query-params:
          id: catfolk-cats-claws
      - at-most: 1
---

# Cat's Claws

**Ancestry**: [[rangoric-srd/ancestries/Catfolk|Catfolk]]. **Replaces**: natural hunter.

Some catfolk have stronger and more developed claws than other members of their ancestry, and can use them to make attacks. Catfolk with this ancestry trait have a pair of claws they can use as [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^natural-weapons|natural weapons]]. These claws are primary attacks that deal 1d4 points of damage.
