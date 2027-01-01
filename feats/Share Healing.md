---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to acquire an animal companion, eidolon, familiar, or special mount."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "When you and your companion creature have this feat, your companion creature is adjacent to you or sharing your square, and you receive the benefit of a healing spell (whether from yourself or another source), you can divide the hit points healed evenly between yourself and your companion creature."
cssclasses: [srd-card, srd-feat]
cards:
  - id: share-healing
    name: "Share Healing"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-companion-creature
        minimum: 1
        as-of: levels
---

# Share Healing

_Teamwork feat_

- **Prerequisites** Ability to acquire an [[rangoric-srd/classes/Druid#^druid-animal-companion|animal companion]], [[rangoric-srd/classes/Summoner#^summoner-eidolon|eidolon]], [[rangoric-srd/class-options/familiars/Familiars|familiar]], or [[rangoric-srd/classes/Paladin#The Paladin’s Mount|special mount]]

Your link with your companion creature allows you to share with it any healing magic that’s cast upon you.

**Benefit**: When you and your companion creature have this feat, your companion creature is adjacent to you or sharing your square, and you receive the benefit of a healing spell (whether from yourself or another source), you can divide the hit points healed evenly between yourself and your companion creature.
