---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: weather-blessing
    name: "Weather Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: weather-blessing-minor
        name: "Minor Power"
        cards: [weather-blessing-storm-strike]
      - id: weather-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/weather
            value: query-warpriest-major-blessing
  - id: weather-blessing-storm-strike
    name: "Storm Strike"
    tags: [blessing-power]
  - id: weather-blessing-wind-barrier
    name: "Wind Barrier"
    tags: [blessing-power, blessing-power/weather]
---

# Weather Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]], granted by deities that grant the [[rangoric-srd/class-options/domains/Weather Domain|Weather domain]]._

**Storm Strike (minor)**: At 1st level, you can touch one weapon and grant it a blessing of stormy weather. For 1 minute, this weapon glows with blue or yellow sparks and deals an additional 1d4 points of electricity damage with each hit. This additional damage doesn’t stack with the additional damage from the _[[rangoric-srd/magic-items/weapon-abilities/Shock|shock]]_ or _[[rangoric-srd/magic-items/weapon-abilities/Shocking Burst|shocking burst]]_ weapon special abilities.

**Wind Barrier (major)**: At 10th level, you can create a barrier of fast winds around yourself for 1 minute. This acts as a _[[rangoric-srd/spells/Wind Wall|wind wall]]_ on all sides of your square, protects you with _[[rangoric-srd/spells/Feather Fall|feather fall]]_, and doesn’t interfere with your ranged attacks.
