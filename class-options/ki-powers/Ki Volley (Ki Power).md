---
srd-type: "class-option"
section: "Class Options"
option-type: "ki-power"
class: ["Monk"]
level: 16
tags: [option-type/ki-power]
status: draft
pi-review: 2026-11-02
cards:
  - id: ki-power-ki-volley
    name: "Ki Volley"
    tags: [option-type/ki-power, ki-power-level/16, unique, action]
    action-type: immediate
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: ki-power-diamond-soul
        count: 1
        as-of: levels
    recoil:
      - spend: ki-spent
        of-tags: ki-pool
        amount: 2
---

# Ki Volley

_A [[rangoric-srd/classes/Monk#^monk-ki-powers|ki power]] (Su)._

When a targeted spell or spell-like ability fails to overcome the monk's spell resistance from [[rangoric-srd/class-options/ki-powers/Diamond Soul (Ki Power)|diamond soul]], he can spend 2 ki points as an immediate action to send that spell back at its caster as _[[rangoric-srd/spells/Spell Turning|spell turning]]_. A monk must be 16th level or higher and possess the [[rangoric-srd/class-options/ki-powers/Diamond Soul (Ki Power)|diamond soul ki power]] before selecting this ki power.
