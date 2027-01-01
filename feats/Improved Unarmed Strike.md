---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
tags: [fighter-bonus]
kind: "Fighter bonus feat"
summary: "You are considered to be armed even when unarmed —that is, you do not provoke attacks of opportunity from armed opponents when you attack them while unarmed."
cssclasses: [srd-card, srd-feat]
cards:
  - id: improved-unarmed-strike
    name: "Improved Unarmed Strike"
    tags: [bloodrager-bonus/aberrant, feat, fighter-bonus, magus-bonus, sorcerer-bonus/aberrant, unique]
    effects:
      - on: Lethal Without Penalty # unarmed strikes deal lethal or nonlethal damage at no penalty
        type: base
        magnitude: 1
        for: unarmed-strike
      - on: Considered Armed # "You are considered to be armed even when unarmed"
        type: base
        magnitude: 1
        for-tags: unarmed
---

# Improved Unarmed Strike

_Fighter bonus feat_

**Benefit**: You are considered to be armed even when unarmed —that is, you do not provoke attacks of opportunity from armed opponents when you attack them while unarmed. However, you still get an attack of opportunity against any opponent who makes an unarmed attack on you.

In addition, your unarmed strikes can deal lethal or nonlethal damage, at your option.

**Normal**: Without this feat, you are considered unarmed when attacking with an unarmed strike, and you can deal only nonlethal damage with such an attack.

**Special**: A monk automatically gains Improved Unarmed Strike as a bonus feat at 1st level. She need not select it.
