---
srd-type: "class-option"
section: "Class Options"
option-type: "domain"
class: ["Cleric"]
tags: [option-type/domain]
status: draft
pi-review: 2026-11-07
cards:
  - id: knowledge-domain
    name: "Knowledge Domain"
    tags: [option-type/domain, cleric-domain, domain/knowledge, unique]
    decks:
      - id: knowledge-domain-powers
        name: "Granted Powers"
        cards: [knowledge-domain-lore-keeper]
      - id: knowledge-domain-power-6
        name: "Granted Power"
        capacity:
          - tag: domain-power/remote-viewing
            value: query-domain-power-6
  - id: knowledge-domain-granted-power
    name: "Knowledge Domain (Granted Power)"
    tags: [option-type/domain, cleric-domain, domain/knowledge, unique]
  - id: knowledge-domain-lore-keeper
    name: "Lore Keeper"
    tags: [domain-power]
  - id: knowledge-domain-remote-viewing
    name: "Remote Viewing"
    tags: [domain-power, domain-power/remote-viewing]
---

# Knowledge Domain

_A [[rangoric-srd/classes/Cleric#^cleric-domains|cleric domain]]._

**Subdomains**: [[rangoric-srd/class-options/domains/Memory Subdomain|Memory]], [[rangoric-srd/class-options/domains/Thought Subdomain|Thought]].

## Granted Powers

You are a scholar and a sage of legends. In addition, you treat all [[rangoric-srd/skills/Knowledge|Knowledge skills]] as class skills.

With either version of the granted powers, you cast divination spells at +1 caster level.

**Lore Keeper (Sp)**: You can touch a creature to learn about its abilities and weaknesses. With a successful touch attack, you gain information as if you made the appropriate Knowledge skill check with a result equal to 15 + your cleric level + your Wisdom modifier.

**Remote Viewing (Sp)**: Starting at 6th level, you can use _[[rangoric-srd/spells/Clairaudience-Clairvoyance|clairvoyance/clairaudience]]_ at will as a spell-like ability using your cleric level as the caster level. You can use this ability for a number of rounds per day equal to your cleric level. These rounds do not need to be consecutive.

In place of the powers above, you can [[rangoric-srd/class-options/domains/Domains#^domains-choose-powers|choose]] this one when you take the domain.

**Granted Power**: Add all [[rangoric-srd/skills/Knowledge|Knowledge]] skills to your list of cleric class skills.

## Domain Spells

Where a level has two spells, the cleric prepares [[rangoric-srd/class-options/domains/Domains#^domains-two-spells|either one]] in the domain spell slot.

| Level | Spell                                                              | Brief Description                                     |
| ----- | ------------------------------------------------------------------ | ----------------------------------------------------- |
| 1st   | [[rangoric-srd/spells/Detect Secret Doors\|Detect Secret Doors]]   | Reveals hidden doors within 60 ft.                    |
| 1st   | [[rangoric-srd/spells/Comprehend Languages\|Comprehend Languages]] | You understand all spoken and written languages.      |
| 2nd   | [[rangoric-srd/spells/Detect Thoughts\|Detect Thoughts]]           | Allows “listening” to surface thoughts.               |
| 3rd   | [[rangoric-srd/spells/Spells C\|Clairaudience/Clairvoyance]]       | Hear or see at a distance for 1 min./level.           |
| 3rd   | [[rangoric-srd/spells/Speak with Dead\|Speak with Dead]]           | Corpse answers one question/two levels.               |
| 4th   | [[rangoric-srd/spells/Divination\|Divination]] (M)                 | Provides useful advice for specific proposed actions. |
| 5th   | [[rangoric-srd/spells/True Seeing\|True Seeing]] (M)               | Lets you see all things as they really are.           |
| 6th   | [[rangoric-srd/spells/Find the Path\|Find the Path]]               | Shows most direct way to a location.                  |
| 7th   | [[rangoric-srd/spells/Legend Lore\|Legend Lore]]                   | Lets you learn tales about a person, place, or thing. |
| 8th   | [[rangoric-srd/spells/Discern Location\|Discern Location]]         | Reveals exact location of creature or object.         |
| 9th   | [[rangoric-srd/spells/Foresight\|Foresight]]                       | “Sixth sense” warns of impending danger.              |
