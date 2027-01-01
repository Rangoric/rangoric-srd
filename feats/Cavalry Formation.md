---
srd-type: "feat"
section: "Feats"
prerequisites: "Mounted Combat."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "You and your mount can overlap the space of mounts whose riders have this feat, although no more than two creatures can share any one square."
cssclasses: [srd-card, srd-feat]
cards:
  - id: cavalry-formation
    name: "Cavalry Formation"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: mounted-combat
        count: 1
        as-of: levels
---

# Cavalry Formation

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Mounted Combat|Mounted Combat]]

You are skilled at riding in close formation with your mounted allies without impeding your effectiveness on the battlefield.

**Benefit**: You and your mount can overlap the space of mounts whose riders have this feat, although no more than two creatures can share any one square. Further, you can [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] through a space containing an allied mount if that mount’s rider has this feat, although the space from which you make your charge attack must comply with this feat’s other benefit or be unoccupied.
