---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-16
used-as: [card tag]
goes-on: [cards]
home: ["[[rangoric-srd/spells/Magic Overview|Magic Overview]]"]
---

# spellcasting

One row of a class's spellcasting table: the spells per day, and the spells known where the class has them, that one level of spellcasting gives. A character holds one row for each level of his spellcasting level in the class, so counting his rows gives that number (`query-spellcasting-level`, in [[rangoric-srd/spells/Magic Overview|Magic Overview]], passed the class's tag). It is not his caster level: a row that gives spells is built on the class's abstract Spellcasting card, which adds 1 to the class's caster level, and bonuses, penalties and negative levels then change caster level alone.

Every class has rows 1 to 20. A class level that casts, or that will at a later level, has a Spellcasting deck taking one row of its class, and each row from the 2nd up asks for the rows before it, so a character holds them in order. A class with no caster level before 4th level (the paladin, antipaladin, ranger and bloodrager) has rows 1 to 3 that carry only `spellcasting` and the class's tag, not the Spellcasting card's other tags or its effects: they count toward spellcasting level and give no spells and no caster level.

A level that advances another class's spellcasting, as a paragon's Spells per Day does, has a Spellcasting deck taking a row of that class, and the row's own prerequisites hand it the next row of a class the character already has. A level that advances whichever class the character had "before adding the level" names the shared deck `added-spellcasting-level` ([[rangoric-srd/spells/Magic Overview|Magic Overview]]), which takes one row of any class the character had a level in as of that level (`as-of: levels`), whether or not the class casts yet. It lists no classes: a new class needs only its rows, tagged `spellcasting/<class>`, and its levels, tagged `class-level/<class>` with the same word. A level that casts as another class does, as a nymph's casts as a druid, has a deck taking that class's rows; the druid's row 1 asks for no druid level, so she can start there.

Written `spellcasting/<value>` for the class, on every row of the class: the class's Spellcasting deck takes only its own rows, and `query-spellcasting-level` counts the ones a character holds. The values:

- `spellcasting/adept`
- `spellcasting/alchemist`
- `spellcasting/antipaladin`
- `spellcasting/arcanist`
- `spellcasting/bard`
- `spellcasting/bloodrager`
- `spellcasting/cleric`
- `spellcasting/druid`
- `spellcasting/hunter`
- `spellcasting/inquisitor`
- `spellcasting/investigator`
- `spellcasting/magus`
- `spellcasting/medium`
- `spellcasting/mesmerist`
- `spellcasting/occultist`
- `spellcasting/oracle`
- `spellcasting/paladin`
- `spellcasting/psychic`
- `spellcasting/ranger`
- `spellcasting/shaman`
- `spellcasting/skald`
- `spellcasting/sorcerer`
- `spellcasting/spiritualist`
- `spellcasting/summoner`
- `spellcasting/warpriest`
- `spellcasting/witch`
- `spellcasting/wizard`
