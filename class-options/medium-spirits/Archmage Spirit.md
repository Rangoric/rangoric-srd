---
srd-type: "class-option"
section: "Class Options"
option-type: "medium-spirit"
class: ["Medium"]
tags: [option-type/medium-spirit]
status: draft
pi-review: 2026-11-17
cards:
  - id: archmage-spirit
    name: "Archmage Spirit"
    tags: [option-type/medium-spirit]
    decks:
      - id: medium-spirit-power-lesser
        name: "Lesser Spirit Power"
        cards: [archmage-spirit-archmage-arcana]
      - medium-spirit-power-intermediate
      - medium-spirit-power-greater
      - medium-spirit-power-supreme
  - id: archmage-spirit-archmage-arcana
    name: "Archmage Arcana"
    tags: [medium-spirit-power/lesser]
  - id: archmage-spirit-arcane-surge
    name: "Arcane Surge"
    tags: [medium-spirit-power/intermediate]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: archmage-spirit-archmage-arcana
        count: 1
  - id: archmage-spirit-wild-arcana
    name: "Wild Arcana"
    tags: [medium-spirit-power/greater]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: archmage-spirit-arcane-surge
        count: 1
  - id: archmage-spirit-legendary-archmage
    name: "Legendary Archmage"
    tags: [medium-spirit-power/supreme]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: archmage-spirit-wild-arcana
        count: 1
---

# Archmage Spirit

_A legend of [[rangoric-srd/classes/Medium (Class)#^medium-spirit|spirits]] for the [[rangoric-srd/classes/Medium (Class)|medium]]._ An archmage spirit is a font of knowledge and arcane power.

**Spirit Bonus**: When you channel an archmage, your spirit bonus applies on [[rangoric-srd/rules/Concentration (Check)|concentration checks]], Intelligence checks, and Intelligence-based skill checks. ^archmage-spirit-bonus

**Seance Boon**: Your damaging spells deal an additional 2 points of damage of the same type that they would normally deal to each target. ^archmage-seance-boon

**Favored Locations**: Arcane redoubts, areas of unusual magic, libraries, schools.

**Influence Penalty**: You take a penalty equal to your spirit bonus on Strength checks, Strength-based skill checks, Constitution checks, attack rolls, and non-spell damage rolls. ^archmage-influence-penalty

**Taboos**: Choose one: you eschew all faith in the divine, so you must not be the willing target of divine spells or abilities and you can’t lower your Will Defense against even harmless divine spells and abilities; you must not pass up the opportunity to learn something new and significant (a nontrivial piece of information with a [[rangoric-srd/skills/Knowledge|Knowledge]] check of DC 20 or higher) when that opportunity is directly present; you must use your own magical solution to a challenge if you can, even if a mundane solution that would require fewer resources is available. ^archmage-taboos

## Spirit Powers

**Archmage Arcana (Lesser, Su)**: Instead of your normal spells per day for your medium level, you use the spells per day from [[rangoric-srd/classes/Mesmerist#^table-the-mesmerist|Table: The Mesmerist]]. For each level of spell you can now cast (including level 0), each time you channel an archmage spirit, select a single spell of that level from the [[rangoric-srd/spells/Sorcerer and Wizards Spell List|sorcerer/wizard spell list]] to add to your [[rangoric-srd/spells/Medium Spell List|medium spell list]] and spells known until you lose contact with the archmage. When you cast these spells, they count as arcane (though not for the purpose of fulfilling prerequisites), and thus you must provide verbal and somatic components instead of [[rangoric-srd/spells/Magic Overview#Psychic Components|thought and emotion components]]. ^archmage-arcana

**Arcane Surge (Intermediate, Su)**: You can allow the archmage spirit to gain 1 point of influence over you in order to cast one of your medium spells known without expending a spell slot. When you do so, the caster level and DC of the spell increase by 1, and you can’t apply metamagic to the spell. ^arcane-surge

**Wild Arcana (Greater, Su)**: You can allow the archmage spirit to gain 1 point of influence over you in order to cast any sorcerer/wizard spell of a level you can cast. You must expend a spell slot of the appropriate level, and you can’t apply metamagic to the spell. ^wild-arcana

**Legendary Archmage (Supreme, Su)**: Once per day, you can cast any spell on the sorcerer/wizard spell list as if using the wild arcana ability, except the archmage doesn’t gain 1 point of influence over you, the spell doesn’t require a spell slot, and you can select a spell of any level. ^legendary-archmage
