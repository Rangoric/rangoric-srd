---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
cards:
  - id: trait-child-of-nature
    name: "Child of Nature"
    tags: [trait, trait-type/religion]
    pick-tags: [trait-skill/child-of-nature]
    prerequisites:
      - query: query-patron-deity
        count: 1
    effects:
      - on: Nature
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Child of Nature

**Category**: [[rangoric-srd/traits/Character Traits#Religion Traits|religion trait]].

You have been blessed to be as comfortable in the wilderness as you are at home. You gain a +2 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks to find food and water, and a +1 trait bonus on [[rangoric-srd/skills/Nature|Nature]] checks. One of these skills (your choice) is always a class skill for you.
