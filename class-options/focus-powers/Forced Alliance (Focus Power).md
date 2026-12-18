---
srd-type: "class-option"
section: "Class Options"
option-type: "focus-power"
class: ["Occultist"]
implement-school: "Enchantment"
level: 5
ability-type: "Sp"
tags: [option-type/focus-power, ability-type/sp]
status: draft
pi-review: 2026-11-17
cards:
  - id: focus-power-forced-alliance
    name: "Forced Alliance (Focus Power)"
    tags: [option-type/focus-power, focus-power-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: enchantment-implements
        count: 1
        as-of: levels
---

# Forced Alliance

_A focus power of [[rangoric-srd/class-options/implement-schools/Enchantment Implements|enchantment implements]], for the [[rangoric-srd/classes/Occultist|occultist]] (Sp)._

As a standard action, you can alter a living creature’s mind, causing it to see you as a friend and ally. If the creature is the same creature type as you, this power requires you to expend 1 point of mental focus; if it’s not, you must expend 2 points instead. It attacks the creature’s Will, and a miss negates this effect. On a hit, the creature treats you as an ally and doesn’t attempt to harm you (although your allies are not protected). You can call on the creature to aid you directly, but while doing so the effect attacks the creature again at the end of each round, and a miss ends it. This effect otherwise lasts 1 round per occultist level you possess. This is a mind-affecting charm effect. You must be at least 5th level to select this focus power.
