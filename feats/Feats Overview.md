---
srd-type: "overview"
section: "Feats"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-armor-mastery-training # armor training, or any Armor Focus
    name: "Armor Training or Armor Focus"
    tags: [query]
    steps:
      - count-cards-by-template: fighter-armor-training-1
      - count-cards-by-template: armor-focus
      - at-most: 1
  - id: query-armor-mastery-attack-bonus # base attack bonus, or character level with Improved Armor Focus
    name: "Armor Mastery Base Attack Bonus"
    tags: [query]
    steps:
      - add-query: query-card-by-id
        query-params:
          id: improved-armor-focus
      - at-most: 1 # one card per suit: a second must not double the level
      - multiply-query: query-character-level
      - subtract-query: query-base-attack-bonus
      - at-least: 0
      - add-query: query-base-attack-bonus # max(character level × held, base attack bonus)
  - id: query-armor-mastery-attack-or-fighter-level # as query-shield-mastery-attack-or-fighter-level
    name: "Armor Mastery Base Attack Bonus or Fighter Level"
    tags: [query]
    params: [attack, fighter]
    steps:
      - add-query: query-feat-fighter-level
      - subtract: $fighter
      - subtract-query: query-armor-mastery-attack-bonus
      - add: $attack
      - at-least: 0
      - add-query: query-armor-mastery-attack-bonus
      - subtract: $attack
      - add: 1
  - id: query-armor-mastery-armor # 1 while armor mastery feats can be used in the suit worn
    name: "Armor Mastery Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: armor
      - at-most: 1
      - count-cards-by-template: fighter-armor-training-1
      - subtract: 1
      - at-least: 0 # 1 with armor training and a suit worn
      - add-value: Armor Mastery Armor
        best-of: [base] # 1 while a suit an Armor Focus picked is worn
      - at-most: 1
      - subtract-query: query-armor-nonproficient
      - at-least: 0 # and proficient with it
  - id: query-shield-mastery-focus
    name: "Shield Focus or Armor Training"
    tags: [query]
    steps:
      - count-cards-by-template: shield-focus
      - count-cards-by-template: fighter-armor-training-1
      - at-most: 1
  - id: query-shield-mastery-attack-bonus # base attack bonus, or character level with Improved Shield Focus
    name: "Shield Mastery Base Attack Bonus"
    tags: [query]
    steps:
      - add-query: query-character-level
      - multiply-query: query-card-by-id
        query-params:
          id: improved-shield-focus
      - subtract-query: query-base-attack-bonus
      - at-least: 0
      - add-query: query-base-attack-bonus # max(character level × held, base attack bonus)
  - id: query-shield-mastery-attack-or-fighter-level # as query-attack-bonus-or-fighter-level, with the above
    name: "Shield Mastery Base Attack Bonus or Fighter Level"
    tags: [query]
    params: [attack, fighter]
    steps:
      - add-query: query-feat-fighter-level
      - subtract: $fighter
      - subtract-query: query-shield-mastery-attack-bonus
      - add: $attack
      - at-least: 0
      - add-query: query-shield-mastery-attack-bonus
      - subtract: $attack
      - add: 1
  - id: query-shield-mastery-shield # 1 while wielding a shield with which you are proficient
    name: "Shield Mastery Shield"
    tags: [query]
    steps:
      - count-cards-by-tags: shield
      - at-most: 1
      - subtract-query: query-shield-nonproficient
      - at-least: 0
  - id: query-teamwork-feats
    name: "Teamwork Feats"
    tags: [query]
    steps:
      - count-cards-by-tags: [feat, teamwork]
---

## Feats

### Prerequisites

Some feats have prerequisites. Your character must have the indicated ability score, class feature, feat, skill, base attack bonus, or other quality designated in order to select or use that feat. A character can gain a feat at the same level at which he or she gains the prerequisite.

A character can’t use a feat if he or she has lost a prerequisite, but he or she does not lose the feat itself. If, at a later time, the character regains the lost prerequisite, he or she immediately regains full use of the feat that prerequisite enables.

