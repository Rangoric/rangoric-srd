---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Human|Human]]"
replaces: "bonus feat"
status: draft
pi-review: 2026-11-08
cards:
  - id: query-human-heart
    name: "Heart of the ... Traits"
    tags: [query]
    find:
      - cards-by-tags: ancestry-choice/human-heart
  - id: human-mixed-heritage
    name: "Mixed Heritage"
    tags: [ancestry-slot/human-bonus-feat]
    prerequisites:
      - query: query-human-heart
        count: 1
    decks:
      - id: mixed-heritage
        name: "Mixed Heritage"
        capacity:
          - tag: ancestry-choice/human-heart
            value: 1
---

# Mixed Heritage

**Ancestry**: [[rangoric-srd/ancestries/Human|Human]]. **Replaces**: bonus feat.

Often human civilization is defined by more than one characteristic. A human with this trait may select a second "Heart of the" ancestry trait.
