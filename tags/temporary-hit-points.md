---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-18
used-as: [card tag]
goes-on: [temporary hit point cards]
home: ["[[rangoric-srd/combat/Injury and Death#Temporary Hit Points|Injury and Death]]"]
---

# temporary-hit-points

A card that holds temporary hit points, one card per source, always in `buffs`. It declares a `temporary-hit-points` scalar with no `max` and a `start` of 0 or more (a card without it, with a `max` or with a negative `start` is `bad_scalars`), and the Add that gives them starts it with a number or a query answer that ends `at-least: 0`. They count toward current hit points (`query-temporary-hit-points`), lethal damage comes off them before it lands, newest card first, and they are gone with the card.
