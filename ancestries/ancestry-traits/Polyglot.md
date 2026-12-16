---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Halfling|Halfling]]"
replaces: "keen senses, and changes languages"
status: draft
pi-review: 2026-11-08
cards:
  - id: halfling-polyglot
    name: "Polyglot"
    tags: [ancestry-slot/halfling-keen-senses, ancestry-slot/halfling-languages]
    on: Linguistics
    type: ancestry
    magnitude: 2
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common, language-halfling]
      - id: halfling-polyglot-language
        name: "One Other Language"
        capacity:
          - tag: ancestry-choice/halfling-polyglot-language
            value: 1
  - id: halfling-polyglot-language
    name: "Polyglot Language"
    tags: [ancestry-choice/halfling-polyglot-language, unique]
    pick-tags: [language]
    prerequisites:
      - query: query-language-known
        about: pick
        maximum: 0
      - query: query-secret-language
        about: pick
        maximum: 0
    on: Known Language
    type: base
    magnitude: 1
    for: pick
---

# Polyglot

**Ancestry**: [[rangoric-srd/ancestries/Halfling|Halfling]]. **Replaces**: keen senses, and changes languages.

Some halflings, especially those who spend a lot of time traveling, develop a talent for learning new languages. These halflings gain a +2 ancestry bonus on [[rangoric-srd/skills/Linguistics|Linguistics]] checks. Halflings with this ancestry trait also begin play with the ability to speak Common, Halfling, and any one other language of their choice (except for secret languages, such as Druidic) in addition to bonus languages due to high Intelligence. They still gain the normal list of halfling bonus languages.
