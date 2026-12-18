---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-celebrity-discount
    name: "Celebrity Discount"
    tags: [option-type/social-talent, social-talent-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-renown
        count: 1
        as-of: levels
---

# Celebrity Discount

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante’s [[rangoric-srd/classes/Vigilante#^vigilante-dual-identity|social identity]] is popular enough to receive discounts in his area of renown. Whenever he buys an item in his area of renown that costs 500 gp or less, he can buy it at 90% of the market price, rather than the full price. If he has the [[rangoric-srd/class-options/social-talents/Great Renown (Social Talent)|great renown]] social talent, the gp limit increases to 2,000 gp, and if he possesses the [[rangoric-srd/class-options/social-talents/Incredible Renown (Social Talent)|incredible renown]] social talent, the gp limit increases to 8,000 gp.

A vigilante must be at least 3rd level and have the [[rangoric-srd/class-options/social-talents/Renown (Social Talent)|renown]] social talent to select this talent.
