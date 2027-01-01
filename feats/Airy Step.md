---
srd-type: "feat"
section: "Feats"
prerequisites: "Sylph."
status: draft
pi-review: 2026-11-12
tags: [ancestry-feat]
kind: "Ancestry feat"
summary: "You gain a +2 bonus on defenses against effects with the air or electricity descriptors and effects that deal electricity damage. You may ignore the first 30 feet of any fall when determining falling damage."
cssclasses: [srd-card, srd-feat]
cards:
  - id: airy-step
    name: "Airy Step"
    tags: [feat, ancestry-feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: sylph
        count: 1
        as-of: levels
    on: Fall Distance # "ignore the first 30 feet of any fall"
    type: untyped
    magnitude: -30
---

# Airy Step

_Ancestry feat_

- **Prerequisites** [[rangoric-srd/ancestries/Sylph|Sylph]]

The air responds to your innate elemental nature, protecting you from harm and cushioning your falls.

**Benefit**: You gain a +2 bonus on defenses against effects with the air or electricity descriptors and effects that deal electricity damage. You may ignore the first 30 feet of any fall when determining falling damage.
