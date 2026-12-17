---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-11-02
cards:
  - id: intimidating-prowess
    name: "Intimidating Prowess"
    tags: [bloodrager-bonus/abyssal, bloodrager-bonus/destined, bloodrager-bonus/fey, bloodrager-bonus/infernal, bloodrager-bonus/undead, combat-style/menacing, feat, unique]
  - id: query-intimidating-prowess-strength
    name: "Intimidating Prowess"
    tags: [query]
    steps:
      - add-query: query-strength-modifier
      - multiply-query: query-card-by-id
        query-params:
          id: intimidating-prowess
---

# Intimidating Prowess

Your physical might is intimidating to others.

**Benefit**: Add your Strength modifier to [[rangoric-srd/skills/Intimidation|Intimidation]] checks, as well as your Charisma modifier.
