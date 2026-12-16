---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Gnome|Gnome]]"
replaces: "defensive training and hatred"
ancestry-points: 2
status: draft
pi-review: 2026-11-08
tags: [ancestry-trait/feat-skill, ancestry-trait/standard]
cards:
  - id: gnome-gift-of-tongues
    name: "Gift of Tongues"
    tags: [ancestry-slot/defensive-training, ancestry-slot/gnome-hatred]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
    effects:
      - on: Deception
        type: untyped
        magnitude: 1
      - on: Persuasion
        type: untyped
        magnitude: 1
---

# Gift of Tongues

**Ancestry**: [[rangoric-srd/ancestries/Gnome|Gnome]]. **Replaces**: defensive training and hatred.

Gnomes love languages and learning about those they meet. Gnomes with this ancestry trait gain a +1 bonus on [[rangoric-srd/skills/Deception|Deception]] and [[rangoric-srd/skills/Persuasion|Persuasion]] checks, and they learn one language every time they put a rank in the [[rangoric-srd/skills/Linguistics|Linguistics]] skill (instead of one per 2 ranks).
