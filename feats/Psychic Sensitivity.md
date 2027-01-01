---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-11-16
kind: "Feat"
summary: "You gain access to occult skill unlocks for any skills in which you have ranks. If you have no ranks in the appropriate skill, you can’t use the occult skill unlock, even if that skill can be used untrained."
cssclasses: [srd-card, srd-feat]
cards:
  - id: psychic-sensitivity
    name: "Psychic Sensitivity"
    tags: [feat, unique]
  - id: query-psychic-sensitivity-or-psychic-spells # 1 with Psychic Sensitivity or the ability to cast psychic spells
    name: "Psychic Sensitivity or Psychic Spells"
    tags: [query]
    steps:
      - count-cards-by-template: psychic-sensitivity
      - add-query: query-casts-spells
        query-params:
          casting: spell-type/psychic
      - at-most: 1
---

# Psychic Sensitivity

_Feat_

You unlock the secrets of the occult world.

**Benefit**: You gain access to [[rangoric-srd/skills/Skills Overview#^occult-unlocks|occult skill unlocks]] for any skills in which you have ranks. If you have no ranks in the appropriate skill, you can’t use the occult skill unlock, even if that skill can be used untrained.

**Normal**: You must have the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] in order to use occult skill unlocks.
