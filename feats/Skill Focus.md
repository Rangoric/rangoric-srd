---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
kind: "Feat"
summary: "You get a +3 bonus on all checks involving that skill. If you have 10 or more ranks in that skill, the bonus increases to +6."
cssclasses: [srd-card, srd-feat]
cards:
  - id: skill-focus
    name: "Skill Focus"
    tags: [ancestry-choice/adoptive-parentage-feat, feat, skill-focus, unique]
    pick-tags: [skill-rank]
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
  - id: query-skill-focus
    name: "Skill Focus"
    tags: [query]
    steps:
      - add-value: Skill Focus
        best-of: [base]
---

# Skill Focus

_Feat_

Choose a skill.

**Benefit**: You get a +3 bonus on all checks involving that skill. If you have 10 or more ranks in that skill, the bonus increases to +6.

**Special**: You can gain this feat multiple times. Its effects do not stack. Each time you take the feat, it applies to a new skill. [[rangoric-srd/feats/Signature Skill|Signature Skill]] gives this feat’s benefit too, along with the skill’s unlocks.
