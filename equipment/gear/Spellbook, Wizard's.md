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
            value: 100
        takes: # pages, one per spell level and one for a cantrip: at the sorcerer/wizard level, or at the magus level a writing sets
          - uses: 1
            tag: [spell-level/sorcerer-wizard-0, spell-level/sorcerer-wizard-1]
          - uses: 2
            tag: spell-level/sorcerer-wizard-2
          - uses: 3
            tag: spell-level/sorcerer-wizard-3
          - uses: 4
            tag: spell-level/sorcerer-wizard-4
          - uses: 5
            tag: spell-level/sorcerer-wizard-5
          - uses: 6
            tag: spell-level/sorcerer-wizard-6
          - uses: 7
            tag: spell-level/sorcerer-wizard-7
          - uses: 8
            tag: spell-level/sorcerer-wizard-8
          - uses: 9
            tag: spell-level/sorcerer-wizard-9
          - uses: 1
            tag: [spell-level/magus-0, spell-level/magus-1]
          - uses: 2
            tag: spell-level/magus-2
          - uses: 3
            tag: spell-level/magus-3
          - uses: 4
            tag: spell-level/magus-4
          - uses: 5
            tag: spell-level/magus-5
          - uses: 6
            tag: spell-level/magus-6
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
