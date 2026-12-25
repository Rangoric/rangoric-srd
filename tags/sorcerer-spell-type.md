---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-25
used-as: [card tag]
goes-on: [bloodline arcana cards]
home: ["[[rangoric-srd/classes/Sorcerer|Sorcerer]]"]
---

# sorcerer-spell-type

A card that changes which type of spells a [[rangoric-srd/classes/Sorcerer|sorcerer]]'s spells count as, such as the [[rangoric-srd/class-options/bloodlines/Psychic Bloodline|Psychic Bloodline]]'s arcana ("count as psychic instead of arcane"). It carries one type beside this tag, `spell-type/<type>` ([[rangoric-srd/tags/spell-type|spell-type]]). A swap is two cards, one for the type gained and one, among its starting cards, for the type lost. `query-sorcerer-spells-count-as` reads them; the sorcerer's Spellcasting rows keep their own `spell-type/arcane`.

Written `sorcerer-spell-type/<value>`. The values:

- `sorcerer-spell-type/gained`
- `sorcerer-spell-type/lost`
