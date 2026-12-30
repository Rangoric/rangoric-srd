---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Gillman|Gillman]]"
replaces: "aquatic, amphibious, the swim speed and water dependent"
status: draft
pi-review: 2026-11-10
cards:
  - id: gillman-throwback
    name: "Throwback"
    tags: [ancestry-slot/gillman-swim-speed, ancestry-slot/amphibious, ancestry-slot/gillman-water-dependent, creature-type/humanoid, creature-subtype/human]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gillman
        minimum: 1
---

# Throwback

**Ancestry**: [[rangoric-srd/ancestries/Gillman|Gillman]]. **Replaces**: aquatic, amphibious, the swim speed and water dependent.

Some gillmen are throwbacks to their land-dwelling human ancestors. Gillmen with this ancestry trait do not have the amphibious trait, have the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^human|human subtype]] instead of the [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^aquatic|aquatic subtype]], have no swim speed or bonuses on [[rangoric-srd/skills/Athletics|Athletics]] checks to swim, cannot breathe water, and do not have the water dependent ancestry trait.
