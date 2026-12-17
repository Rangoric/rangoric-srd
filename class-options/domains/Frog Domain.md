---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Druid"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: frog-domain
    name: "Frog Domain"
    tags: [option-type/domain, druid-domain, domain/frog, unique]
    decks:
      - id: frog-domain-powers
        name: "Granted Powers"
        cards: [frog-domain-sticky-strike]
      - id: frog-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/webfoot
            value: query-domain-power-6
  - id: frog-domain-sticky-strike
    name: "Sticky Strike"
    tags: [domain-power]
  - id: frog-domain-webfoot
    name: "Webfoot"
    tags: [domain-power, domain-power/webfoot]
---

# Frog Domain

_A druid domain, which a [[rangoric-srd/classes/Druid|druid]] can take through her [[rangoric-srd/classes/Druid#^druid-nature-bond|nature bond]]; clerics can’t take it._

## Granted Powers

You venerate the elder amphibians that first brought life to land.

**Sticky Strike (Su)**: As a standard action, you can attempt a ranged touch attack with a sticky tendril against a target up to 15 feet away, then use the pull universal monster ability to pull the target 5 feet toward you. You gain a bonus on the pull's combat maneuver check equal to 1/2 your druid level. If the target is larger than you, you may pull yourself 5 feet toward the target without making a check. The target can remove the tendril by making an opposed Strength check as a standard action, or by dealing enough slashing damage to the tendril (hit points equal to your druid level, Armor Class equal to your touch Armor Class). You can dissolve the tendril as a free action. You can use this ability a number of times per day equal to 3 + your Wisdom modifier.

**Webfoot (Ex)**: At 6th level, you gain the amphibious special quality and a swim speed equal to your land speed. At 12th level, you gain a climb speed equal to your land speed.

## Domain Spells

| Level | Spell                                                                          | Brief Description                                                           |
| ----- | ------------------------------------------------------------------------------ | --------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Jump (Spell)\|Jump]] (M)                                 | Subject gets bonus on Athletics checks.                                     |
| 2nd   | [[rangoric-srd/spells/Delay Poison\|Delay Poison]]                             | Stops poison from harming subject for 1 hour/level.                         |
| 3rd   | [[rangoric-srd/spells/Lily Pad Stride\|Lily Pad Stride]] (M)                   | Walk across water on moving lily pads.                                      |
| 4th   | [[rangoric-srd/spells/Shout\|Shout]]                                           | Deafens all within cone and deals 5d6 sonic damage.                         |
| 5th   | [[rangoric-srd/spells/Blessing of the Salamander\|Blessing of the Salamander]] | Subject gets fast healing 5, fire resistance 20, +2 CMD.                    |
| 6th   | [[rangoric-srd/spells/Confusion\|Confusion]]                                   | Subjects behave oddly for 1 round/level.                                    |
| 7th   | [[rangoric-srd/spells/Animal Shapes\|Animal Shapes]] (amphibians only)         | One ally/level polymorphs into chosen animal.                               |
| 8th   | [[rangoric-srd/spells/Shout, Greater\|Greater Shout]] (F)                      | Devastating yell deals 10d6 sonic damage; stuns creatures, damages objects. |
| 9th   | [[rangoric-srd/spells/Summon Froghemoth\|Summon Froghemoth]]                   | Summon a froghemoth.                                                        |
