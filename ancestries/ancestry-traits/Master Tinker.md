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
  - id: gnome-master-tinker
    name: "Master Tinker"
    tags: [ancestry-slot/defensive-training, ancestry-slot/gnome-hatred]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: gnome
        minimum: 1
    on: Engineering
    type: untyped
    magnitude: 1
---

# Master Tinker

**Ancestry**: [[rangoric-srd/ancestries/Gnome|Gnome]]. **Replaces**: defensive training and hatred.

Gnomes experiment with all manner of mechanical devices. Gnomes with this ancestry trait gain a +1 bonus on [[rangoric-srd/skills/Engineering|Engineering]] checks, and on [[rangoric-srd/skills/Sleight of Hand|Sleight of Hand]] checks to open locks. They are treated as proficient with any weapon they have personally crafted.
