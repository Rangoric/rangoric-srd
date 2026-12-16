---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Dwarf|Dwarf]]"
replaces: "darkvision"
ancestry-points: 2
status: draft
pi-review: 2026-11-08
tags: [ancestry-trait/senses, ancestry-trait/standard]
cards:
  - id: dwarf-minesight
    name: "Minesight"
    tags: [ancestry-slot/darkvision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: dwarf
        minimum: 1
---

# Minesight

**Ancestry**: [[rangoric-srd/ancestries/Dwarf|Dwarf]]. **Replaces**: darkvision.

Dwarves with this ancestry trait increase the range of their [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] to 90 feet; however, they are automatically [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]] in bright light and take a –2 penalty on defenses against effects with the light descriptor.
