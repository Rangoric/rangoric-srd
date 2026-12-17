---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: liberation-domain
    name: "Liberation Domain"
    tags: [option-type/domain, cleric-domain, domain/liberation, unique]
    decks:
      - id: liberation-domain-powers
        name: "Granted Powers"
        cards: [liberation-domain-liberation]
      - id: liberation-domain-power-8
        name: "Granted Power"
        capacity:
          - tag: domain-power/freedoms-call
            value: query-domain-power-8
  - id: liberation-domain-granted-power
    name: "Liberation Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/liberation, unique]
  - id: liberation-domain-liberation
    name: "Liberation"
    tags: [domain-power]
  - id: liberation-domain-freedoms-call
    name: "Freedom's Call"
    tags: [domain-power, domain-power/freedoms-call]
---

# Liberation Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Freedom Subdomain|Freedom]], [[rangoric-srd/class-options/domains/Revolution Subdomain|Revolution]].

## Granted Powers

You are a spirit of freedom and a staunch foe against all who would enslave and oppress.

**Liberation (Su)**: You have the ability to ignore impediments to your mobility. For a number of rounds per day equal to your cleric level, you can move normally regardless of magical effects that impede movement, as if you were affected by _[[rangoric-srd/spells/Freedom of Movement|freedom of movement]]_. This effect occurs automatically as soon as it applies. These rounds do not need to be consecutive.

**Freedom's Call (Su)**: At 8th level, you can emit a 30-foot aura of freedom for a number of rounds per day equal to your cleric level. Allies within this aura are not affected by the confused, grappled, frightened, panicked, paralyzed, pinned, or shaken conditions. This aura only suppresses these effects, and they return once a creature leaves the aura or when the aura ends, if applicable. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: The character gains a +2 morale bonus on all defenses against enchantment spells or effects.

## Domain Spells

| Level | Spell                                                               | Brief Description                                                                           |
| ----- | ------------------------------------------------------------------- | ------------------------------------------------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Remove Fear\|Remove Fear]]                    | Suppresses fear or gives +4 on defenses against fear for one subject + one per four levels. |
| 2nd   | [[rangoric-srd/spells/Remove Paralysis\|Remove Paralysis]]          | Frees one or more creatures from paralysis or slow effect.                                  |
| 3rd   | [[rangoric-srd/spells/Remove Curse\|Remove Curse]]                  | Frees object or person from curse.                                                          |
| 4th   | [[rangoric-srd/spells/Freedom of Movement\|Freedom of Movement]]    | Subject moves normally despite impediments.                                                 |
| 5th   | [[rangoric-srd/spells/Break Enchantment\|Break Enchantment]]        | Frees subjects from enchantments, alterations, curses, and petrification.                   |
| 6th   | [[rangoric-srd/spells/Dispel Magic, Greater\|Greater Dispel Magic]] | As dispel magic, but ends more spells and can dispel an area.                               |
| 7th   | [[rangoric-srd/spells/Refuge\|Refuge]]                              | Alters item to transport its possessor to you.                                              |
| 8th   | [[rangoric-srd/spells/Mind Blank\|Mind Blank]]                      | Subject is immune to mental/emotional magic and scrying.                                    |
| 9th   | [[rangoric-srd/spells/Freedom\|Freedom]]                            | Releases creature from imprisonment.                                                        |
