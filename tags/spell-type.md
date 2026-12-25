---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-18
used-as: [card tag]
goes-on: [spellcasting cards, bloodline arcana cards]
home: ["[[rangoric-srd/spells/Magic Overview|Magic Overview]]"]
---

# spell-type

The type of spells a class casts, as [[rangoric-srd/spells/Magic Overview|Magic Overview]] says spells come in three: `spell-type/arcane`, `spell-type/divine` and `spell-type/psychic`. Written on each caster class's abstract Spellcasting card, read off the class's own Spells feature, so every row of the class carries it; the alchemist and investigator cast extracts, not a type of spell, and carry none. A prerequisite reads it through `query-caster-level-for`, `query-casts-spell-level` and `query-casts-spells`, passing it as `casting` (see Spells and casting in Card Frontmatter); a spell-like ability never counts. `query-cast-is-purely-mental` reads `spell-type/psychic` too: a paralyzed character can still cast that class's spells. A sorcerer's bloodline can change his: a card that does carries the type beside [[rangoric-srd/tags/sorcerer-spell-type|sorcerer-spell-type]], and `query-sorcerer-spells-count-as` reads both. So no query counts the type alone: it counts it beside a class's `spellcasting/<class>`, or asks the queries above, since such a card carries a type, even the one lost, without being a row of any class. The values:

- `spell-type/arcane`
- `spell-type/divine`
- `spell-type/psychic`
