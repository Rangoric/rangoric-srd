---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2027-01-02
used-as: [card tag]
goes-on: [bleeding cards]
home: ["[[rangoric-srd/rules/conditions/Bleed (Condition)|Bleed]]"]
---

# bleed

A card that makes its holder bleed hit points each turn: Bleeding, in his `penalties`, whose `bleed` scalar says how many. `query-bleed-damage` adds it up, the game takes Bleed for him at the start of his turn while that is 1 or more, and any healing ends the card (`query-any-healing-ends`, [[rangoric-srd/combat/Injury and Death|Injury and Death]]). Bleeding is `unique`, since bleed doesn't stack: what adds it first takes off a bleed no worse than its own, and leaves a worse one.
