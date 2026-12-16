---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Half-Orc|Half-Orc]]"
replaces: "darkvision"
ancestry-points: 4
status: draft
pi-review: 2026-11-08
tags: [ancestry-trait/feat-skill, ancestry-trait/standard]
cards:
  - id: half-orc-skilled
    name: "Skilled"
    tags: [ancestry-slot/darkvision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: half-orc
        minimum: 1
---

# Skilled

**Ancestry**: [[rangoric-srd/ancestries/Half-Orc|Half-Orc]]. **Replaces**: darkvision.

Second- and third-generation half-orcs often favor their human heritage more than their orc heritage. Half-orcs with this trait gain 1 additional [[rangoric-srd/skills/Skills Overview#^skill-points|skill point]] per level.
