---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-16
used-as: [card tag]
goes-on: [ancestry trait cards, Ancestral Heritage choices]
home: ["[[rangoric-srd/feats/Ancestral Heritage|Ancestral Heritage]]"]
---

# counts-as-ancestry

A card with the tag makes its holder count as that ancestry for any effects related to ancestry. Each `query-ancestry-<ancestry>` finds the ancestry's own card and every card with the tag.

A character who only has an ancestry's subtype doesn't carry the tag: she counts as that ancestry for prerequisites and nothing else ([[rangoric-srd/ancestries/ancestry builder/Ancestry Builder|Ancestry Builder]], Humanoid). The ancestry's query names her card instead: the drow in `query-ancestry-elf`, the duergar in `query-ancestry-dwarf`, the svirfneblin in `query-ancestry-gnome`, the deep one hybrid and the gillman's Throwback in `query-ancestry-human`. So a prerequisite asks these queries, itself or through a query card that only prerequisites read. An effect that is for members of an ancestry finds the ancestry's card and the tag itself.

Written `counts-as-ancestry/<ancestry id>`. Elf Blood, Orc Blood and Scion of Humanity carry it, since a half-elf is considered both an elf and a human, a half-orc both a human and an orc, and an aasimar with Scion of Humanity a human, and each choice of Ancestral Heritage carries the chosen ancestry's. Such a card carries that ancestry's creature type and subtypes as tags too ([[rangoric-srd/tags/creature-subtype|creature-subtype]]), unless its holder's own card already has them, as a half-elf's and a half-orc's do. The values:

- `counts-as-ancestry/catfolk`
- `counts-as-ancestry/changeling`
- `counts-as-ancestry/deep-one-hybrid`
- `counts-as-ancestry/dhampir`
- `counts-as-ancestry/dover`
- `counts-as-ancestry/drow`
- `counts-as-ancestry/duergar`
- `counts-as-ancestry/dwarf`
- `counts-as-ancestry/elf`
- `counts-as-ancestry/gillman`
- `counts-as-ancestry/gnoll`
- `counts-as-ancestry/gnome`
- `counts-as-ancestry/goblin`
- `counts-as-ancestry/grippli`
- `counts-as-ancestry/half-elf`
- `counts-as-ancestry/half-orc`
- `counts-as-ancestry/halfling`
- `counts-as-ancestry/hobgoblin`
- `counts-as-ancestry/human`
- `counts-as-ancestry/kitsune`
- `counts-as-ancestry/knuk`
- `counts-as-ancestry/kobold`
- `counts-as-ancestry/lizardfolk`
- `counts-as-ancestry/merfolk`
- `counts-as-ancestry/ogre`
- `counts-as-ancestry/orc`
- `counts-as-ancestry/picker`
- `counts-as-ancestry/ratfolk`
- `counts-as-ancestry/strix`
- `counts-as-ancestry/svirfneblin`
- `counts-as-ancestry/tengu`
- `counts-as-ancestry/valco`
- `counts-as-ancestry/vanara`
- `counts-as-ancestry/vishkanya`
- `counts-as-ancestry/vogel`