**Virtual Feats**: If you effectively have a feat as a class feature or special ability, you can use that virtual feat as a prerequisite for other feats. If, for example, a class feature or ability says it is the same as [[rangoric-srd/feats/Fey Magic|Fey Magic]], you are considered to have Fey Magic for the purpose of taking [[rangoric-srd/feats/Hypnotizing Magic|Hypnotizing Magic]]. If you ever lose the virtual prerequisite for any reason, you also lose access to any feats you acquired through it. ^virtual-feats

### Types of Feats

Some feats are general, meaning that no special rules govern them as a group. Others are item creation feats, which allow spellcasters to create magic items of all sorts. A metamagic feat lets a spellcaster prepare and cast a spell with greater effect, albeit as if the spell were a higher spell level than it actually is.

A feat's type is a [[rangoric-srd/Tag Register|tag]] on its note, such as _fighter-bonus_, _metamagic_ or _style_. General feats have no type tag. Epic, divine and wild feats are described in [[rangoric-srd/epic/Epic Feats#Types of Epic Feats|Epic Feats]], psionic and metapsionic feats in [[rangoric-srd/psionics/Psionic Feats|Psionic Feats]], and spelltouched feats in [[rangoric-srd/unearthed-arcana/Spelltouched Feats|Spelltouched Feats]]. A character with the [[rangoric-srd/feats/stamina/Combat Stamina|Combat Stamina]] feat can spend stamina on the combat tricks of their combat feats ([[rangoric-srd/feats/stamina/Stamina|Stamina]]).

##### Armor Mastery Feats

