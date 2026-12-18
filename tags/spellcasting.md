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

One row of a class's spellcasting table: the spells per day, and the spells known where the class has them, that one level of spellcasting gives. Each class's rows are built on its abstract Spellcasting card, which adds 1 to the class's caster level. A class level that casts has a Spellcasting deck taking one row of its class, and each row asks for the rows before it, so a character holds them in order and a class's caster level is the count of its rows. A level that advances another class's spellcasting, as a paragon's Spells per Day does, has a Spellcasting deck taking a row of that class, and the row's own prerequisites hand it the next row of a class the character already casts in. A level that advances a class the character had "before adding the level" has a row for each class, counted by the character's levels in it as of that level (`as-of: levels`), whether or not the class casts yet. A class whose first row is above its 1st level (the paladin, ranger, antipaladin and bloodrager's, at 4th) asks for one level fewer than the row's number, since only a level that adds a level to the class has a deck that takes the row earlier, and counts its class levels together with its placeholders: a level added to the class while it has too few levels for the row takes the class's placeholder card (`<class>-spellcasting-placeholder`), which is tagged `spellcasting` alone, so it shares the deck's one room but gives no spells and no caster level, and is allowed only while the row couldn't take its place; once the row fits, the placeholder shows as unmet and the player swaps it for the row.

Written `spellcasting/<value>` for the class, on that class's Spellcasting card, so every row carries it: the class's Spellcasting deck takes only its own rows, and `query-class-levels` (in [[rangoric-srd/classes/PC Classes|PC Classes]]) counts the rows a character holds. The values:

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
- `spellcasting/nymph`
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
