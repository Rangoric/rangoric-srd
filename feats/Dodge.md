---
srd-type: "feat"
section: "Feats"
prerequisites: "Dex 13."
status: draft
pi-review: scanned 2026-10-15
tags: [rangoric, rangoric/feat, fighter-bonus]
cards:
  - id: dodge
    name: "Dodge"
    tags: [feat, fighter-bonus]
    prerequisites:
      - query: query-dexterity
        minimum: 13
    on: AC
    type: dodge
    magnitude: 1
---

# Dodge

**Prerequisite**: Dex 13.

**Benefit**: During your action, you designate an opponent and receive a +1 dodge bonus to Armor Class against attacks from that opponent. You can select a new opponent on any action.

A condition that makes you lose your Dexterity bonus to Armor Class (if any) also makes you lose dodge bonuses. Also, dodge bonuses stack with each other, unlike most other types of bonuses.
