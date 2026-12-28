---
srd-type: "class-option"
section: "Class Options"
option-type: "bloodline"
class: ["Sorcerer"]
ancestry: "[[rangoric-srd/ancestries/Kobold|kobolds]]"
tags: [option-type/bloodline]
status: draft
pi-review: 2026-11-10
cards:
  - id: kobold-bloodline
    name: "Kobold Bloodline"
    tags: [option-type/bloodline]
    prerequisites:
      - query: query-ancestry-kobold
        count: 1
        as-of: levels
    decks:
      - id: kobold-bloodline-class-skills
        name: "Class Skills"
        cards: [class-skill-engineering]
      - id: kobold-bloodline-features
        name: "Bloodline Features"
        granted: true
        cards: [kobold-bloodline-arcana, kobold-bloodline-trap-rune]
      - id: kobold-bloodline-feats
        name: "Bloodline Feats"
        capacity:
          - tag: sorcerer-bonus/kobold
            value: query-sorcerer-bloodline-feats
  - id: kobold-bloodline-arcana
    name: "Kobold Bloodline Arcana"
  - id: kobold-bloodline-trap-rune
    name: "Trap Rune"
    tags: [sorcerer-bloodline-power/1]
    prerequisites:
      - query: query-ancestry-kobold
        count: 1
        as-of: levels
  - id: kobold-bloodline-trap-sense
    name: "Trap Sense"
    tags: [sorcerer-bloodline-power/3]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kobold-bloodline
        count: 1
  - id: kobold-bloodline-arcane-ambush
    name: "Arcane Ambush"
    tags: [sorcerer-bloodline-power/9]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kobold-bloodline
        count: 1
  - id: kobold-bloodline-earth-glide
    name: "Earth Glide"
    tags: [sorcerer-bloodline-power/15]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kobold-bloodline
        count: 1
  - id: kobold-bloodline-nimble-walker
    name: "Nimble Walker"
    tags: [sorcerer-bloodline-power/20]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kobold-bloodline
        count: 1
---

# Kobold Bloodline

While many kobold sorcerers tout their purely draconic bloodline, over generations of eldritch training, some such spellcasters have created a bloodline that, while tinged with some draconic magic, is the embodiment of the ancestry's virtue distilled into arcane form. Many practitioners of this bloodline go on to lead powerful kobold tribes.

**Ancestry**: a bloodline of [[rangoric-srd/ancestries/Kobold|kobold]] sorcerers, from the kobold's ancestry options.

**Class Skill**: [[rangoric-srd/skills/Engineering|Engineering]].

**Bonus Spells**: _[[rangoric-srd/spells/Alarm|alarm]]_ (3rd), _[[rangoric-srd/spells/Create Pit|create pit]]_ (5th), _[[rangoric-srd/spells/Explosive Runes|explosive runes]]_ (7th), _[[rangoric-srd/spells/Dragon’s Breath|dragon’s breath]]_ (9th), _[[rangoric-srd/spells/Transmute Rock to Mud|transmute rock to mud]]_ (11th), _[[rangoric-srd/spells/Guards and Wards|guards and wards]]_ (13th), _[[rangoric-srd/spells/Delayed Blast Fireball|delayed blast fireball]]_ (15th), _[[rangoric-srd/spells/Form of the Dragon III|form of the dragon III]]_ (17th), _[[rangoric-srd/spells/Imprisonment|imprisonment]]_ (19th).

**Bonus Feats**: [[rangoric-srd/feats/Combat Casting|Combat Casting]], [[rangoric-srd/feats/Defensive Combat Training|Defensive Combat Training]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Initiative|Improved Initiative]], [[rangoric-srd/feats/Lightning Reflexes|Lightning Reflexes]], [[rangoric-srd/feats/Silent Spell|Silent Spell]], [[rangoric-srd/feats/Skill Focus|Skill Focus]] (Perception).

**Bloodline Arcana**: Whenever you cast a spell against a creature that is denied its Dexterity bonus to AC, increase that spell's DC by +2.

## Bloodline Powers

Like all kobolds, you have a natural talent for ambushing, creating traps, and mining. As your power increases, you discover ever more useful ways to blend your magic with these instinctive talents.

**Trap Rune (Sp)**: At 1st level, as a standard action, you can sketch a single, nearly invisible magical rune on any 5-foot-square solid surface. When you create a rune, pick one of the following energy types: acid, cold, electricity, or fire. While the rune is active, the next creature other than you who steps on or touches the rune's area causes the rune to explode. The rune's explosion deals a number of points of energy damage equal to 1d8 + 1 per sorcerer level you possess to anything in its square. It attacks Reflex at 1/2 your sorcerer level + your Charisma modifier, and a miss halves the damage. The rune is considered a magical trap for the purpose of finding it or disabling it. The DC for both [[rangoric-srd/skills/Investigation|Investigation]] and [[rangoric-srd/skills/Engineering|Engineering]] checks is 10 + the rune's attack bonus against Reflex. You can use this ability a number of times per day equal to 3 + your Charisma modifier. Each rune lasts for 24 hours or until discharged.

**Trap Sense (Ex)**: At 3rd level, you develop a sixth sense that helps you avoid traps. You gain a +2 bonus on [[rangoric-srd/skills/Investigation|Investigation]] checks made to notice traps. You also gain a +1 bonus on Reflex Defense to avoid traps and a +1 dodge bonus to AC against attacks made by traps. These bonuses increase by +1 at 7th level and for every four sorcerer levels you gain thereafter (to a maximum of +5 at 19th level). This bonus stacks with that provided by a rogue's trap sense and similar abilities.

**Arcane Ambush (Su)**: At 9th level, as a swift action, you can expend a spell slot in order to grant you and your allies a bonus on attack and damage rolls. This bonus lasts 1 round, is equal to the level of the spell expended, and only applies to opponents your allies are flanking or opponents denied their Dexterity bonus against your allies. You grant this bonus to yourself plus up to one ally for every four sorcerer levels you possess (to a maximum of five allies at 20th level). The allies must be within 30 feet of you and you must have line of effect to each affected ally.

**Earth Glide (Su)**: At 15th level, you gain the earth glide ability (as an [[rangoric-srd/monsters/elementals/Earth Elemental|earth elemental]] has) with a speed equal to your base speed. This does not give you the ability to breathe while passing through earth, so you must hold your breath or use some alternate method to breathe while using this ability.

**Nimble Walker (Su)**: At 20th level, you gain a +5 ancestry bonus on Reflex Defense and on [[rangoric-srd/skills/Acrobatics|Acrobatics]] checks made to move through a creature's threatened area or through its space. You also gain the ability to breathe while passing through earth using your earth glide ability.
