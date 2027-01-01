---
srd-type: "feat"
section: "Feats"
prerequisites: "Ability to acquire an animal companion, eidolon, familiar, or special mount."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "When you are adjacent to or sharing a square with your companion creature and that companion creature has this feat, you can cast a spell on yourself and divide the duration evenly between yourself and the companion creature."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-spell-sharing
    name: "Improved Spell Sharing"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-companion-creature
        minimum: 1
        as-of: levels
  - id: query-companion-creature # 1 with an animal companion, eidolon, familiar or special mount
    name: "Companion or Familiar"
    tags: [query]
    steps:
      - add-query: query-animal-companion-link
      - add-query: query-familiar
      - count-cards-by-template: summoner-eidolon
      - count-cards-by-template: paladin-divine-bond-mount
      - at-most: 1
---

# Improved Spell Sharing

_Teamwork feat_

- **Prerequisites** Ability to acquire an [[rangoric-srd/classes/Druid#^druid-animal-companion|animal companion]], [[rangoric-srd/classes/Summoner#^summoner-eidolon|eidolon]], [[rangoric-srd/class-options/familiars/Familiars|familiar]], or [[rangoric-srd/classes/Paladin#The Paladin’s Mount|special mount]]

Your link with your companion creature allows you to share your magic with it.

**Benefit**: When you are adjacent to or sharing a square with your companion creature and that companion creature has this feat, you can cast a spell on yourself and divide the duration evenly between yourself and the companion creature. You can use this feat only on spells with a duration of at least 2 rounds. For example, you could cast _[[rangoric-srd/spells/Bull’s Strength|bull’s strength]]_ on yourself, and instead of the spell lasting 1 minute per level on yourself, it lasts 5 rounds per level on yourself and 5 rounds per level on your companion.

Once the spell is cast, you and the companion creature can move farther apart without ending the effect.

**Normal**: With [[rangoric-srd/class-options/familiars/Familiars#^familiar-share-spells|share spells]], a spell you cast on yourself affects your companion creature for as long as that ability says, and only while the companion stays as close as it says.
