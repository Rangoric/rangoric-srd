---
srd-type: "class-option"
section: "Class Options"
option-type: "vigilante-talent"
class: ["Vigilante"]
tags: [option-type/vigilante-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: vigilante-talent-armor-skin
    name: "Armor Skin"
    tags: [option-type/vigilante-talent, unique]
    effects:
      - on: Acrobatics Armor Check Penalty Ignored # light and medium armor
        type: base
        magnitude: 2
      - on: Escape Artist Armor Check Penalty Ignored
        type: base
        magnitude: 2
      - on: Stealth Armor Check Penalty Ignored
        type: base
        magnitude: 2
      - on: Normal Speed In Armor # full speed in medium armor
        type: base
        magnitude: 1
        conditional-when-query: query-vigilante-level
        conditional-minimum: 8 # "At 8th level"
---

# Armor Skin

_A [[rangoric-srd/classes/Vigilante#^vigilante-vigilante-talent|vigilante talent]] (Ex)._

The vigilante’s armor is like a second skin. He doesn’t apply the armor check penalty for light and medium armor on Acrobatics, Escape Artist, or Stealth checks. This penalty applies on other skill checks as normal.

At 8th level, he can move at full speed in medium armor.
