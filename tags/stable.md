---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-19
used-as: [card tag]
goes-on: [cards]
home: ["[[rangoric-srd/rules/Special Abilities and Conditions#^stable|Special Abilities and Conditions]]"]
---

# stable

A card that keeps the character from dying: Stable and Stable and Conscious, which make him [[rangoric-srd/rules/Special Abilities and Conditions#^stable|stable]], and one fighting on below 0 hit points (a half-orc's Orc Ferocity, or Diehard's choice to act as disabled). The Stabilize action and spell, a heal, the character's own check at the start of his turn (Check to Stabilize, or Stabilize Automatically for one who needs none) and a game add Stable when a dying character becomes stable, and `query-is-stable`, `query-is-dying` and `query-holds-stable` ([[rangoric-srd/combat/Injury and Death|Injury and Death]]) read the tag at negative hit points. `query-standard-action-damage-ends` and `query-healing-ends` name the cards they end, Stable and Stable and Conscious, not the tag: a stable character's standard action ends them with its point of damage, and a heal to 0 hit points or more ends them. That heal ends Diehard's state too, which the point of damage leaves; a half-orc's fighting on ends with his next turn.
