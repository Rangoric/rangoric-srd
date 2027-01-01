---
srd-type: "feat"
section: "Feats"
prerequisites: "Weapon Proficiency (crossbow type chosen) or Exotic Weapon Proficiency (firearms)."
status: draft
pi-review: 2026-11-10
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "The time required for you to reload your chosen type of weapon is reduced to a free action (for a hand or light crossbow), a move action (for heavy crossbow or one-handed firearm), or a standard action (two-handed firearm)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: rapid-reload
    name: "Rapid Reload"
    tags: [combat-style/crossbow, feat, fighter-bonus, magus-bonus, unique]
    pick-tags: [weapon, rapid-reload-type] # a type of firearm, or the hand, light or heavy crossbow
    prerequisites:
      - query: query-weapon-proficient
        about: pick
        minimum: 1
        as-of: levels
    effects:
      - on: Load Quicker # a Load of the weapon picked is one step quicker: a light or hand crossbow's free action, a one-handed firearm's move action, a two-handed firearm's standard action; the heavy crossbow's own query counts it twice
        type: rapid-reload
        magnitude: 1
        for: pick
---

# Rapid Reload

_Fighter bonus feat_

- **Prerequisites** Weapon Proficiency (crossbow type chosen) or [[rangoric-srd/feats/Exotic Weapon Proficiency|Exotic Weapon Proficiency]] (firearms)

Choose a type of crossbow (hand, light, or heavy) or a type of one-handed or two-handed firearm.

**Benefit**: The time required for you to reload your chosen type of weapon is reduced to a free action (for a hand or light crossbow), a move action (for heavy crossbow or one-handed [[rangoric-srd/equipment/Firearms|firearm]]), or a standard action (two-handed firearm). Reloading a crossbow or firearm still provokes attacks of opportunity.

If you have selected this feat for a hand crossbow or light crossbow, you may fire that weapon as many times in a full-attack action as you could attack if you were using a bow.

**Normal**: A character without this feat needs a move action to reload a hand or light crossbow, a standard action to reload a one-handed firearm, or a full action to load a heavy crossbow or a two-handed firearm.

**Special**: You can gain Rapid Reload multiple times. Each time you take the feat, it applies to a new type of crossbow or a new type of firearm.
