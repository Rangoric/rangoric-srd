---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Enchantment"
level: 1
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-mental-discord
    name: "Mental Discord (Focus Power)"
    tags: [option-type/focus-power, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-implements
        count: 1
        as-of: levels
---

# Mental Discord

_A focus power of [[rangoric-srd/class-options/implement-schools/Enchantment Implements|enchantment implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can expend 1 point of mental focus to disrupt the mind of one living creature within 30 feet. It attacks the creature’s Will, and a miss negates the effect. On a hit, the creature can’t concentrate on any spell effects and must succeed at a [[rangoric-srd/rules/Concentration (Check)|concentration check]] to cast any spell (DC = 15 + double the spell level). The affected creature takes a –4 penalty on this check if the spell includes a [[rangoric-srd/spells/Magic Overview#Psychic Components|thought component]]. The creature takes a –2 penalty on Will Defense while under this effect. This effect lasts for 1 round per occultist level you possess.
