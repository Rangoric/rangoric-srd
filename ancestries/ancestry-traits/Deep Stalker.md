---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Drow|Drow]]"
replaces: "spell-like abilities"
ancestry-points: 4
status: draft
pi-review: 2026-11-10
tags: [ancestry-trait/movement, ancestry-trait/standard]
cards:
  - id: drow-deep-stalker
    name: "Deep Stalker"
    tags: [ancestry-slot/drow-spell-like-abilities]
    decks:
      - id: drow-deep-stalker-dexterity
        name: "With Dexterity 13"
        cards:
          - id: drow-deep-stalker-nimble-moves # not a conditional-grant: while she has the feat from here she can't choose it too
            name: "Nimble Moves (Dexterity 13)"
            applies-when-query: query-deep-stalker-dexterity
            decks:
              - id: drow-deep-stalker-feat
                name: "Bonus Feat"
                granted: true
                cards: [nimble-moves]
  - id: query-deep-stalker-dexterity # 1 with a Dexterity of 13 or higher, else 0
    name: "Dexterity 13 or Higher"
    tags: [query]
    steps:
      - add-query: query-dexterity
      - subtract: 12
      - at-least: 0
      - at-most: 1
---

# Deep Stalker

**Ancestry**: [[rangoric-srd/ancestries/Drow|Drow]]. **Replaces**: spell-like abilities.

The lands outside of drow cities, from rough-hewn tunnels to rocky caverns, are treacherous to navigate. Drow with this ancestry trait may move through difficult terrain without penalty while underground. In addition, drow with a Dexterity of 13 or higher gain [[rangoric-srd/feats/Nimble Moves|Nimble Moves]] as a bonus feat.
