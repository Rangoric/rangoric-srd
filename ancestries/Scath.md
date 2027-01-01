---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "As the mortal parent’s ancestry (counts as Fey for all special abilities and effects)"
ability-scores: "+1 Dex, +2 Wis, –1 Con, –2 Cha"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-default.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: scath
    name: "Scath"
    tags: [ancestry]
    size: medium
    effects:
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-aquan
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-common
      - on: Bonus Language Option
        type: base
        magnitude: 1
        for: language-terran
      - on: Level Adjustment # monsters/Monsters as Ancestries
        type: untyped
        magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/scath-base-speed
            value: 1
          - tag: ancestry-slot/scath-dexterity
            value: 1
          - tag: ancestry-slot/scath-wisdom
            value: 1
          - tag: ancestry-slot/scath-constitution
            value: 1
          - tag: ancestry-slot/scath-charisma
            value: 1
          - tag: ancestry-slot/scath-darkvision
            value: 1
          - tag: ancestry-slot/deep-fey-light-sensitivity
            value: 1
          - tag: ancestry-slot/scath-spell-resistance
            value: 1
          - tag: ancestry-slot/scath-fey-blood
            value: 1
          - tag: ancestry-slot/scath-spell-like-abilities
            value: 1
          - tag: ancestry-slot/scath-languages
            value: 1
        cards: [scath-base-speed, scath-dexterity, scath-wisdom, scath-constitution, scath-charisma, scath-darkvision, deep-fey-light-sensitivity, scath-spell-resistance, scath-fey-blood, scath-spell-like-abilities, scath-languages]
  - id: scath-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/scath-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: scath-dexterity
    name: "Scath Dexterity +1"
    tags: [ancestry-slot/scath-dexterity]
    on: Dexterity
    type: ancestry
    magnitude: 1
  - id: scath-wisdom
    name: "Scath Wisdom +2"
    tags: [ancestry-slot/scath-wisdom]
    on: Wisdom
    type: ancestry
    magnitude: 2
  - id: scath-constitution
    name: "Scath Constitution -1"
    tags: [ancestry-slot/scath-constitution]
    on: Constitution
    type: ancestry
    magnitude: -1
  - id: scath-charisma
    name: "Scath Charisma -2"
    tags: [ancestry-slot/scath-charisma]
    on: Charisma
    type: ancestry
    magnitude: -2
  - id: scath-darkvision
    name: "Darkvision"
    tags: [ancestry-slot/scath-darkvision]
  - id: scath-spell-resistance
    name: "Spell Resistance"
    tags: [ancestry-slot/scath-spell-resistance]
  - id: scath-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/scath-fey-blood]
  - id: scath-spell-like-abilities
    name: "Spell-Like Abilities"
    tags: [ancestry-slot/scath-spell-like-abilities]
  - id: scath-languages
    name: "Languages"
    tags: [ancestry-slot/scath-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-fae, language-sylvan, language-undercommon]
---

# Scath

_As the mortal parent’s ancestry (counts as [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]] for all special abilities and effects)_

![[rangoric-art/pictures/ancestry-default.png|300]]

- **Ability Scores** +1 Dex, +2 Wis, –1 Con, –2 Cha
- **Size** Medium
- **Speed** 30 ft.

## Ancestry Traits

