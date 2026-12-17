---
srd-type: "class-option"
section: "Class Options"
option-type: "blessing"
class: ["Warpriest"]
tags: [option-type/blessing]
status: draft
pi-review: 2026-11-10
cards:
  - id: wildfire-blessing
    name: "Wildfire Blessing"
    tags: [option-type/blessing, unique]
    decks:
      - id: wildfire-blessing-minor
        name: "Minor Power"
        cards: [wildfire-blessing-leaping-flames]
      - id: wildfire-blessing-major
        name: "Major Power"
        capacity:
          - tag: blessing-power/wildfire
            value: query-warpriest-major-blessing
  - id: wildfire-blessing-leaping-flames
    name: "Leaping Flames"
    tags: [blessing-power]
  - id: wildfire-blessing-fiery-wake
    name: "Fiery Wake"
    tags: [blessing-power, blessing-power/wildfire]
---

# Wildfire Blessing

_A [[rangoric-srd/classes/Warpriest#^warpriest-blessings|warpriest blessing]]. In the flames of a wildfire you take inspiration._

**Deities**: Evil deities that offer the [[rangoric-srd/class-options/blessings/Fire (Blessing)|Fire blessing]] or nonevil deities with disasters in their portfolios.

**Leaping Flames (minor)**: You touch an ally to bless it with the speed of a wildfire for 1 minute. The ally gains a +10-foot enhancement bonus to its base speed, and the ally gains a +1 dodge bonus to its AC against attacks of opportunity.

**Fiery Wake (major)**: At 10th level, when you move, you can use a swift action to invoke a blazing blessing on yourself. For the rest of your turn, your movement leaves behind a 10-foot-tall wall of opaque fire in your path. The wall burns for 1 minute. A creature that touches the wall takes 2d6 points of fire damage.
