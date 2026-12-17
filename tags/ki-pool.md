---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-16
used-as: [card tag]
goes-on: [cards]
home: ["[[rangoric-srd/rules/Ki Pool|Ki Pool]]"]
---

# ki-pool

A card that grants a ki pool, built on the abstract Ki Pool card of [[rangoric-srd/rules/Ki Pool|Ki Pool]]: the monk's, the ninja's and the [[rangoric-srd/class-options/rogue-talents/Ki Pool (Rogue Talent)|ki pool rogue talent]]'s. A character's ki points are spent from the first card with this tag (`of-tags: ki-pool`), but the points spent are counted over every such card (`pool-tag: ki-pool` on `ki-spent`), so pools from several features are one pool, and a feat that needs a ki pool counts these cards.

Written `ki-pool/<value>` for the family. The values:

- `ki-pool/class`: a pool a class grants (the monk's, the ninja's), counted for the combined pool's ability choice; the [[rangoric-srd/class-options/rogue-talents/Ki Pool (Rogue Talent)|ki pool rogue talent]]'s pool doesn't take it, so it never brings on the choice.
- `ki-pool/monk`: the monk's pool; monk levels add to the pool while it is held.
- `ki-pool/ninja`: the ninja's pool; ninja levels add to the pool while it is held.
