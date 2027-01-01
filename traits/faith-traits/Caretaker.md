---
srd-type: "trait"
section: "Traits"
trait-type: "faith"
tags: [trait-type/faith]
status: draft
pi-review: 2026-11-24
kind: "Faith trait"
summary: "You gain a +1 trait bonus on Fieldcraft and Medicine checks, and one of these skills (your choice) is always a class skill for you."
cssclasses: [srd-card, srd-trait]
cards:
  - id: trait-caretaker
    name: "Caretaker"
    tags: [trait, trait-type/faith]
    pick-tags: [trait-skill/caretaker]
    effects:
      - on: Fieldcraft
        type: trait
        magnitude: 1
      - on: Medicine
        type: trait
        magnitude: 1
      - on: pick
        type: class-skill
        magnitude: 1
---

# Caretaker

_[[rangoric-srd/traits/Character Traits#Faith Traits|Faith trait]]_

As the child of an herbalist or an assistant in a temple infirmary, you often had to assist in tending to the sick and wounded. You gain a +1 [[rangoric-srd/traits/Character Traits#^trait-bonus|trait bonus]] on [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] and [[rangoric-srd/skills/Medicine|Medicine]] checks, and one of these skills (your choice) is always a class skill for you.
