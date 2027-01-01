---
srd-type: "feat"
section: "Feats"
prerequisites: "Channel energy class feature, or another ability to turn or command creatures."
status: draft
pi-review: 2026-11-06
kind: "Feat"
summary: "You can channel energy four more times per day. If you have an ability to turn or command creatures that has uses of its own (such as the Plant domain’s), it also gains four uses per day."
cssclasses: [srd-card, srd-feat]
cards:
  - id: extra-channel
    name: "Extra Channel"
    tags: [feat]
    pick-tags: [channel-energy-kind]
    prerequisites:
      - query: query-channel-energy
        minimum: 1
        as-of: levels
    on: Channel Energy Uses
    type: untyped
    magnitude: 4
    for: pick
---

# Extra Channel

_Feat_

- **Prerequisites** [[rangoric-srd/combat/Combat Special Attacks#^channel-energy|Channel energy]] class feature, or another ability to turn or command creatures

You can channel divine energy more often.

**Benefit**: You can channel energy four more times per day. If you have an ability to turn or command creatures that has uses of its own (such as the [[rangoric-srd/class-options/domains/Plant Domain|Plant domain]]’s), it also gains four uses per day.

**Normal**: The class that grants channel energy says how many times per day you can use it.

**Special**: You can gain Extra Channel multiple times. Its effects stack.
