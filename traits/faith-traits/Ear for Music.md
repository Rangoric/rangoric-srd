---
srd-type: "trait"
section: "Traits"
trait-type: "religion"
tags: [trait-type/religion]
status: draft
pi-review: 2026-11-24
kind: "Religion trait"
summary: "You gain a +1 trait bonus on one category of Performance checks and a +2 trait bonus on any Society checks that deal with the local art or music scene."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-ear-for-music
    name: "Ear for Music"
    tags: [trait, trait-type/religion]
    pick-tags: [skill-subject/performance]
    prerequisites:
      - query: query-patron-deity
        count: 1
    on: pick
    type: trait
    magnitude: 1
---

# Ear for Music

_[[rangoric-srd/traits/Character Traits#Religion Traits|Religion trait]]_

You spent countless hours of your youth in one of your goddess's temples, listening to wonderful musicians and singers. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on one category of [[rangoric-srd/skills/Performance|Performance]] checks and a +2 trait bonus on any [[rangoric-srd/skills/Society|Society]] checks that deal with the local art or music scene.
