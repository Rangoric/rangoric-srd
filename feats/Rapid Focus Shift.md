---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 5th, mental focus class feature."
status: draft
pi-review: 2026-11-17
kind: "Feat"
summary: "Once per day, you can take a full action to shift mental focus from one implement to another. You must be undisturbed and able to concentrate."
cssclasses: [srd-card, srd-feat]
cards:
  - id: rapid-focus-shift
    name: "Rapid Focus Shift"
    tags: [feat]
    prerequisites:
      - query: query-caster-level
        minimum: 5
        as-of: levels
      - query: query-mental-focus-pool
        minimum: 1
        as-of: levels
---

# Rapid Focus Shift

_Feat_

- **Prerequisites** Caster level 5th, [[rangoric-srd/classes/Occultist#^occultist-mental-focus|mental focus]] class feature

You can move mental focus from one implement to another more quickly than usual.

**Benefit**: Once per day, you can take a full action to [[rangoric-srd/classes/Occultist#^occultist-shift-focus|shift mental focus]] from one implement to another. You must be undisturbed and able to concentrate. If you take any damage during the transfer, you must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] (DC = 10 + the number of points of damage taken) to complete the transfer. If you fail this check, you lose the points of mental focus instead of moving them from one implement to the other.

**Normal**: Shifting focus between two implements takes 1 minute of quiet contemplation.

**Special**: You can take this feat multiple times. Each time you do, you gain an additional daily use of Rapid Focus Shift.
