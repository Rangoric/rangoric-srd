---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Transmutation"
level: 9
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-telekinetic-mastery
    name: "Telekinetic Mastery (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/9, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: transmutation-implements
        count: 1
        as-of: levels
---

# Telekinetic Mastery

_A focus power of [[rangoric-srd/class-options/implement-schools/Transmutation Implements|transmutation implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to grant yourself telekinetic power. This functions as _[[rangoric-srd/spells/Telekinesis|telekinesis]]_, except you don’t need to concentrate on the effect to maintain it, and using any one of its effects is a standard action. This effect lasts for 1 round per occultist level you possess. You must be at least 9th level to select this focus power.
