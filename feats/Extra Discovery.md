---
srd-type: "feat"
section: "Feats"
prerequisites: "Discovery class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You gain one additional discovery. You must meet all of the prerequisites for this discovery."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-discovery
    name: "Extra Discovery"
    tags: [feat]
    prerequisites:
      - query: query-alchemist-level
        minimum: 2
        as-of: levels
    decks:
      - id: extra-discovery-pick
        name: "Discovery"
        capacity:
          - tag: option-type/discovery
            value: 1
          - tag: discovery-level/3
            value: query-discovery-level-3
          - tag: discovery-level/4
            value: query-discovery-level-4
          - tag: discovery-level/6
            value: query-discovery-level-6
          - tag: discovery-level/8
            value: query-discovery-level-8
          - tag: discovery-level/10
            value: query-discovery-level-10
          - tag: discovery-level/12
            value: query-discovery-level-12
          - tag: discovery-level/14
            value: query-discovery-level-14
          - tag: discovery-level/16
            value: query-discovery-level-16
---

# Extra Discovery

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Alchemist#^alchemist-discovery|Discovery]] class feature

You have made a new alchemical discovery.

**Benefit**: You gain one additional [[rangoric-srd/classes/Alchemist#^alchemist-discovery|discovery]]. You must meet all of the prerequisites for this discovery.

**Special**: You can gain Extra Discovery multiple times.
