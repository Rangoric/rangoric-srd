---
srd-type: "feat"
section: "Feats"
prerequisites: "Duck and Cover."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "Whenever you use Duck and Cover, your ally has evasion or improved evasion, and the attack misses your ally, half of the damage you would have taken is transferred to your ally. (This damage is not reduced by the ally’s evasion or improved evasion.)"
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-duck-and-cover
    name: "Improved Duck and Cover"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: duck-and-cover
        count: 1
        as-of: levels
---

# Improved Duck and Cover

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Duck and Cover|Duck and Cover]]

Your allies’ ability to protect you from damage extends to area attacks.

**Benefit**: Whenever you use Duck and Cover, your ally has [[rangoric-srd/classes/Rogue#^rogue-evasion|evasion]] or [[rangoric-srd/classes/Monk#^monk-improved-evasion|improved evasion]], and the attack misses your ally, half of the damage you would have taken is transferred to your ally. (This damage is not reduced by the ally’s evasion or improved evasion.)
