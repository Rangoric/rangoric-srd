---
srd-type: "monster-ability"
section: "Monsters"
aliases: ["Vulnerability to Energy"]
ability-type: ["Su"]
kind: ["weakness"]
tags: [ability-kind/weakness, ability-type/su]
status: draft
pi-review: 2026-11-13
cards:
  - id: query-damage-type-vulnerability # 1 while damage of one type deals half again as much (+50%)
    name: "Damage Type Vulnerability"
    tags: [query]
    params: [damage-type]
    steps:
      - add-value: $damage-type
        best-of: [vulnerability]
      - at-least: 0
      - at-most: 1
---

# Vulnerabilities

_[[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^special-abilities|Supernatural]] (Su). In a stat block_: “vulnerability to fire”, on the Special Qualities line.

Some creatures have vulnerability to a certain kind of energy effect (typically either cold or fire). Such a creature takes half again as much (+50%) damage as normal from the effect, regardless of whether the effect attacks a defense, or whether that attack hits or misses.

Creatures with a vulnerability that is not an energy type instead take a –4 penalty on defenses against spells and effects that cause or use the listed vulnerability (such as spells with the light descriptor). Some creatures might have additional effects, as noted in their entries.
