---
srd-type: "feat"
section: "Feats"
prerequisites: "Investigator talent class feature."
status: draft
pi-review: 2026-11-10
kind: "Feat"
summary: "You gain one additional investigator talent. You must meet the prerequisites for this investigator talent."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-investigator-talent
    name: "Extra Investigator Talent"
    tags: [feat]
    prerequisites:
      - query: query-investigator-level
        minimum: 3
        as-of: levels
    decks:
      - id: extra-investigator-talent-pick
        name: "Investigator Talent"
        capacity:
          - tag: option-type/investigator-talent
            value: 1
          - tag: investigator-talent-level/5
            value: query-investigator-talent-level-5
          - tag: investigator-talent-level/7
            value: query-investigator-talent-level-7
          - tag: investigator-talent-level/9
            value: query-investigator-talent-level-9
          - tag: investigator-talent-level/11
            value: query-investigator-talent-level-11
          - tag: investigator-talent-level/13
            value: query-investigator-talent-level-13
          - tag: investigator-talent-level/15
            value: query-investigator-talent-level-15
          - tag: investigator-talent-level/17
            value: query-investigator-talent-level-17
          - tag: investigator-talent-level/19
            value: query-investigator-talent-level-19
---

# Extra Investigator Talent

_Feat_

- **Prerequisites** [[rangoric-srd/classes/Investigator#^investigator-investigator-talent|Investigator talent]] class feature

You learn a new way to use your training and inspiration.

**Benefit**: You gain one additional [[rangoric-srd/classes/Investigator#^investigator-investigator-talent|investigator talent]]. You must meet the prerequisites for this investigator talent.

**Special**: You can take this feat multiple times. Each time you do, you gain another investigator talent.
