---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 15, Run."
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "When running or charging, you can make a single direction change of 90 degrees or less. You can’t use this feat while wearing medium or heavy armor, or when carrying a medium or heavy load."
cssclasses: [srd-card, srd-feat]
cards:
  - id: fleet-of-foot
    name: "Fleet of Foot"
    tags: [feat, unique]
    prerequisites:
      - query: query-dexterity
        minimum: 15
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: run
        count: 1
        as-of: levels
    effects:
      - on: Run Direction Changes
        type: untyped
        magnitude: 1
      - on: Run Turn Degrees # "a single direction change of 90 degrees or less"
        type: base
        magnitude: 90
---

# Fleet of Foot

_Feat_

- **Prerequisites** Dex 15, Run

**Benefit**: When running or [[rangoric-srd/combat/Combat Special Attacks#Charge|charging]], you can make a single direction change of 90 degrees or less. You can’t use this feat while wearing medium or heavy armor, or when carrying a medium or heavy load.  If you are charging, you must move in a straight line for 10 feet after the turn to maintain the charge.

**Normal**: Without this feat, you can run or charge only in a straight line.
