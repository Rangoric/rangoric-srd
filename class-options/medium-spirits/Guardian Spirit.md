---
srd-type: "class-option"
section: "Class Options"
option-type: "medium-spirit"
class: ["Medium"]
tags: [option-type/medium-spirit]
status: draft
pi-review: 2026-11-17
cards:
  - id: guardian-spirit
    name: "Guardian Spirit"
    tags: [option-type/medium-spirit]
    decks:
      - id: medium-spirit-power-lesser
        name: "Lesser Spirit Power"
        cards: [guardian-spirit-guardians-shield]
      - medium-spirit-power-intermediate
      - medium-spirit-power-greater
      - medium-spirit-power-supreme
  - id: guardian-spirit-guardians-shield
    name: "Guardian’s Shield"
    tags: [medium-spirit-power/lesser, lent]
    decks:
      - id: proficiency
        name: "Proficiencies"
        cards: [armor-proficiency-heavy, shield-proficiency, tower-shield-proficiency]
  - id: guardian-spirit-absorb-blow
    name: "Absorb Blow"
    tags: [medium-spirit-power/intermediate]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: guardian-spirit-guardians-shield
        count: 1
  - id: guardian-spirit-sudden-block
    name: "Sudden Block"
    tags: [medium-spirit-power/greater]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: guardian-spirit-absorb-blow
        count: 1
  - id: guardian-spirit-legendary-guardian
    name: "Legendary Guardian"
    tags: [medium-spirit-power/supreme]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: guardian-spirit-sudden-block
        count: 1
---

# Guardian Spirit

_A legend of [[rangoric-srd/classes/Medium (Class)#^medium-spirit|spirits]] for the [[rangoric-srd/classes/Medium (Class)|medium]]._ A guardian spirit is an exemplar of protection and defense.

**Spirit Bonus**: When you channel a guardian, your spirit bonus applies to AC, Fortitude Defense, and Reflex Defense, and on Constitution checks. ^guardian-spirit-bonus

**Seance Boon**: You gain a +1 bonus to [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]]. ^guardian-seance-boon

**Favored Locations**: City walls, forts, gates, keeps.

**Influence Penalty**: When attacking, you always [[rangoric-srd/combat/Combat Actions#^fighting-defensively-as-a-standard-action|fight defensively]], and when casting a spell, you always [[rangoric-srd/rules/Concentration (Check)|cast defensively]]. You take a penalty on damage rolls equal to your spirit bonus. ^guardian-influence-penalty

**Taboos**: Choose one: you must always protect others from danger when you can (including defeated enemies, but not enemies that are an active threat to you and others); you must keep your body in fit physical condition, and you break this taboo every time you drop below half your maximum hit points; you must speak no words and use no abilities with the sonic descriptor, and you break this taboo if you become enraged, [[rangoric-srd/rules/Special Abilities and Conditions#^frightened|frightened]], or [[rangoric-srd/rules/Special Abilities and Conditions#^panicked|panicked]]. ^guardian-taboos

## Spirit Powers

**Guardian’s Shield (Lesser, Su)**: You gain proficiency in heavy armors and shields (including tower shields). ^guardians-shield

**Absorb Blow (Intermediate, Su)**: You gain [[rangoric-srd/rules/Special Abilities and Conditions#Damage Reduction|DR]]/— and [[rangoric-srd/rules/Special Abilities and Conditions#Resistance to Energy|resistance]] to acid, cold, electricity, fire, and sonic equal to 1/2 your medium level. Add _[[rangoric-srd/spells/Paladin’s Sacrifice|paladin’s sacrifice]]_ to your medium spells known as a 2nd-level spell. ^absorb-blow

**Sudden Block (Greater, Su)**: After an enemy’s attack would hit you or an adjacent creature, you can use spirit surge to increase the victim’s AC, possibly causing the attack to fail, by rolling your spirit surge die and adding it to the chosen character’s AC. You must not be [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]], and you must be aware of the attack. If use of this ability causes the enemy’s attack to miss, you can make an attack at your highest base attack bonus against that enemy as an immediate action. ^sudden-block

**Legendary Guardian (Supreme, Su)**: Once per day as an immediate action, you can ignore the effects of a single attack against you, including enemy spells targeting you or whose area or effect includes you. The attack affects other creatures as normal. ^legendary-guardian
