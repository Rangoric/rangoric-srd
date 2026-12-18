---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +9, bite attack."
status: draft
pi-review: 2026-11-09
tags: [fighter-bonus, teamwork]
cards:
  - id: snapping-flank
    name: "Snapping Flank"
    # The note also asks for a bite attack: no natural attack is a card yet (workshop #1147),
    # so the card asks base attack bonus +9 only.
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-base-attack-bonus
        minimum: 9
        as-of: levels
---

# Snapping Flank

You can make a swift bite attack against a flanked foe.

**Prerequisites**: Base attack bonus +9, bite attack.

**Benefit**: Whenever you are [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] with an ally who also has this feat, as a swift action you can make a bite attack against the opponent you and your ally are flanking.
