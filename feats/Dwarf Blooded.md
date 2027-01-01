---
srd-type: "feat"
section: "Feats"
prerequisites: "Oread."
status: draft
pi-review: 2026-11-12
tags: [ancestry-feat]
kind: "Ancestry feat"
summary: "Your dwarven heritage manifests in two ways: you gain the dwarf’s slow and steady ancestry trait (your speed is never modified by armor or encumbrance) and its stonecunning ancestry trait."
cssclasses: [srd-card, srd-feat]
cards:
  - id: dwarf-blooded
    name: "Dwarf Blooded"
    tags: [feat, ancestry-feat, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: oread
        count: 1
        as-of: levels
    decks:
      - id: traits
        name: "Ancestry Traits"
        cards: [slow-and-steady, dwarf-stonecunning]
---

# Dwarf Blooded

_Ancestry feat_

- **Prerequisites** [[rangoric-srd/ancestries/Oread|Oread]]

You have dwarven blood coursing through your veins.

**Benefit**: Your dwarven heritage manifests in two ways: you gain the [[rangoric-srd/ancestries/Dwarf|dwarf]]’s slow and steady ancestry trait (your speed is never modified by armor or encumbrance) and its [[rangoric-srd/ancestries/Dwarf#^dwarf-stonecunning|stonecunning]] ancestry trait.
