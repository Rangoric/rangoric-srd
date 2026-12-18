---
srd-type: "class-option"
section: "Class Options"
option-type: "arcane-discovery"
class: ["Wizard"]
level: 1
tags: [option-type/arcane-discovery]
status: draft
pi-review: 2026-11-07
cards:
  - id: arcane-discovery-split-slot
    name: "Split Slot"
    tags: [option-type/arcane-discovery, wizard-bonus, feat]
    prerequisites:
      - query: query-wizard-level
        minimum: 1
        as-of: levels
---

# Split Slot

_An [[rangoric-srd/classes/Wizard#^wizard-arcane-discoveries|arcane discovery]]._

Once per day when you prepare spells, you may treat any one of your open spell slots as if it were two spell slots that were two spell levels lower. For example, a 9th-level wizard can split a 5th-level slot into two 3rd-level slots, preparing _[[rangoric-srd/spells/Fireball|fireball]]_ and _[[rangoric-srd/spells/Lightning Bolt|lightning bolt]]_ in those 3rd-level slots. For all purposes, the two lower-level slots are treated as that lower level (so the split 5th-level slot used for a _[[rangoric-srd/spells/Fireball|fireball]]_ has a DC as if it were in a normal 3rd-level slot). Splitting a 2nd-level slot lets you prepare two additional cantrips (which you can cast over and over, just like normally prepared cantrips). This discovery has no effect on cantrips or 1st–level spells. You may select this discovery multiple times; each time you select it, you may split another spell slot when you prepare spells. You cannot split a slot that you created by splitting a higher-level slot. You must be at least 5th level to select this discovery.
