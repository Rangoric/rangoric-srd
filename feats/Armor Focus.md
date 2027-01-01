---
srd-type: "feat"
section: "Feats"
prerequisites: "Base attack bonus +1, proficiency with selected armor."
status: draft
pi-review: 2026-12-07
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "Select one type of armor, such as chain shirt or splint mail. The AC bonus granted by the selected armor increases by 1."
cssclasses: [srd-card, srd-feat]
cards:
  - id: armor-focus
    name: "Armor Focus"
    tags: [feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [armor]
    prerequisites:
      - query: query-armor-proficient
        about: pick
        minimum: 1
        as-of: levels
      - query: query-base-attack-bonus
        minimum: 1
        as-of: levels
    effects:
      - on: Armor # "The AC bonus granted by the selected armor increases by 1"
        type: untyped
        magnitude: 1
        conditional-when-card: pick
      - on: Armor Mastery Armor # its suit can be used with armor mastery feats
        type: base
        magnitude: 1
        conditional-when-card: pick
---

# Armor Focus

_Fighter bonus feat_

- **Prerequisites** Base attack bonus +1, proficiency with selected armor

Your familiarity with a specific type of armor increases the amount of protection you receive from it.

**Benefit**: Select one type of armor, such as chain shirt or splint mail. The AC bonus granted by the selected armor increases by 1.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new type of armor. The Armor Focus feat counts as the [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature for the purpose of [[rangoric-srd/feats/Feats Overview#^armor-mastery-feats|armor mastery feat]] prerequisites and determines what types of armor you can use with armor mastery feats.
