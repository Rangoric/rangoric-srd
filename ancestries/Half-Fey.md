---
srd-type: "ancestry"
section: "Ancestries"
status: draft
pi-review: 2026-11-10
kind: "As the mortal parent’s ancestry (counts as Fey for all special abilities and effects)"
ability-scores: "As the mortal parent's"
size: "Medium"
speed: "30 ft."
image: "[[rangoric-art/pictures/ancestry-half-fey.png]]"
cssclasses: [srd-card, srd-ancestry]
cards:
  - id: half-fey
    name: "Half-Fey"
    tags: [ancestry]
    size: medium
    on: Level Adjustment # monsters/Monsters as Ancestries
    type: untyped
    magnitude: 1
    decks:
      - id: ancestry-traits
        name: "Ancestry Traits"
        capacity:
          - tag: ancestry-slot/half-fey-base-speed
            value: 1
          - tag: ancestry-slot/low-light-vision
            value: 1
          - tag: ancestry-slot/half-fey-fey-blood
            value: 1
          - tag: ancestry-slot/half-fey-spell-like-ability
            value: 1
          - tag: ancestry-slot/half-fey-ageless
            value: 1
          - tag: ancestry-slot/half-fey-languages
            value: 1
        cards: [half-fey-base-speed, low-light-vision, half-fey-fey-blood, half-fey-spell-like-ability, half-fey-ageless, half-fey-languages]
  - id: half-fey-base-speed
    name: "Base Speed 30 ft."
    tags: [ancestry-slot/half-fey-base-speed]
    on: Speed
    type: base
    magnitude: 30
  - id: half-fey-fey-blood
    name: "Fey Blood"
    tags: [ancestry-slot/half-fey-fey-blood]
  - id: half-fey-spell-like-ability
    name: "Spell-Like Ability"
    tags: [ancestry-slot/half-fey-spell-like-ability]
  - id: half-fey-ageless
    name: "Ageless"
    tags: [ancestry-slot/half-fey-ageless]
  - id: half-fey-languages
    name: "Languages"
    tags: [ancestry-slot/half-fey-languages]
    decks:
      - id: languages
        name: "Languages"
        cards: [language-common]
---

# Half-Fey

_As the mortal parent’s ancestry (counts as [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^fey|Fey]] for all special abilities and effects)_

![[rangoric-art/pictures/ancestry-half-fey.png|300]]

- **Ability Scores** As the mortal parent's
- **Size** Medium
- **Speed** 30 ft.

Half-fey have the ability score modifiers of their mortal parent’s ancestry, not their fey parent’s.

## Ancestry Traits

- **Low-Light Vision**: Half-fey have [[rangoric-srd/rules/Special Abilities and Conditions#Low-Light Vision|low-light vision]].
- **Fey Blood**: Half-fey have a +1 ancestry bonus on defenses against illusion and enchantment spells and spell-like abilities, which increases by +1 for every four levels they attain (see [[rangoric-srd/ancestries/ancestry-traits/Fey Blood|fey blood]]). For all special abilities and effects, half-fey are considered fey: for example, they can use special fey weapons and magic items with racially specific powers as if they were fey.
- **Spell-Like Ability**: 3/day—_[[rangoric-srd/spells/Good Luck|good luck]]_ or _[[rangoric-srd/spells/Bad Luck|bad luck]]_ (its choice each time) (caster level equal to the half-fey’s character level).
- **Ageless**: Half-fey, despite their mixed heritage, do not age like mortals and cannot die from old age. When they reach young adulthood, half-fey age normally for 3d20 years, and then their appearance doesn’t change. Thus, some stop aging in their twenties or thirties while others gain an aged and wizened appearance. No matter what age a half-fey appears to be, it suffers no aging-related benefits or penalties to ability scores.

**Languages**: [[rangoric-srd/languages/Common|Common]]; Fae and Sylvan, if raised by the fey parent

**Bonus Languages**: Any language spoken by either parent

Level Adjustment: +1 (see [[rangoric-srd/monsters/Monsters as Ancestries#^level-adjustment|level adjustment]])

## Description

Half-fey are born of the passionate union between a feeorin and a mortal, the mortal attracted to the utter grace of the fey, and the feeorin to the intense ardor of the mortal. Unfortunately, these relationships seldom last beyond a fleeting moment in each other’s arms, and mortal women find the labor and birth extremely difficult if not dangerous. A successful Con check of DC 20 is required to survive. If successful, the mother takes 2d4+2 points of Constitution damage.

Like other fey, half-fey are cross-fertile with other ancestries, however the diluted fey blood is not as receptive to the fey realm’s magical sway. If a half-fey mates with a feeorin, the resulting child is a common fey, while the offspring of a half-fey and common fey union would be half-fey. A half-fey to mortal coupling would result in a mortal with the potential to attain the [[rangoric-srd/prestige-classes/Fey-Touched|Fey-touched]] prestige class later in life, due to the faerie blood in his veins.

**Personality:** Half-fey are frequently amused where their fey-blooded relatives would be joyous and excited. They often share the dominant traits of their fey parentage, yet to a more subdued degree.

**Physical Description:** The appearance of a half-fey is closely tied to that of their parents. The fey characteristics mix equally with the mortal, resulting in a graceful mixture of features. Supernatural abilities of the parent gained from Aspects of Nature do not pass on to the children, though physical attributes do. For example, a half-fey born to a feeorin Fey of Summer’s Fury (see [[rangoric-srd/ancestries/aspects-of-nature/Aspects of Nature|Aspects of Nature]]) and a dwarf would have a rich auburn beard and hair, lightly reddish tanned skin, orange-flecked eyes, and stand slightly taller than typical dwarves. On rare occasions, some half-fey exhibit a patchwork assemblage of physical features from their parentage—one eye, limb, and ear appearing fey, while the others draw from the mortal parent, and blotchy-freckled skin of both parents’ skin types. Fey see this as a blessing from Nature, and help to provide the best living conditions and opportunities for the child. Mortals see these half-fey as somewhat freakish, and tend to avoid them or drive them off altogether.

**Relations:** Frequently brought up by the fey parent and their clan (especially if the mother has died), a half-fey exhibits a more moderate attitude toward other ancestries compared to the standard fey outlook. A half-fey of feeorin parentage would see it as their responsibility to protect his adventuring companions, where a half-fey of faerie parentage would simply be excited to interact with so many interesting people for a dangerous and intriguing journey.

**Alignment:** Half-fey value both the fey and mortal ways of life, and enjoy the freedoms their mixed birth allows them. Half-fey are often chaotic in nature, due to the influence of their fey blood and the slight tugging from the “calling of the wild” within them. They are frequently good or neutral, though evil half-fey exist and have taken up the [[rangoric-srd/prestige-classes/Faerie Hunter|faerie hunter]] or [[rangoric-srd/prestige-classes/Mortal Slayer|mortal slayer]] prestige classes out of hatred for their parents or their own potential pariah status.

**Half-fey Lands:** Half-fey typically reside with their fey parent in the fey realm, however an occasional mortal parent has been known to raise their child among mortals.

**Religion:** Half-fey often choose to worship a deity of Nature or some other facet of their fey parent’s outlook.

**Language:** Half-fey speak the languages of the fey or mortal society in which they are raised.

**Names:** Reflecting their nature, the names of half-fey are a blending of names from both their parents.

**Adventurers:** Half-fey answer the wild calling within them with adventure. They seek out interesting and faithful companions to join them in the exciting and profitable pursuit of adventuring.
