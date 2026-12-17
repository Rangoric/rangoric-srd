---
srd-type: "class-option"
section: "Class Options"
option-type: "revelation"
class: ["Oracle"]
mystery: ["Intrigue"]
tags: [option-type/revelation]
status: draft
pi-review: 2026-11-10
cards:
  - id: revelation-poetic-vengeance
    name: "Poetic Vengeance (Revelation)"
    tags: [option-type/revelation, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: intrigue-mystery
        count: 1
---

# Poetic Vengeance

_A [[rangoric-srd/classes/Oracle#^oracle-revelation|revelation]] (Su) of the [[rangoric-srd/class-options/mysteries/Intrigue Mystery|intrigue]] mystery._

You constantly plot and scheme to take your revenge against those who wrong you. Once per day as an immediate action, after an enemy successfully affects you with an attack (whether with a spell, a physical attack, or any other sort of attack), you can force the enemy to take half the effects of its own attack (vs Will, attack bonus 1/2 your oracle level + your Charisma modifier). Any damage from the attack is halved, and non-damaging effects have a 50% chance to apply. If the non-damaging effect attacks a defense, it attacks the enemy with either the original effect’s attack bonus or this ability’s, whichever is lower.

At 10th level, you can use this ability twice per day, and at 20th level you can use it three times per day.
