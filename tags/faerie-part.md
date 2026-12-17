---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-17
used-as: [card tag]
goes-on: [faerie trait cards, a sprite's fly speed, a bogie's darkvision]
home: ["[[rangoric-srd/ancestries/Faerie|Faerie]]"]
---

# faerie-part

The body part a [[rangoric-srd/ancestries/Faerie#Faerie Traits|faerie trait]] shapes, where the table has more than one row for it: a faerie has one of each, so it holds at most one card with the tag, as it is built or later.

Written `faerie-part/<part>`. Each faerie trait with it has the prerequisite `query-faerie-part` (passed its tag) at most 0: a card never counts for itself, so it is refused while the character holds another trait of the same part. Body, Snake-Like is `faerie-part/legs`, since a serpent body takes the place of legs. Parts with one row (antennae, ears, nose) need no tag: `unique` already allows one. Size is `faerie-size`. Body, Unusual, the GM's catch-all, has none.

An ancestry trait that is a body part carries the tag too, so a faerie trait of that part is refused: a sprite's fly speed is its pair of wings (`faerie-part/wings`) and a bogie's darkvision its eyes (`faerie-part/eyes`). Low-light vision, which faeries, sprites and feeorin have, isn't a kind of eyes: Eyes, Big and Eyes, Dark build on it.

The values:

- `faerie-part/claws`
- `faerie-part/eyes`
- `faerie-part/fangs`
- `faerie-part/horns`
- `faerie-part/legs`
- `faerie-part/skin`
- `faerie-part/tail`
- `faerie-part/wings`
