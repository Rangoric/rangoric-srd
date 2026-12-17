---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: wolf-domain
    name: "Wolf Domain"
    tags: [option-type/domain, druid-domain, domain/wolf, unique]
    decks:
      - id: wolf-domain-powers
        name: "Granted Powers"
        cards: [wolf-domain-improved-trip]
      - id: wolf-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/pack-tactics
            value: query-domain-power-8
  - id: wolf-domain-improved-trip
    name: "Improved Trip"
    tags: [domain-power]
  - id: wolf-domain-pack-tactics
    name: "Pack Tactics"
    tags: [domain-power, domain-power/pack-tactics]
---

# Wolf Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You run with the pack and are the master of the cold hunt of your spirit totem.

**Improved Trip**: You gain [[rangoric-srd/feats/Improved Trip|Improved Trip]] as a bonus feat.

**Pack Tactics (Ex)**: At 8th level, as a free action on your turn, you can designate an adjacent square; your attacks are treated as coming from that square for the purposes of determining whether or not you are flanking (this applies even if that square is occupied by an object or creature). This ends at the start of your next turn or if you move. If you are flanking a creature without using this ability, you may add your Wisdom bonus to your attack roll rather than the normal +2 flanking bonus. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

## Domain Spells

| Level | Spell                                                               | Brief Description                                              |
| ----- | ------------------------------------------------------------------- | -------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Hunter’s Howl\|Hunter’s Howl]]                | Treat enemies as favored for 1 round/level.                    |
| 2nd   | [[rangoric-srd/spells/Bloodhound\|Bloodhound]] (M)                  | Gives caster the scent special ability.                        |
| 3rd   | [[rangoric-srd/spells/Aspect of the Wolf\|Aspect of the Wolf]]      | Subject gains +4 Str and Dex, and +2 bonus on trip attacks.    |
| 4th   | [[rangoric-srd/spells/Strong Jaw\|Strong Jaw]]                      | Natural attacks damage as two sizes bigger.                    |
| 5th   | [[rangoric-srd/spells/Tireless Pursuers\|Tireless Pursuers]] (M)    | As tireless pursuit, but affects many targets rather than one. |
| 6th   | [[rangoric-srd/spells/Find the Path\|Find the Path]] (F)            | Shows most direct way to a location.                           |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (canines only) | One ally/level polymorphs into chosen animal.                  |
| 8th   | [[rangoric-srd/spells/Phantasmal Revenge\|Phantasmal Revenge]]      | Ghost from corpse hunts killer.                                |
| 9th   | [[rangoric-srd/spells/Freedom\|Freedom]]                            | Releases creature from imprisonment.                           |
