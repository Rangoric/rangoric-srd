---
srd-type: "feat"
section: "Feats"
prerequisites: "Caster level 5th, familiar class feature."
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "Once per day, you can cast a touch spell without being in contact with your familiar and designate your familiar as the “toucher.” You do not require line of sight to your familiar to use this ability, but you must be within 30 feet of your familiar when you cast the spell, and if you can’t see or hear your familiar, you must at least be able to speak with it."
cssclasses: [srd-card, srd-feat]
cards:
  - id: unfettered-familiar
    name: "Unfettered Familiar"
    tags: [feat]
    prerequisites:
      - query: query-caster-level
        minimum: 5
        as-of: levels
      - query: query-familiar
        minimum: 1
        as-of: levels
---

# Unfettered Familiar

_Feat_

- **Prerequisites** Caster level 5th, [[rangoric-srd/class-options/familiars/Familiars|familiar]] class feature

You can channel touch spells through your familiar without needing to be adjacent to it.

**Benefit**: Once per day, you can cast a touch spell without being in contact with your familiar and designate your familiar as the “toucher.” You do not require line of sight to your familiar to use this ability, but you must be within 30 feet of your familiar when you cast the spell, and if you can’t see or hear your familiar, you must at least be able to speak with it.

**Normal**: Your familiar must be in contact with you when you cast a spell in order for it to [[rangoric-srd/class-options/familiars/Familiars#^familiar-deliver-touch-spell|deliver the spell]].

**Special**: You can take this feat multiple times. Each time you do, you gain another use of this feat, and the distance you can be from your familiar increases by 10 feet.
