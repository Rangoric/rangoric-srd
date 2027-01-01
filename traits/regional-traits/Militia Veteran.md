---
srd-type: "trait"
section: "Traits"
trait-type: "regional"
tags: [trait-type/regional]
status: draft
pi-review: 2026-11-24
kind: "Regional trait"
summary: "You gain a +1 trait bonus on that skill, and it is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-militia-veteran
    name: "Militia Veteran"
    tags: [trait, trait-type/regional]
    pick-tags: [trait-skill/militia-veteran]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: home-region-urban
        count: 1
    effects:
      - on: pick
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
      - on: pick
        type: flavor-class-skill # a Flavor skill is always a class skill, so granting one is +2
        magnitude: 2
---

# Militia Veteran

_[[rangoric-srd/traits/Character Traits#Regional Traits|Regional trait]]_

Your first job was serving in a civilian militia in your home town. Skills learned through daily drilling and protecting your fellow townsfolk gave you special insight into military life. Select one of the following skills: [[rangoric-srd/skills/Background|Background]] (soldier), [[rangoric-srd/skills/Animal Handling|Animal Handling]], or [[rangoric-srd/skills/Fieldcraft|Fieldcraft]]. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on that skill, and it is always a class skill for you.
