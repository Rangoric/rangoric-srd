---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-in-vogue
    name: "In Vogue"
    tags: [option-type/social-talent, social-talent-level/5, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-double-time
        count: 1
        as-of: levels
      - query: query-card-by-id
        query-params:
          id: social-talent-social-grace
        count: 1
        as-of: levels
---

# In Vogue

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante’s crafting or professional business is always at the height of the local trends, allowing the vigilante to gain more profits than usual. Goods he crafts with a craft Background he chose with social grace are worth 1/3 more gp than normal due to his celebrity, without increasing the cost to create. Whenever he uses a profession Background he chose with social grace to make money, he makes twice as much money.

A vigilante must be at least 5th level and have both the [[rangoric-srd/class-options/social-talents/Double Time (Social Talent)|double time]] and [[rangoric-srd/class-options/social-talents/Social Grace (Social Talent)|social grace]] social talents to take this talent.
