---
srd-type: "class-option"
section: "Class Options"
option-type: "medium-spirit"
class: ["Medium"]
tags: [option-type/medium-spirit]
status: draft
pi-review: 2026-11-17
cards:
  - id: trickster-spirit
    name: "Trickster Spirit"
    tags: [option-type/medium-spirit]
    decks:
      - id: medium-spirit-power-lesser
        name: "Lesser Spirit Power"
        cards: [trickster-spirit-tricksters-edge]
      - medium-spirit-power-intermediate
      - medium-spirit-power-greater
      - medium-spirit-power-supreme
  - id: trickster-spirit-tricksters-edge
    name: "Trickster’s Edge"
    tags: [medium-spirit-power/lesser]
  - id: trickster-spirit-surprise-strike
    name: "Surprise Strike"
    tags: [medium-spirit-power/intermediate]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickster-spirit-tricksters-edge
        count: 1
  - id: trickster-spirit-transfer-magic
    name: "Transfer Magic"
    tags: [medium-spirit-power/greater]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickster-spirit-surprise-strike
        count: 1
  - id: trickster-spirit-legendary-trickster
    name: "Legendary Trickster"
    tags: [medium-spirit-power/supreme]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: trickster-spirit-transfer-magic
        count: 1
---

# Trickster Spirit

_A legend of [[rangoric-srd/classes/Medium (Class)#^medium-spirit|spirits]] for the [[rangoric-srd/classes/Medium (Class)|medium]]._ A trickster spirit is a savvy and manipulative master of skills.

**Spirit Bonus**: When you channel a trickster, your spirit bonus applies on Dexterity checks, skill checks, and Reflex Defense. ^trickster-spirit-bonus

**Seance Boon**: Choose one skill when you gain this seance boon. You gain a +1 bonus on skill checks using that skill, and that skill counts as a class skill for you. ^trickster-seance-boon

**Favored Locations**: Alleys, mazes, taverns, trap-filled locations.

**Influence Penalty**: You never count as an ally for the purpose of gaining benefits from another creature’s abilities, nor do you count as a willing target for spells. Anyone attempting to target you with a touch range spell, even a beneficial spell, must succeed at a melee touch attack, though you can still lower your defenses against harmless spells. You gain no benefit from another creature’s [[rangoric-srd/combat/Combat Special Attacks#Aid Another|aid another]] attempts. ^trickster-influence-penalty

**Taboos**: Choose one: you can’t abide revealing your true identity, and you break this taboo when anyone pierces your disguise, even your own allies; you can never tell the truth; you can never pass up a more lucrative offer, even if it causes you to switch sides. ^trickster-taboos

## Spirit Powers

**Trickster’s Edge (Lesser, Su)**: Choose any two skills. These skills count as class skills for you, and you are treated as if you had an additional number of ranks in those skills equal to your medium level (to a maximum of your character level). ^tricksters-edge

**Surprise Strike (Intermediate, Su)**: When you attack an opponent that’s denied its Dexterity bonus to AC, you deal 1d6 points of extra precision damage for every 3 medium levels. Your target counts as [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] against the first attack you make against that target in a day, regardless of abilities like [[rangoric-srd/classes/Barbarian#^barbarian-uncanny-dodge|uncanny dodge]]. After your first attack, that target is immune to being made flat-footed by your surprise strike for 24 hours. ^surprise-strike

**Transfer Magic (Greater, Su)**: You can allow the trickster to gain 1 point of influence over you to make a melee touch attack against another creature as a standard action. If the attack succeeds, you randomly steal one of the harmless spells of the highest spell level active on that creature, ending the effect for the original creature and gaining all remaining duration for yourself. This ability does not work on personal-range or instantaneous- or permanent-duration spells. ^transfer-magic

**Legendary Trickster (Supreme, Su)**: Once per day, instead of rolling for a skill check, you can choose your d20 result. Additionally, you gain the ability to change form at will as if using _[[rangoric-srd/spells/Polymorph, Greater|greater polymorph]]_, except that you can mimic the form of a specific individual. ^legendary-trickster
