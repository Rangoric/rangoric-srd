---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-05
used-as: [note tag, card tag]
goes-on: [monsters]
home: ["[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^monster-tags|Monster Types, Subtypes, and Special Abilities]]"]
---

# creature-type

The creature type a monster has; the tag always matches the note's `creature-type:`. A card that writes `creature-type:` (an ancestry, a monster's level) gets it as a card tag without writing the tag, so a query can ask what a creature is (`query-is-creature`, [[rangoric-srd/ancestries/PC Ancestries|PC Ancestries]]): channel energy reads `creature-type/undead` and `creature-type/construct` to know which creatures it heals or harms ([[rangoric-srd/combat/Combat Special Attacks#^channel-energy|Combat Special Attacks]]). Whether a creature has a Constitution score reads them too: constructs and undead have none (`query-has-constitution`, [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^nonabilities|Monster Types, Subtypes, and Special Abilities]]), so they are destroyed at 0 hit points. Immunity to nonlethal damage reads them as well: constructs and undead are not subject to it (`query-nonlethal-immune`, [[rangoric-srd/combat/Injury and Death#Nonlethal Damage|Injury and Death]]).

Written `creature-type/<value>`. The values:

- `creature-type/aberration`
- `creature-type/animal`
- `creature-type/construct`
- `creature-type/dragon`
- `creature-type/fey`
- `creature-type/humanoid`
- `creature-type/magical-beast`
- `creature-type/monstrous-humanoid`
- `creature-type/ooze`
- `creature-type/outsider`
- `creature-type/plant`
- `creature-type/undead`
- `creature-type/vermin`
