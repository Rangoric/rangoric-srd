---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-30
used-as: [card tag]
goes-on: [ancestries, monsters, ancestry trait cards, Ancestral Heritage choices]
home: ["[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities|Monster Types, Subtypes, and Special Abilities]]"]
---

# creature-subtype

A creature subtype a character or monster has. A card that writes `creature-subtype:` (an ancestry, a monster's level) gets one tag for each subtype without writing the tag. No card gives `creature-subtype/elemental` yet: it is what an elemental's would, and immunity to poison reads it (`query-immune-to-poison`, [[rangoric-srd/rules/Afflictions#^poison-immunities|Afflictions]]). Immunity to bleed reads it too, with `creature-subtype/behemoth` and `creature-subtype/kami`, which no card gives yet either (`query-immune-to-bleed`, [[rangoric-srd/rules/conditions/Bleed (Condition)|Bleed]]). Queries read these tags to know what a foe is: `query-is-creature` asks for a creature of a subtype, `query-is-humanoid-of` for a humanoid of one ([[rangoric-srd/ancestries/PC Ancestries|PC Ancestries]]).

A card that makes its holder count as another ancestry, or gives a subtype, writes the tags itself: `creature-type/humanoid` with the `creature-subtype/` tags of that ancestry's own card, both on the one card (Scion of Humanity, Throwback, each choice of Ancestral Heritage), so an effect on those creatures reaches the holder.

Written `creature-subtype/<value>`. The values:

- `creature-subtype/aquatic`
- `creature-subtype/avian`
- `creature-subtype/behemoth`
- `creature-subtype/canine`
- `creature-subtype/caprine`
- `creature-subtype/catfolk`
- `creature-subtype/changeling`
- `creature-subtype/deep-one`
- `creature-subtype/dhampir`
- `creature-subtype/dwarf`
- `creature-subtype/elemental`
- `creature-subtype/elf`
- `creature-subtype/feline`
- `creature-subtype/giant`
- `creature-subtype/gnoll`
- `creature-subtype/gnome`
- `creature-subtype/goblinoid`
- `creature-subtype/grippli`
- `creature-subtype/halfling`
- `creature-subtype/human`
- `creature-subtype/kami`
- `creature-subtype/kitsune`
- `creature-subtype/native`
- `creature-subtype/orc`
- `creature-subtype/ratfolk`
- `creature-subtype/reptilian`
- `creature-subtype/shapechanger`
- `creature-subtype/strix`
- `creature-subtype/tengu`
- `creature-subtype/vanara`
- `creature-subtype/vishkanya`
