---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Undine|Undine]]"
replaces: "darkvision"
ancestry-points: 2
status: draft
pi-review: 2026-11-10
tags: [ancestry-trait/senses, ancestry-trait/standard]
cards:
  - id: undine-deepsight
    name: "Deepsight"
    tags: [ancestry-slot/darkvision]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: undine
        minimum: 1
---

# Deepsight

**Ancestry**: [[rangoric-srd/ancestries/Undine|Undine]]. **Replaces**: darkvision.

The eyes of some undines are especially adapted to the lightless depths of the oceans, but not to air-filled environments. An undine with this ancestry trait has [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] 120 feet when underwater, but otherwise has no darkvision at all.