- **Darkvision**: Scath can see perfectly in darkness, even in magical darkness such as that created by _[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_ spells. They have [[rangoric-srd/rules/Special Abilities and Conditions#Darkvision|darkvision]] to a range of 60 feet.
- **Light Sensitivity**: Scath gain most of their sustenance from the darkness and are adversely affected by light. They have [[rangoric-srd/ancestries/ancestry-traits/Light Sensitivity (Deep Fey Trait)|their own, harsher light sensitivity]]. Scath living near the surface world sometimes manufacture special protective eyewear and skin salves to counteract these penalties.
- **Spell Resistance**: Scath have [[rangoric-srd/rules/Special Abilities and Conditions#Spell Resistance|spell resistance]] 5 + character level.
- **Fey Blood**: Scath have a +1 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every four levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]). For all special abilities and effects, scath are considered fey: for example, they can use special fey weapons and magic items with racially specific powers as if they were fey.
- **Spell-Like Abilities**: 1/day—_[[rangoric-srd/spells/Deeper Darkness|deeper darkness]]_, _[[rangoric-srd/spells/Dispel Magic|dispel magic]]_ (caster level equal to the scath’s character level).

**Languages**: Fae, Sylvan, [[rangoric-srd/languages/Undercommon|Undercommon]]

**Bonus Languages**: Aquan, [[rangoric-srd/languages/Common|Common]], [[rangoric-srd/languages/Terran|Terran]]

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]]), except when unprotected in surface campaigns, for which no number is given.

## Description

Rarer than the deep fey, the Scath are children born to mortal and deep fey parents. Deep fey seldom take mortals as partners, but when they do, they bond for life. Given the trust and life-long commitment involved in a relationship with a deep fey spouse, a scath is typically raised in the deep fey society.

As in the pregnancies of mortal mothers carrying a half fey child, those of a “half deep fey” find the labor and birth just as difficult and dangerous. The mother needs to make a successful Con check of DC 20 to survive. If successful, the mother takes 2d4+2 points of Constitution damage. Unlike other fey crossbreeds, scath are born sterile, and cannot breed with any ancestries.

**Personality:** Scath share the distrust their deep fey parent has for other ancestries. They are quick to suspect the worst from someone, and are slow to befriend someone new. Once scath befriend someone, however, they are friends for life.

**Physical Description:** Scath are stony-gray in color with skin tones of their parents marbled across their body. They retain the black ram-like horns of the deep fey parent, as well as the dull black hair, snaky tails, and pointed ears (though shorter than those of a deep fey).

**Relations:** Normally brought up in the deep fey society (especially if the mother has died), the scath exhibits the same outwardly suspicious attitude toward other ancestries. Scath are protective of those they see as members of their community, family, or adventuring party. Deep fey quickly accept these half mortals, feeling that if a deep fey trusted the mortal enough to have a child, then mortal and child can be trusted as members of the deep fey society. Those few raised outside of the deep fey society are approached carefully by deep fey, but are often accepted after they have been verified as scath. Like their deep fey parent, scath are quick to jump to Nature’s defense, and tend to be wary of those who seem aggressive and careless.

**Alignment:** Scath raised in the deep fey society are typically lawful good, however an occasional lawful neutral or chaotic good person grows up among them. Those raised outside of the deep fey society can be of any alignment.

**Scath Lands:** Scath, typically reared in the deep fey culture, live in or near the darkest caves, sacred grottoes, and underground fungal forests of the fey realm and the mortal planes. The deep fey make their homes deep under the surface of the fey realm on the shores of underground lakes, in enormous caverns, or within deep crevasses.

**Religion:** Following the beliefs of the deep fey society, scath are not an overly religious sort, yet the few religions followed are worshiped fervently. Underworld aspects of Nature and the benevolent mortal deities of the dark are given equal attention by scath.

**Language:** Scath speak the languages of their parents: Sylvan and the deep fey dialect of Fae. As the children of deep fey, they also find most ancestries they encounter in the subterranean world dangerous and worthy of caution. Scath also follow the deep fey philosophy of learning the universal languages of those creatures they might meet: Common for the mortal surface ancestries, Aquan for the creatures met in subterranean lakes and streams, and the coarse and raspy Terran to speak with creatures of the earth.

**Names:** Scath names are often chosen from among the Deep Fae words for light and fire. They are also named using the words describing the crystals or bioluminescent lichens sometimes found in caves nearer the surface. Occasionally, they have names signifying the relationship of their parents—acceptance, hope, and trust—in one parent’s native tongue.

**Adventurers:** Scath seek to defend the caves of their homelands, protect the surface world from collapsing into shallow caverns, and guard the sacred beauty of Nature’s underground forests, lakes, and crystalline caves from the foul enemies of the subterranean world.
