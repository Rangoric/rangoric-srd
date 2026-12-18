---
srd-type: "feat"
section: "Feats"
prerequisites: "Int 13, Combat Expertise, ability to acquire an animal companion."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
cards:
  - id: pack-flanking
    name: "Pack Flanking"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-intelligence
        minimum: 13
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: combat-expertise
        count: 1
        as-of: levels
      - query: query-animal-companion-link
        minimum: 1
        as-of: levels
---

# Pack Flanking

You and your companion creature are adept at fighting together against foes.

**Prerequisites**: Int 13, [[rangoric-srd/feats/Combat Expertise|Combat Expertise]], ability to acquire an [[rangoric-srd/classes/Druid#^druid-animal-companion|animal companion]].

**Benefit**: When you and your companion creature have this feat, your companion creature is adjacent to you or sharing your square, and you both threaten the same opponent, you are both considered to be [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] that opponent, regardless of your actual positioning.

**Normal**: You flank only when positioned as the [[rangoric-srd/combat/Combat Modifiers#Flanking|flanking]] rule says.
