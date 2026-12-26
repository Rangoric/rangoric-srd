---
srd-type: "trait"
section: "Traits"
trait-type: "social"
tags: [trait-type/social]
status: draft
pi-review: 2026-11-24
cards:
  - id: trait-unintentional-linguist
    name: "Unintentional Linguist"
    tags: [trait, trait-type/social]
    pick-tags: [trait-choice/unintentional-linguist]
    prerequisites:
      - query: query-language-known
        about: pick
        maximum: 0
    effects:
      - on: Linguistics
        type: trait
        magnitude: 1
      - on: Known Language
        type: base
        magnitude: 1
        for: pick
---

# Unintentional Linguist

**Category**: [[rangoric-srd/traits/Character Traits#Social Traits|social trait]].

You can speak with outsiders. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on all [[rangoric-srd/skills/Linguistics|Linguistics]] checks, and you begin play knowing one of the following [[rangoric-srd/skills/Linguistics#Languages|languages]] (in addition to those granted by your ancestry and Intelligence modifier): Abyssal, Aquan, Celestial, Ignan, Infernal, Protean, or Terran.