A feat with the tag _armor-mastery_ requires the fighter’s [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature; [[rangoric-srd/feats/Armor Focus|Armor Focus]] counts as armor training for them. Armor mastery feats count as combat feats for all purposes, including which classes can select them as bonus feats, so they also carry the _fighter-bonus_ tag. You gain the benefits of an armor mastery feat only while wearing armor with which you are proficient and only while wearing a type of armor that matches the feat’s armor proficiency prerequisite, if any. Armor mastery feats without armor proficiency prerequisites can be used while wearing any suit of armor. ^armor-mastery-feats

##### Critical Feats

A feat with the tag _critical_ adds an effect to your [[rangoric-srd/combat/Combat Actions#^critical-hits|critical hits]]. When you score a critical hit, you can apply the effect of only one critical feat to it, in addition to the damage dealt, unless you have [[rangoric-srd/feats/Critical Mastery|Critical Mastery]]. ^critical-feats

##### Fighter Bonus Feats

Any feat with the tag _fighter-bonus_ can be selected as a fighter’s bonus feat. This designation does not restrict characters of other classes from selecting these feats, assuming that they meet any prerequisites.

##### Item Creation Feats

An item creation feat lets a spellcaster create a magic item of a certain type. Regardless of the type of items they involve, the various item creation feats all have certain features in common.

**XP Cost**: Experience that the spellcaster would normally keep is expended when making a magic item. The XP cost equals 1/25 of the cost of the item in gold pieces. A character cannot spend so much XP on an item that he or she loses a level. However, upon gaining enough XP to attain a new level, he or she can immediately expend XP on creating an item rather than keeping the XP to advance a level.

**Raw Materials Cost**: The cost of creating a magic item equals one-half the sale cost of the item.

Using an item creation feat also requires access to a laboratory or magical workshop, special tools, and so on. A character generally has access to what he or she needs unless unusual circumstances apply.

**Time**: Creating a magic item takes crafting sessions, as [[rangoric-srd/rules/Crafting|Crafting]] describes.

**Item Cost**: Brew Potion, Craft Wand, and Scribe Scroll create items that directly reproduce spell effects, and the power of these items depends on their caster level—that is, a spell from such an item has the power it would have if cast by a spellcaster of that level. The price of these items (and thus the XP cost and the cost of the raw materials) also depends on the caster level. The caster level must be high enough that the spellcaster creating the item can cast the spell at that level. To find the final price in each case, multiply the caster level by the spell level, then multiply the result by a constant, as shown below:

_Scrolls_: Base price = spell level x caster level x 25 gp.

_Potions_: Base price = spell level x caster level x 50 gp.

_Wands_: Base price = spell level x caster level x 750 gp.

A 0-level spell is considered to have a spell level of 1/2 for the purpose of this calculation.

**Extra Costs**: Any potion, scroll, or wand that stores a spell with a costly material component or an XP cost also carries a commensurate cost. For potions and scrolls, the creator must expend the material component or pay the XP cost when creating the item. For a wand, the creator must expend fifty copies of the material component or pay fifty times the XP cost.

Some magic items similarly incur extra costs in material components or XP, as noted in their descriptions.

##### Metamagic Feats

As a spellcaster’s knowledge of magic grows, she can learn to cast spells in ways slightly different from the ways in which the spells were originally designed or learned. Preparing and casting a spell in such a way is harder than normal but, thanks to metamagic feats, at least it is possible. Spells modified by a metamagic feat use a spell slot higher than normal. This does not change the level of the spell, so its attack bonus does not go up. Metamagic feats do not affect spell-like abilities.

**Wizards and Divine Spellcasters**: Wizards and divine spellcasters must prepare their spells in advance. During preparation, the character chooses which spells to prepare with metamagic feats (and thus which ones take up higher-level spell slots than normal).

**Spontaneous Casters**: Spontaneous casters, such as sorcerers and bards, choose spells as they cast them. They can choose when they cast their spells whether to apply their metamagic feats to improve them. As with other spellcasters, the improved spell uses up a higher-level spell slot. But because the spontaneous caster has not prepared the spell in a metamagic form in advance, he must apply the metamagic feat on the spot. Therefore, such a character must also take more time to cast a metamagic spell (one enhanced by a metamagic feat) than he does to cast a regular spell. If the spell’s normal casting time is 1 action, casting a metamagic version is a full action for a spontaneous caster. (This isn’t the same as a 1-round casting time.) The only exception is for spells modified by the [[rangoric-srd/feats/Quicken Spell|Quicken Spell]] metamagic feat, which can be cast as normal using the feat. For a spell with a longer casting time, it takes an extra full action to cast the spell.

**Spontaneous Casting and Metamagic Feats**: Anyone who casts a spell spontaneously can apply the metamagic feats they have to it.

**Effects of Metamagic Feats on a Spell**: In all ways, a metamagic spell operates at its original spell level, even though it is prepared and cast as a higher-level spell. Attack bonus modifications are not changed unless stated otherwise in the feat description. The modifications made by these feats only apply to spells cast directly by the feat user. A spellcaster can’t use a metamagic feat to alter a spell being cast from a wand, scroll, or other device.

Metamagic feats that eliminate components of a spell don’t eliminate the attack of opportunity provoked by casting a spell while threatened. However, casting a spell modified by Quicken Spell does not provoke an attack of opportunity.

Metamagic feats cannot be used with all spells. See the specific feat descriptions for the spells that a particular feat can’t modify.

**Multiple Metamagic Feats on a Spell**: A spellcaster can apply multiple metamagic feats to a single spell. Changes to its level are cumulative. You can’t apply the same metamagic feat more than once to a single spell.

**Magic Items and Metamagic Spells**: With the right item creation feat, you can store a metamagic version of a spell in a scroll, potion, or wand. Level limits for potions and wands apply to the spell’s higher spell level (after the application of the metamagic feat). A character doesn’t need the metamagic feat to activate an item storing a metamagic version of a spell.

**Counterspelling Metamagic Spells**: Whether or not a spell has been enhanced by a metamagic feat does not affect its vulnerability to counterspelling or its ability to counterspell another spell.

##### Performance Feats

A feat with the tag _performance_ is used when you make a [[rangoric-srd/rules/Performance Combat#^performance-combat-check|performance combat check]], typically granting a special action that occurs when you make that check. Unless you have the [[rangoric-srd/feats/Masterful Display|Masterful Display]] feat, you can only apply the effect of one performance feat to each performance combat check you make. [[rangoric-srd/rules/Performance Combat#Performance Feats|Performance Combat]] lists them. ^performance-feats

##### Shield Mastery Feats

A feat with the tag _shield-mastery_ requires [[rangoric-srd/feats/Shield Focus|Shield Focus]]. Characters with the fighter’s [[rangoric-srd/classes/Fighter#^fighter-armor-training|armor training]] class feature can ignore the Shield Focus prerequisite of shield mastery feats. Shield mastery feats count as combat feats for all purposes, including which classes can select them as bonus feats, so they also carry the _fighter-bonus_ tag. You gain the benefits of a shield mastery feat only while wielding a shield with which you are proficient. ^shield-mastery-feats

##### Stare Feats

A feat with the tag _stare_ adds an effect to the [[rangoric-srd/classes/Mesmerist#^mesmerist-painful-stare|painful stare]] of a mesmerist. When your painful stare deals damage, you can apply the effect of only one stare feat to it, chosen before the damage roll, unless you have [[rangoric-srd/feats/Compounded Pain|Compounded Pain]]. ^stare-feats

##### Style Feats

A feat with the tag _style_ sets a fighting stance. As a swift action, you can enter the stance of a style feat you have. You can't enter a stance before combat begins, but once you do, it lasts until you end it (a free action) or enter another. You can be in only one style's stance at a time. Feats that build on a style feat often work only "while using" that style, meaning while you are in its stance. ^style-feats

##### Targeting Feats

A feat with the tag _targeting_ aims a ranged attack to hinder a foe rather than only to hurt it, such as [[rangoric-srd/feats/Ranged Disarm|disarming]] or [[rangoric-srd/feats/Ranged Trip|tripping]] it from afar. Attacks made with targeting feats count as called shots for effects that modify called shots. ^targeting-feats

##### Weapon Mastery Feats

A feat with the tag _weapon-mastery_ takes a high level of martial skill. Weapon mastery feats count as combat feats for all purposes, including which classes can select them as bonus feats, so they also carry the _fighter-bonus_ tag. You gain the benefits of a weapon mastery feat only while wielding a weapon that belongs to a [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|weapon group]] you have selected with the fighter’s [[rangoric-srd/classes/Fighter#^fighter-weapon-training|weapon training]] class feature (an “appropriate weapon”), and any effect of these feats related to attacks applies only to attacks from such weapons unless the feat says otherwise. Characters who lack the weapon training class feature can access weapon mastery feats by taking the [[rangoric-srd/feats/Martial Focus|Martial Focus]] feat. ^weapon-mastery-feats

### Feat Descriptions

Here is the format for feat descriptions.

##### Teamwork Feats

A feat with the tag _teamwork_ works only alongside allies who also have it. Teamwork feats grant large bonuses, but only under specific circumstances: in most cases an ally who also has the feat has to be positioned as the feat describes, and the feat gives no bonus if its conditions aren’t met. Allies who are [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed|paralyzed]], [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]], [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]], or otherwise unable to act don’t count, unless a feat says otherwise. Some abilities let allies use a teamwork feat they don’t have, such as the cavalier’s [[rangoric-srd/classes/Cavalier#^cavalier-tactician|tactician]] and the _[[rangoric-srd/spells/Coordinated Effort|coordinated effort]]_ spell. With [[rangoric-srd/feats/Pack Tactics|Pack Tactics]], an animal companion counts as having its master’s teamwork feats. ^teamwork-feats

##### Feat Name \[Type of Feat\]

**Prerequisite**: A minimum ability score, another feat or feats, a minimum base attack bonus, a minimum number of ranks in one or more skills, or a class level that a character must have in order to acquire this feat. This entry is absent if a feat has no prerequisite. A feat may have more than one prerequisite.

**Benefit**: What the feat enables the character (“you” in the feat description) to do. If a character has the same feat more than once, its benefits do not stack unless indicated otherwise in the description. In general, having a feat twice is the same as having it once.

**Normal**: What a character who does not have this feat is limited to or restricted from doing. If not having the feat causes no particular drawback, this entry is absent.

**Special**: Additional facts about the feat that may be helpful when you decide whether to acquire the feat.
