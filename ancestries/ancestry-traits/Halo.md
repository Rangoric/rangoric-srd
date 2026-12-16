---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Aasimar|Aasimar]]"
replaces: "darkvision"
ancestry-points: 2
status: draft
pi-review: 2026-11-10
tags: [ancestry-trait/defense, ancestry-trait/standard]
cards:
  - id: aasimar-halo
    name: "Halo"
    tags: [ancestry-slot/darkvision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: aasimar
        minimum: 1
---

# Halo

**Ancestry**: [[rangoric-srd/ancestries/Aasimar|Aasimar]]. **Replaces**: darkvision.

Some aasimars possess the ability to manifest halos. An aasimar with this ancestry trait can create _[[rangoric-srd/spells/Light|light]]_ centered on her head at will as a spell-like ability. When using her halo, she gains a +2 circumstance bonus on [[rangoric-srd/skills/Intimidation|Intimidation]] checks against evil creatures and on defenses against becoming [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]] or [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]].
