---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-10-31
kind: "Feat"
summary: "Choose a skill. You get the benefit of Skill Focus in that skill, and you gain its unlocks as your ranks reach each tier. If you choose Background or Performance, the unlocks apply to one category only, such as Background (bowmaking)."
cssclasses: [srd-card, srd-feat]
cards:
  - id: signature-skill
    name: "Signature Skill"
    tags: [feat, unique]
    pick-tags: [skill-rank]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: signature-skill
        maximum: 0
      - query: query-skill-unlocks
        about: pick
        maximum: 0
    effects:
      - on: pick
        type: skill-focus
        magnitude: 3
      - on: pick
        type: skill-focus
        magnitude: 6
        conditional-when-card: pick
        conditional-minimum: 10
      - on: Skill Focus
        type: base
        magnitude: 1
        for: pick
      - on: pick
        type: skill-unlocks
        magnitude: 1
      - on: Skill Unlocks
        type: base
        magnitude: 1
        for: pick
---

# Signature Skill

_Feat_

Your ability with one skill is the stuff of legends, and you can do things with it that others cannot.

**Benefit**: Choose a skill. You get the benefit of [[rangoric-srd/feats/Skill Focus|Skill Focus]] in that skill, and you gain its [[rangoric-srd/skills/Skills Overview#^skill-unlocks|unlocks]] as your ranks reach each tier. If you choose Background or Performance, the unlocks apply to one category only, such as Background (bowmaking).

**Special**: You can take this feat only once. It counts as Skill Focus in the chosen skill for anything that requires Skill Focus, so taking Skill Focus in the same skill adds nothing. It stacks with the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]], which must be used on different skills.
