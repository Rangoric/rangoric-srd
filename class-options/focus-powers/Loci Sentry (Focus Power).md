---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Abjuration"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-loci-sentry
    name: "Loci Sentry (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: abjuration-implements
        count: 1
        as-of: levels
---

# Loci Sentry

_A focus power of [[rangoric-srd/class-options/implement-schools/Abjuration Implements|abjuration implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to set a ward about an area. This area has a maximum radius of 10 feet + 5 feet per occultist level you possess. Whenever a creature enters the area, a sentry manifested by your psyche appears and strikes out at the intruder. It attacks the affected creature’s Will, and on a hit the creature is [[rangoric-srd/rules/Special Abilities and Conditions#^dazed|dazed]] for 1 round. You are immediately aware of the sentry’s activation. The sentry lasts for up to 1 hour per occultist level you possess, or until triggered. When you set the sentry, you can set any number of specific creatures to be immune to the sentry and thus avoid triggering it.
