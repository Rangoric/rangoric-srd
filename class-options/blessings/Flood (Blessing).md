---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: flood-blessing
    name: "Flood Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: flood-blessing-minor
        name: "Minor Power"
        cards: [flood-blessing-lasting-breath]
      - id: flood-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/flood
            value: query-warpriest-major-blessing
  - id: flood-blessing-lasting-breath
    name: "Lasting Breath"
    tags: [blessing-power]
  - id: flood-blessing-tsunami-burst
    name: "Tsunami Burst"
    tags: [blessing-power, blessing-power/flood]
---

# Flood Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]]. You see proof of your convictions in the churning waters of a flood._

**Deities**: Evil deities that offer the [[rangoric-srd/class-options/blessings/Water (Blessing)|Water blessing]] or nonevil deities with disasters in their portfolios.

**Lasting Breath (minor)**: You can touch an ally to bless it with an extra reserve of breath. For 1 minute, while the ally holds its breath, standard and full actions don’t decrease the number of rounds the ally can hold its breath (see [[rangoric-srd/rules/Wilderness, Weather, and Environment#Suffocation|holding one’s breath]]).

**Tsunami Burst (major)**: At 10th level, when you are hit by a melee attack, you can invoke this blessing as an immediate action. A wave of water blasts out from you at your attacker, attempting a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] combat maneuver check using your CMB but adding your Wisdom modifier instead of your Strength modifier.
