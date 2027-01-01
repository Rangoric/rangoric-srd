---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "You gain a +1 trait bonus on Sense Motive checks and Persuasion checks to gather information, and one of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-divine-courtesan
    name: "Divine Courtesan"
    tags: [trait, trait-type/religion]
    pick-tags: [trait-skill/divine-courtesan]
    prerequisites:
      - query: query-patron-deity
        count: 1
    effects:
      - on: Sense Motive
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Divine Courtesan

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

You worked in one of your goddess's temples as a sacred courtesan, and you know how to flatter, please, and (most of all) listen. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Sense Motive|Sense Motive]] checks and [[rangoric-srd/skills/Persuasion|Persuasion]] checks to gather information, and one of these skills (your choice) is always a class skill for you.
