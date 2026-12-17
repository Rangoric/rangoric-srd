---
srd-type: "tag"
section: "Tags"
status: draft
pi-review: 2026-12-16
used-as: [card tag]
goes-on: [cards]
home: ["[[rangoric-srd/rules/Ability Scores|Ability Scores]]"]
---

# spellcasting-ability

The ability a class casts its spells with, which gives its bonus spells per day ([[rangoric-srd/rules/Ability Scores|Ability Scores]]). Written `spellcasting-ability/<value>` on each class's abstract Spellcasting card as the class's default; a card that switches the class to another ability carries it beside [[rangoric-srd/tags/spellcasting-ability-for|spellcasting-ability-for]]`/<class>` instead. Hosts don't read the tag: they ask Ability Scores' Spells per Day query with the class's two tags, and it counts the ability the class casts with. The values:

- `spellcasting-ability/charisma`
- `spellcasting-ability/intelligence`
- `spellcasting-ability/wisdom`
