---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Battle", "Metal"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-skill-at-arms
    name: "Skill at Arms (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-either-card-by-id
        query-params:
          first: battle-mystery
          second: metal-mystery
        minimum: 1
    decks:
      - id: revelation-skill-at-arms-proficiencies
        name: "Proficiencies"
        cards: [martial-weapon-proficiency, armor-proficiency-heavy]
---

# Skill at Arms

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Ex) of the [[rangoric-srd/class-options/mysteries/Battle Mystery|battle]] and [[rangoric-srd/class-options/mysteries/Metal Mystery|metal]] mysteries._

You gain proficiency in all martial weapons and heavy armor.
