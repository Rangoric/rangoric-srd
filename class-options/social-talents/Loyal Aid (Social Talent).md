---
srd-type: "class-option"
section: "Class Options"
option-type: "social-talent"
class: ["Vigilante"]
tags: [option-type/social-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: social-talent-loyal-aid
    name: "Loyal Aid"
    tags: [option-type/social-talent, social-talent-level/3, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: social-talent-renown
        count: 1
        as-of: levels
---

# Loyal Aid

_A [[rangoric-srd/classes/Vigilante#^vigilante-social-talent|social talent]] (Ex)._

The vigilante gains the service of a number of loyal allies who can help him gather information, cover for his two identities, or perform minor tasks. Inside his area of renown, a vigilante with this talent gains a bonus on Persuasion checks to [[rangoric-srd/skills/Persuasion#Gathering Information|gather information]] equal to half his vigilante level.

In addition, if the vigilante wants, he can task his friends to help cover for him by spreading false tales of his location and activities to others. This has the effect of increasing the DC of Persuasion checks to gather information about the vigilante and Fieldcraft checks to track him by an amount equal to his level. This lasts for 1 day, and can be used only once per week.

Finally, once per day, the vigilante can ask his allies to perform a minor task for him. This usually involves delivering a message, purchasing a piece of mundane gear worth 100 gp or less (which the vigilante must pay for), or retrieving an object owned by the vigilante (that would be easily accessible by the ally). This task might take other forms as well, subject to GM discretion, but can never involve combat or danger.

A vigilante must be at least 3rd level and have the [[rangoric-srd/class-options/social-talents/Renown (Social Talent)|renown]] social talent to select this talent.
