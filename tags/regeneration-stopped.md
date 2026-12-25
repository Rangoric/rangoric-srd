---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-25
used-as: [card tag]
goes-on: [cards]
home: ["[[rangoric-srd/monsters/abilities/Regeneration|Regeneration]]"]
---

# regeneration-stopped

A card that stops the character's [[rangoric-srd/monsters/abilities/Regeneration|regeneration]], so it can die normally: Regeneration Stopped, which damage of a type that stops the creature's regeneration adds for 1 round. `query-regeneration-works` reads it. No card with this tag may come off a dead creature, not even one whose rounds run out: its regeneration would work again and it would be dying, not dead. So a step that counts such a card down or removes it has the prerequisite that `query-is-dead` is 0.
