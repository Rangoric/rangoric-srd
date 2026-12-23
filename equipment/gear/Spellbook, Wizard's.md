---
srd-type: "gear"
section: "Equipment"
gear-type: "tools and skill kits"
price: "15 gp"
weight: "3 lb."
status: draft
pi-review: 2026-11-23
tags: [item]
cards:
  - id: spellbook # what every spellbook shares
    name: "Spellbook"
    tags: [item, gear, abstract]
    decks:
      - id: recorded-spells
        name: "Recorded Spells"
        capacity:
          - tag: spell
            value: unlimited
  - id: spellbook-wizards
    base: spellbook
    name: "Spellbook, Wizard's"
    weight: 30
    cost: 1500
---

# Spellbook, Wizard's

A spellbook has 100 pages of parchment, and each spell takes up one page per spell level (one page each for 0-level spells).

Price 15 gp; Weight 3 lb.

Twenty sample spellbooks, ready to find as loot or hand to a new character, are in [[rangoric-srd/equipment/spellbooks/Sample Spellbooks|Sample Spellbooks]].

See also the [[rangoric-srd/equipment/gear/Traveling Spellbook|traveling spellbook]], a lighter 50-page version.
