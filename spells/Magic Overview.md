---
srd-type: "overview"
section: "Spells"
status: draft
pi-review: 2026-11-23
decks:
  - id: added-spellcasting-level # on a level that adds one to the spellcasting level of a class the character had before it: one row, of any class the character had a level in as of this level
    name: "Spellcasting"
    capacity:
      - tag: spellcasting
        value: 1
      - tag: spellcasting/*
        value: query-class-levels
        query-params:
          class: class-level/*
        as-of: levels
cards:
  - id: query-spellcasting-level # the spellcasting level in one class, passed as its `spellcasting/<class>` tag: a character holds one row for each
    name: "Spellcasting Level"
    tags: [query]
    params: [class]
    steps:
      - count-cards-by-tags: [$class]
  - id: query-caster-level
    name: "Caster Level"
    tags: [query]
    steps:
      - add: 0
  - id: query-caster-level-for # the best caster level among the classes whose rows carry `casting`
    name: "Caster Level For"
    tags: [query]
    params: [casting]
    steps:
      - add: 0
  - id: query-casts-spell-level # 1 when one of those classes can cast spells of `spell-level`, else 0
    name: "Casts Spell Level"
    tags: [query]
    params: [casting, spell-level]
    steps:
      - add: 0
  - id: query-casts-spells # 1 when one of those classes can cast any of its spells (its 0-level or its 1st-level)
    name: "Casts Spells"
    tags: [query]
    params: [casting]
    steps:
      - add-query: query-casts-spell-level
        query-params:
          casting: $casting
          spell-level: 0
      - add-query: query-casts-spell-level
        query-params:
          casting: $casting
          spell-level: 1
      - at-most: 1
  - id: query-on-spell-list # 1 when the spell it is asked about is on the spell list of one of those classes, at any level, else 0
    name: "On Spell List"
    tags: [query]
    params: [casting]
    steps:
      - add: 0
  - id: query-casts-as # 1 when the character's rows of `class` carry `casting`
    name: "Casts As"
    tags: [query]
    params: [class, casting]
    steps:
      - count-cards-by-tags: [$class, $casting]
      - at-most: 1
  - id: query-cast-is-purely-mental # 1 when a cast of `class` is done in the mind alone: the class casts psychic spells (Psychic Components)
    name: "Cast Is Purely Mental"
    tags: [query]
    params: [class]
    steps:
      - count-cards-by-tags: [$class, spell-type/psychic]
      - at-most: 1
  - id: query-caster-level-to-spare-every-2 # the caster level a cast has, less the one whose row first lists the spell's level; below 0 it is too low (Lowered Caster Level). A new spell level at 1, 3, 5 and every 2 levels
    name: "Caster Level to Spare (Every 2 Levels)"
    tags: [query]
    params: [caster-level, spell-level]
    steps:
      - add: $spell-level
      - multiply: 2
      - subtract: 1
      - at-least: 1
      - multiply: -1
      - add: $caster-level
  - id: query-caster-level-to-spare-every-2-from-4 # the same for a new spell level at 1, 4, 6 and every 2 levels
    name: "Caster Level to Spare (Every 2 Levels from 4th)"
    tags: [query]
    params: [caster-level, spell-level]
    steps:
      - add: $spell-level
      - subtract: 1
      - at-least: 0
      - at-most: 1
      - add: $spell-level
      - add: $spell-level
      - subtract: 1
      - at-least: 1
      - multiply: -1
      - add: $caster-level
  - id: query-caster-level-to-spare-every-3 # the same for a new spell level at 1, 4, 7 and every 3 levels, by caster level: a paladin's 1 is her 4th-level row
    name: "Caster Level to Spare (Every 3 Levels)"
    tags: [query]
    params: [caster-level, spell-level]
    steps:
      - add: $spell-level
      - multiply: 3
      - subtract: 2
      - at-least: 1
      - multiply: -1
      - add: $caster-level
  - id: query-spells-known
    name: "Spells Known"
    tags: [query]
    params: [spells-known]
    steps:
      - add-value: $spells-known
        best-of: [base]
        sum-of: [untyped]
  - id: spell
    name: "Spell"
    tags: [spell, abstract]
    settable-values: takes # the pages it was written on, in a spellbook
    scalars:
      - id: prepared # 1 while a prepared copy is uncast; a cast that expends it spends it
        start: 1
---

## Magic Overview

A spell is a one-time magical effect. Spells come in three types: arcane (cast by bards, sorcerers, and wizards), divine (cast by clerics, druids, and experienced paladins and rangers), and psychic (cast by [[rangoric-srd/classes/Psychic (Class)|psychics]], [[rangoric-srd/classes/Mesmerist|mesmerists]], [[rangoric-srd/classes/Occultist|occultists]], [[rangoric-srd/classes/Medium (Class)|mediums]], and [[rangoric-srd/classes/Spiritualist (Class)|spiritualists]]; see [[rangoric-srd/spells/Magic Overview#Psychic Magic|Psychic Magic]], below). Some spellcasters select their spells from a limited list of spells known, while others have access to a wide variety of options. Most spellcasters prepare their spells in advance—whether from a spellbook or through devout prayers and meditation— while some cast spells spontaneously without preparation. Despite these different ways that characters use to learn or prepare their spells, when it comes to casting them, the spells are very much alike.

Cutting across the categories of arcane, divine, and psychic spells are the eight schools of magic. These schools represent the different ways that spells take effect.

### Casting Spells

Whether a spell is arcane, divine, or psychic, and whether a character prepares spells in advance or chooses them on the spot, casting a spell works the same way.

##### Choosing a Spell

First you must choose which spell to cast. If you’re a cleric, druid, experienced paladin, experienced ranger, or wizard, you select from among spells prepared earlier in the day and not yet cast (see Preparing Wizard Spells and Preparing Divine Spells). If you’re a bard or sorcerer, you can select any spell you know, provided you are capable of casting spells of that level or higher.

To cast a spell, you must be able to speak (if the spell has a verbal component), gesture (if it has a somatic component), and manipulate the material components or focus (if any). Additionally, you must concentrate to cast a spell.

If a spell has multiple versions, you choose which version to use when you cast it. You don’t have to prepare (or learn, in the case of a bard or sorcerer) a specific version of the spell.

Once you’ve cast a prepared spell, you can’t cast it again until you prepare it again. (If you’ve prepared multiple copies of a single spell, you can cast each copy once.) If you’re a bard or sorcerer, casting a spell counts against your daily limit for spells of that spell level, but you can cast the same spell again if you haven’t reached your limit.

##### Concentration

To cast a spell, you must concentrate. If something interrupts your concentration while you're casting, you must make a [[rangoric-srd/rules/Concentration (Check)|Concentration check]] or lose the spell, just as if you had cast it to no effect. The same goes for concentrating on or directing an active spell, and for using a spell-like ability.

##### Counterspells

It is possible to cast any spell as a counterspell. By doing so, you are using the spell’s energy to disrupt the casting of the same spell by another character. Counterspelling works even if the two spells are of different types (arcane, divine, or psychic).

**How Counterspells Work**: To use a counterspell, you must select an opponent as the target of the counterspell. You do this by choosing the ready action. In doing so, you elect to wait to complete your action until your opponent tries to cast a spell. (You may still move your speed, since ready is a standard action.)

If the target of your counterspell tries to cast a spell, make a [[rangoric-srd/skills/Mysticism|Mysticism]] check (DC 15 + the spell’s level). This check is a free action. If the check succeeds, you correctly identify the opponent’s spell and can attempt to counter it. If the check fails, you can’t do either of these things.

To complete the action, you must then cast the correct spell. As a general rule, a spell can only counter itself. If you are able to cast the same spell and you have it prepared (or have a slot of the appropriate level available), you cast it, altering it slightly to create a counterspell effect. If the target is within range, both spells automatically negate each other with no other results.

**Counterspelling Metamagic Spells**: Metamagic feats are not taken into account when determining whether a spell can be countered

**Specific Exceptions**: Some spells specifically counter each other, especially when they have diametrically opposed effects.

**Dispel Magic as a Counterspell**: You can use dispel magic to counterspell another spellcaster, and you don’t need to identify the spell he or she is casting. However, dispel magic doesn’t always work as a counterspell (see the spell description).

##### Spellcasting Level

Your spellcasting level in a class sets how many of its spells you can cast per day, how many you know (if the class limits that), and the highest level of spell you can cast: it is the level whose row you use on the class’s tables. It is equal to your class level in that class, plus one each time a level of another class gives you spells as if you had also gained a level in this one, as many prestige classes do. You have a spellcasting level even while its row gives no spells yet: a 3rd-level paladin’s is 3. A creature that casts spells as a 7th-level sorcerer has a sorcerer spellcasting level of 7, and any sorcerer levels it takes add to that. An alchemist’s or investigator’s extracts count as spells for this. A bonus or penalty to your caster level never changes it. ^spellcasting-level

##### Caster Level

A spell’s power often depends on its caster level, which for most spellcasting characters is equal to your spellcasting level in the class you’re using to cast the spell. A class whose caster level is lower says so: a paladin’s is 3 lower than her spellcasting level, so a 4th-level paladin has a spellcasting level of 4 and a caster level of 1. ^caster-level

Your caster level always includes every bonus and penalty that applies to it, temporary ones too, just as your Dexterity modifier always reflects your current Dexterity. One that applies only to certain spells counts only when you cast those spells.

You can cast a spell at a lower caster level than normal, but the caster level you choose must be high enough for you to cast the spell in question (see Lowered Caster Level, below), and all level-dependent features must be based on the same caster level.

In the event that a class feature, domain granted power, or other special ability provides an adjustment to your caster level, that adjustment applies not only to effects based on caster level (such as range, duration, and damage dealt) but also to your caster level check to overcome your target’s spell resistance and to the caster level used in dispel checks (both the dispel check and the DC of the check).

**Lowered Caster Level**: If your caster level is lower than the one your class alone gives at your spellcasting level, whether from a penalty or by your own choice, you may be unable to cast your highest-level spells. Find the row of your class’s table where the class first gives your current caster level: the 3rd-level row for a wizard at caster level 3, or the 4th-level row for a paladin at caster level 1. You can cast a spell only if that row lists a number of spells per day for the spell’s level, even 0. So a 5th-level wizard at caster level 3 can cast 2nd-level spells but no 3rd-level spells, and a 7th-level paladin at caster level 1, instead of her usual 4, can cast 1st-level spells but no 2nd-level ones. ^lowered-caster-level

If your class gives you 0-level spells, you can cast them at any caster level of 1 or higher. At caster level 0 or lower, you can’t cast any of the class’s spells, not even 0-level ones.

When you check whether you can cast a spell, count a bonus that applies only to certain spells if you’re casting one of them. Don’t count a penalty that applies only to certain spells: it makes those spells weaker, but never stops you from casting them, and never lowers their caster level below 1st.

You don’t lose any prepared spells or spell slots this way, and you can still use a higher-level slot for a lower-level spell: the wizard above can cast a 2nd-level spell from a 3rd-level slot. An alchemist’s or investigator’s extracts follow this rule too, when he drinks them rather than when he mixes them; an infused extract still works for anyone else who drinks it.

A caster level higher than the one your class alone gives makes your spells stronger, but never gives you more spells or higher-level ones. It can still make up for a penalty: a 6th-level sorcerer with three [[rangoric-srd/classes/Half-Dragon Paragon#^half-dragon-paragon-sorcerous-blood|half-dragon paragon]] levels has a caster level of 9, and one negative level lowers it to 8. That is still higher than the 6 her sorcerer spellcasting level gives, so she can cast all her spells.

##### Spell Failure

If you ever try to cast a spell in conditions where the characteristics of the spell cannot be made to conform, the casting fails and the spell is wasted.

Spells also fail if your concentration is broken and might fail if you’re wearing armor while casting a spell with somatic components.

##### The Spell’s Result

Once you know which creatures (or objects or areas) are affected, and whether the spell’s attacks against their defenses hit (if it makes any), you can apply whatever results a spell entails.

##### Special Spell Effects

Many special spell effects are handled according to the school of the spells in question Certain other special spell features are found across spell schools.

**Attacks**: Some spell descriptions refer to attacking. All offensive combat actions, even those that don’t damage opponents are considered attacks. Attempts to turn or command undead count as attacks, and attempts to channel energy count as attacks if they would harm any creatures in the area. All spells that attack a defense, that deal damage, or that otherwise harm or hamper subjects are attacks. Spells that summon monsters or other allies are not attacks because the spells themselves don’t harm anyone.

**Bonus Types**: Usually, a bonus has a type that indicates how the spell grants the bonus. The important aspect of bonus types is that two bonuses of the same type don’t generally stack. With the exception of dodge bonuses, most circumstance bonuses, and ancestry bonuses, only the better bonus works (see Combining Magical Effects, below). The same principle applies to penalties—a character taking two or more penalties of the same type applies only the worst one, although most penalties have no type and thus always stack.

**Bringing Back the Dead**: Several spells have the power to restore slain characters to life.

When a living creature dies, its soul departs its body, leaves the Material Plane, travels through the Astral Plane, and goes to abide on the plane where the creature’s deity resides. If the creature did not worship a deity, its soul departs to the plane corresponding to its alignment. Bringing someone back from the dead means retrieving his or her soul and returning it to his or her body.

_Negative Levels_: Any creature brought back to life usually gains one or more [[rangoric-srd/rules/Special Abilities and Conditions#^permanent-negative-levels|permanent negative levels]]. These levels apply a penalty to most rolls until removed through spells such as _[[rangoric-srd/spells/Restoration|restoration]]_. If the character was 1st level at the time of death, he or she takes 2 points of [[rangoric-srd/rules/Special Abilities and Conditions#^ability-drained|Constitution drain]] instead of gaining a negative level.

_Preventing Revivification_: Enemies can take steps to make it more difficult for a character to be returned from the dead. Keeping the body prevents others from using raise dead or resurrection to restore the slain character to life. Casting trap the soul prevents any sort of revivification unless the soul is first released.

_Revivification against One’s Will_: A soul cannot be returned to life if it does not wish to be. A soul knows the name, alignment, and patron deity (if any) of the character attempting to revive it and may refuse to return on that basis.

##### Combining Magical Effects

Spells or magical effects usually work as described, no matter how many other spells or magical effects happen to be operating in the same area or on the same recipient. Except in special cases, a spell does not affect the way another spell operates. Whenever a spell has a specific effect on other spells, the spell description explains that effect. Several other general rules apply when spells or magical effects operate in the same place:

**Stacking Effects**: Spells that provide bonuses or penalties on attack rolls, damage rolls, defenses, and other attributes usually do not stack with themselves.

More generally, two bonuses of the same type don’t stack even if they come from different spells (or from effects other than spells; see Bonus Types, above).

_Different Bonus Names_: The bonuses or penalties from two different spells stack if the modifiers are of different types.

A bonus that isn’t named stacks with any bonus, unless both come from the same source.

_Same Effect More than Once in Different Strengths_: In cases when two or more identical spells are operating in the same area or on the same target, but at different strengths, only the best one applies.

_Same Effect with Differing Results_: The same spell can sometimes produce varying effects if applied to the same recipient more than once. Usually the last spell in the series trumps the others. None of the previous spells are actually removed or dispelled, but their effects become irrelevant while the final spell in the series lasts.

_One Effect Makes Another Irrelevant_: Sometimes, one spell can render a later spell irrelevant. Both spells are still active, but one has rendered the other useless in some fashion.

_Multiple Mental Control Effects_: Sometimes magical effects that establish mental control render each other irrelevant, such as a spell that removes the subjects ability to act. Mental controls that don’t remove the recipient’s ability to act usually do not interfere with each other. If a creature is under the mental control of two or more creatures, it tends to obey each to the best of its ability, and to the extent of the control each effect allows. If the controlled creature receives conflicting orders simultaneously, the competing controllers must make opposed Charisma checks to determine which one the creature obeys.

**Spells with Opposite Effects**: Spells with opposite effects apply normally, with all bonuses, penalties, or changes accruing in the order that they apply. Some spells negate or counter each other. This is a special effect that is noted in a spell’s description.

**Instantaneous Effects**: Two or more spells with instantaneous durations work cumulatively when they affect the same target.

### Psychic Magic

Psychic magic is a third type of magic beside arcane and divine, drawn from the caster’s own being (her mind and desires, her life force, her spirit) rather than from arcane formulae or prayers to distant powers. A psychic spell works like any other spell, and metamagic feats and other rules that change spells or are triggered by them can usually be used with psychic spells too (but see Psychic Components, below). Psychic spellcasters aren’t affected by effects that target only arcane or divine spellcasters, and can’t use scrolls or other items, or feats, that only arcane or divine spellcasters can use. ^psychic-magic

A spell’s type goes by who casts it. Many spells are on both psychic and arcane or divine spell lists: such a spell is psychic when a psychic spellcaster casts it, and arcane or divine when an arcane or divine spellcaster does. Psychic spells are identified with [[rangoric-srd/skills/Mysticism|Mysticism]], as other spells are.

##### Psychic Components

Psychic spells never have verbal or somatic components, and have material components only when a cost is given for them. Casting a psychic spell is a purely mental action, so it can be cast even while the caster is [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]] or [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed|paralyzed]]. Focus components and XP costs work the same way for psychic spells as for other spells. When a spell calls for a material component with a cost, a psychic spellcaster can instead use any item that has significant meaning to her and is worth at least the component’s cost: a caster bringing her dead husband back with _[[rangoric-srd/spells/Raise Dead|raise dead]]_ could use her 5,000 gp wedding ring. ^psychic-components

In place of verbal and somatic components, psychic spells have components drawn from the caster’s inner being. When a psychic spellcaster casts a spell, its somatic component becomes an **emotion component** and its verbal component a **thought component**. An arcane or divine spellcaster casting the same spell uses its somatic and verbal components as normal.

**Emotion Component**: A particular emotional state the caster must call up and focus to release the spell. A spell with an emotion component can’t be cast while the caster is under a non-harmless effect with the emotion or fear descriptor, even one whose emotion matches the one the spell needs: providing an emotion component takes being in control of your own feelings and impulses. ^emotion-component

**Thought Component**: A mental construct the spell needs, such as picturing a wolf in vivid detail, down to the saliva dripping from its jaws, to take a wolf’s shape with _[[rangoric-srd/spells/Beast Shape I|beast shape]]_. Thought components make interruptions and distractions much harder to work through; see [[rangoric-srd/rules/Concentration (Check)|Concentration (Check)]]. ^thought-component

Spell-like abilities never need thought or emotion components, just as they never need verbal, somatic, or material ones. Thought and emotion components take the place of verbal and somatic components only as components, not for other rules about verbal and somatic components: [[rangoric-srd/feats/Silent Spell|Silent Spell]] can’t leave out a thought component, for example. The [[rangoric-srd/feats/Intuitive Spell|Intuitive Spell]] and [[rangoric-srd/feats/Logical Spell|Logical Spell]] feats do that for thought and emotion components respectively.

##### Undercasting

Some psychic spells can be undercast: the caster can cast the spell at the level she knows or as any lower-level version of it, using the spell slot for that version. An undercast spell is treated exactly like the lower-level version, including its effect, defense, and other variables. For example, a psychic spellcaster who adds _[[rangoric-srd/spells/Ego Whip III|ego whip III]]_ to her spells known can cast it as _[[rangoric-srd/spells/Ego Whip I|ego whip I]]_, _[[rangoric-srd/spells/Ego Whip II|II]]_, or _[[rangoric-srd/spells/Ego Whip III|III]]_. Cast as _ego whip I_, it is that spell in every way: it uses that spell’s text and attack bonus, and the spell slot of _ego whip I_’s level. ^undercasting

Whenever a spontaneous spellcaster adds a spell that can be undercast to his spells known, he can at once learn a new spell in place of each lower-level version of that spell he knows: he loses each earlier version and replaces it with another spell of the same level from his spell list.

### Spell Descriptions

The description of each spell is presented in a standard format. Each category of information is explained and defined below.

##### Name

The first line of every spell description gives the name by which the spell is generally known.

##### School (Subschool)

Beneath the spell name is a line giving the [[rangoric-srd/spells/Schools of Magic|school of magic]] (and the subschool, if appropriate) that the spell belongs to.

##### \[Descriptor\]

Appearing on the same line as the school and subschool, when applicable, is a descriptor that further categorizes the spell in some way. Some spells have more than one descriptor.

The descriptors are acid, air, chaotic, cold, cold iron, curse, darkness, death, disease, earth, electricity, emotion, evil, fear, fire, force, good, language-dependent, lawful, light, mind-affecting, pain, poison, shadow, sonic, and water. ^descriptors

Most of these descriptors have no game effect by themselves, but they govern how the spell interacts with other spells, with special abilities, with unusual creatures, with alignment, and so on.

A spell with the chaotic, evil, good or lawful descriptor also carries the matching tag (`chaotic`, `evil`, `good` or `lawful`), so a list can gather every spell of an alignment. ^alignment-descriptors

Every spell also carries a tag for its school (`school/conjuration`), one for each subschool (`subschool/creation`) and one for each of its other descriptors (`fire`, `mind-affecting`), so a list can gather every spell of a school, subschool or descriptor. Powers carry the same kind of tags for their discipline (`discipline/telepathy`), subdiscipline (the subschool's tag of the same name) and descriptors. ^spell-tags

A language-dependent spell uses intelligible language as a medium for communication. If the target cannot understand or cannot hear what the caster of a language-dependent spell says the spell fails.

A mind-affecting spell works only against creatures with an Intelligence score of 1 or higher.

A non-harmless effect with the emotion or fear descriptor keeps the creature it affects from providing [[rangoric-srd/spells/Magic Overview#^emotion-component|emotion components]] for psychic spells.

A cold iron spell uses cold-wrought iron as its manifested effect against target creatures. This material is especially dangerous to fey (see [[rangoric-srd/equipment/Special Materials#Special Weapons Materials|cold iron]]), so a cold iron spell is far more dangerous when used by or against fey creatures. Damage a cold iron spell deals is cold iron damage: it counts as cold iron for overcoming damage reduction (DR/cold iron) and for a creature's weakness to cold iron, as fey have (Wilson 2026-11-11). ^cold-iron-descriptor

##### Level

The next line of a spell description gives the spell’s level, a number between 0 and 9 that defines the spell’s relative power. This number is preceded by an abbreviation for the class whose members can cast the spell. The Level entry also indicates whether a spell is a domain spell and, if so, what its domain and its level as a domain spell are. A spell’s level affects its attack bonus against any defense it attacks.

Names of spellcasting classes are abbreviated as follows: alchemist Alc; antipaladin Apl; apothecary Apo; bard Brd; bloodrager Blr; cleric Clr; druid Drd; faerie hunter Fhn; fey prankster Fpk; hunter Hun; inquisitor Inq; magus Mag; medium Med; mesmerist Mes; mortal slayer Msl; occultist Occ; oracle Ora; paladin Pal; psychic Psy; ranger Rgr; shaman Sha; skald Skd; sorcerer Sor; spiritualist Spi; summoner Sum; totem mage Tot; witch Wit; wizard Wiz.

The domains a spell can be associated with include Air, Animal, Chaos, Death, Destruction, Earth, Evil, Fire, Good, Healing, Knowledge, Law, Luck, Magic, Plant, Protection, Strength, Sun, Travel, Trickery, War, and Water.

##### Components

A spell’s components are what you must do or possess to cast it. The Components entry in a spell description includes abbreviations that tell you what type of components it has. Specifics for material, focus, and XP components are given at the end of the descriptive text. Usually you don’t worry about components, but when you can’t use a component for some reason or when a material or focus component is expensive, then the components are important.

**Verbal (V)**: A verbal component is a spoken incantation. To provide a verbal component, you must be able to speak in a strong voice. A silence spell or a gag spoils the incantation (and thus the spell). A spellcaster who has been [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]] has a 20% chance to spoil any spell with a verbal component that he or she tries to cast.

**Somatic (S)**: A somatic component is a measured and precise movement of the hand. You must have at least one hand free to provide a somatic component.

**Material (M)**: A material component is one or more physical substances or objects that are annihilated by the spell energies in the casting process. Unless a cost is given for a material component, the cost is negligible. Don’t bother to keep track of material components with negligible cost. Assume you have all you need as long as you have your spell component pouch.

**Focus (F)**: A focus component is a prop of some sort. Unlike a material component, a focus is not consumed when the spell is cast and can be reused. As with material components, the cost for a focus is negligible unless a price is given. Assume that focus components of negligible cost are in your spell component pouch.

**Divine Focus**: A divine spellcaster presents a divine focus whenever they cast a divine spell, so a spell’s Components line doesn’t list it. A divine spellcaster is one who casts divine spells, as a class’s Spells feature (or a creature’s Spells entry) says. A divine focus is an item of spiritual significance. The divine focus for a cleric or a paladin is a holy symbol appropriate to the character’s faith. A divine spellcaster’s divine focus stands in for any material component or focus that has no listed cost, and for any the spell marks as arcane. ^divine-focus

**XP Cost (XP)**: Some powerful spells entail an experience point cost to you. No spell can restore the XP lost in this manner. You cannot spend so much XP that you lose a level, so you cannot cast the spell unless you have enough XP to spare. However, you may, on gaining enough XP to attain a new level, use those XP for casting a spell rather than keeping them and advancing a level. The XP are treated just like a material component—expended when you cast the spell, whether or not the casting succeeds. ^xp-cost

**Thought and Emotion**: A psychic spellcaster provides thought and emotion components in place of verbal and somatic ones; see [[rangoric-srd/spells/Magic Overview#^psychic-components|Psychic Components]].

##### Casting Time

Most spells have a casting time of 1 standard action. Others take 1 round or more, while a few require only a [[rangoric-srd/combat/Swift Action|swift action]].

A spell that takes 1 round to cast is a full action. It comes into effect just before the beginning of your turn in the round after you began casting the spell. You then act normally after the spell is completed.

A spell that takes 1 minute to cast comes into effect just before your turn 1 minute later (and for each of those 10 rounds, you are casting a spell as a full action, just as noted above for 1- round casting times). These actions must be consecutive and uninterrupted, or the spell automatically fails.

When you begin a spell that takes 1 round or longer to cast, you must continue the concentration from the current round to just before your turn in the next round (at least). If you lose concentration before the casting is complete, you lose the spell.

A spell with a casting time of 1 [[rangoric-srd/combat/Swift Action|swift action]] doesn’t count against your normal limit of one spell per round. However, you may cast such a spell only once per round. Casting a spell with a casting time of 1 swift action doesn’t provoke attacks of opportunity.

You make all pertinent decisions about a spell (range, target, area, effect, version, and so forth) when the spell comes into effect.

##### Range

A spell’s range indicates how far from you it can reach, as defined in the Range entry of the spell description. A spell’s range is the maximum distance from you that the spell’s effect can occur, as well as the maximum distance at which you can designate the spell’s point of origin. If any portion of the spell’s area would extend beyond this range, that area is wasted. Standard ranges include the following.

**Personal**: The spell affects only you.

**Touch**: You must touch a creature or object to affect it. A touch spell that deals damage can score a critical hit just as a weapon can. A touch spell threatens a critical hit on a natural roll of 20 and deals double damage on a successful critical hit. Some touch spells allow you to touch multiple targets. You can touch up to 6 willing targets as part of the casting, but all targets of the spell must be touched in the same round that you finish casting the spell. If the spell allows you to touch targets over multiple rounds, you can touch up to 6 creatures each round as a full action.

**Close**: The spell reaches as far as 25 feet away from you. The maximum range increases by 5 feet for every two full caster levels.

**Medium**: The spell reaches as far as 100 feet + 10 feet per caster level.

**Long**: The spell reaches as far as 400 feet + 40 feet per caster level.

**Unlimited**: The spell reaches anywhere on the same plane of existence.

**Range Expressed in Feet**: Some spells have no standard range category, just a range expressed in feet.

##### Aiming a Spell

You must make some choice about whom the spell is to affect or where the effect is to originate, depending on the type of spell. The next entry in a spell description defines the spell’s target (or targets), its effect, or its area, as appropriate.

**Target or Targets**: Some spells have a target or targets. You cast these spells on creatures or objects, as defined by the spell itself. You must be able to see or touch the target, and you must specifically choose that target. You do not have to select your target until you finish casting the spell.

If the target of a spell is yourself (the spell description has a line that reads Target: You), the spell does not attack your defenses, and spell resistance does not apply. The Defense and Spell Resistance lines are omitted from such spells.

Some spells restrict you to willing targets only. Declaring yourself as a willing target is something that can be done at any time (even if you’re [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] or it isn’t your turn). [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|Unconscious]] creatures are automatically considered willing, but a character who is conscious but immobile or [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] (such as one who is bound, [[rangoric-srd/rules/Special Abilities and Conditions#^cowering|cowering]], [[rangoric-srd/rules/conditions/Grappled (Condition)|grappling]], [[rangoric-srd/rules/Special Abilities and Conditions#^paralyzed|paralyzed]], [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]], or [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]]) is not automatically willing.

Some spells allow you to redirect the effect to new targets or areas after you cast the spell. Redirecting a spell is a move action that does not provoke attacks of opportunity.

**Effect**: Some spells create or summon things rather than affecting things that are already present. You must designate the location where these things are to appear, either by seeing it or defining it. Range determines how far away an effect can appear, but if the effect is mobile it can move regardless of the spell’s range.

_Ray_: Some effects are rays. You aim a ray as if using a ranged weapon, though typically you make a ranged touch attack rather than a normal ranged attack. As with a ranged weapon, you can fire into the dark or at an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] creature and hope you hit something. You don’t have to see the creature you’re trying to hit, as you do with a targeted spell. Intervening creatures and obstacles, however, can block your line of sight or provide cover for the creature you’re aiming at.

If a ray spell has a duration, it’s the duration of the effect that the ray causes, not the length of time the ray itself persists.

If a ray spell deals damage, you can score a critical hit just as if it were a weapon. A ray spell threatens a critical hit on a natural roll of 20 and deals double damage on a successful critical hit.

_Spread_: Some effects, notably clouds and fogs, spread out from a point of origin, which must be a grid intersection. The effect can extend around corners and into areas that you can’t see. Figure distance by actual distance traveled, taking into account turns the spell effect takes. When determining distance for spread effects, count around walls, not through them. As with movement, do not trace diagonals across corners. You must designate the point of origin for such an effect, but you need not have line of effect (see below) to all portions of the effect.

**Area**: Some spells affect an area. Sometimes a spell description specifies a specially defined area, but usually an area falls into one of the categories defined below.

Regardless of the shape of the area, you select the point where the spell originates, but otherwise you don’t control which creatures or objects the spell affects. The point of origin of a spell is always a grid intersection. When determining whether a given creature is within the area of a spell, count out the distance from the point of origin in squares just as you do when moving a character or when determining the range for a ranged attack. The only difference is that instead of counting from the center of one square to the center of the next, you count from intersection to intersection. You can count diagonally across a square, but remember that every second diagonal counts as 2 squares of distance. If the far edge of a square is within the spell’s area, anything within that square is within the spell’s area. If the spell’s area only touches the near edge of a square, however, anything within that square is unaffected by the spell.

_Burst, Emanation, or Spread_: Most spells that affect an area function as a burst, an emanation, or a spread. In each case, you select the spell’s point of origin and measure its effect from that point.

A burst spell affects whatever it catches in its area, even including creatures that you can’t see. It can’t affect creatures with total cover from its point of origin (in other words, its effects don’t extend around corners). The default shape for a burst effect is a sphere, but some burst spells are specifically described as cone-shaped. A burst’s area defines how far from the point of origin the spell’s effect extends.

An emanation spell functions like a burst spell, except that the effect continues to radiate from the point of origin for the duration of the spell. Most emanations are cones or spheres.

A spread spell spreads out like a burst but can turn corners. You select the point of origin, and the spell spreads out a given distance in all directions. Figure the area the spell effect fills by taking into account any turns the spell effect takes.

_Cone, Cylinder, Line, or Sphere_: Most spells that affect an area have a particular shape, such as a cone, cylinder, line, or sphere.

A cone-shaped spell shoots away from you in a quarter-circle in the direction you designate. It starts from any corner of your square and widens out as it goes. Most cones are either bursts or emanations (see above), and thus won’t go around corners.

When casting a cylinder-shaped spell, you select the spell’s point of origin. This point is the center of a horizontal circle, and the spell shoots down from the circle, filling a cylinder. A cylinder-shaped spell ignores any obstructions within its area.

A line-shaped spell shoots away from you in a line in the direction you designate. It starts from any corner of your square and extends to the limit of its range or until it strikes a barrier that blocks line of effect. A line-shaped spell affects all creatures in squares that the line passes through.

A sphere-shaped spell expands from its point of origin to fill a spherical area. Spheres may be bursts, emanations, or spreads.

_Creatures_: A spell with this kind of area affects creatures directly (like a targeted spell), but it affects all creatures in an area of some kind rather than individual creatures you select. The area might be a spherical burst, a cone-shaped burst, or some other shape.

Many spells affect “living creatures,” which means all creatures other than constructs and undead. Creatures in the spell’s area that are not of the appropriate type do not count against the creatures affected.

_Objects_: A spell with this kind of area affects objects within an area you select (as Creatures, but affecting objects instead).

_Other_: A spell can have a unique area, as defined in its description.

_(S) Shapeable_: If an Area or Effect entry ends with “(S),” you can shape the spell. A shaped effect or area can have no dimension smaller than 10 feet. Many effects or areas are given as cubes to make it easy to model irregular shapes. Three-dimensional volumes are most often needed to define aerial or underwater effects and areas.

**Line of Effect**: A line of effect is a straight, unblocked path that indicates what a spell can affect. A line of effect is canceled by a solid barrier. It’s like line of sight for ranged weapons, except that it’s not blocked by fog, darkness, and other factors that limit normal sight.

You must have a clear line of effect to any target that you cast a spell on or to any space in which you wish to create an effect. You must have a clear line of effect to the point of origin of any spell you cast. A burst, cone, cylinder, or emanation spell affects only an area, creatures, or objects to which it has line of effect from its origin (a spherical burst’s center point, a cone-shaped burst’s starting point, a cylinder’s circle, or an emanation’s point of origin).

An otherwise solid barrier with a hole of at least 1 square foot through it does not block a spell’s line of effect. Such an opening means that the 5-foot length of wall containing the hole is no longer considered a barrier for purposes of a spell’s line of effect.

##### Duration

A spell’s Duration entry tells you how long the magical energy of the spell lasts.

**Timed Durations**: Many durations are measured in rounds, minutes, hours, or some other increment. When the time is up, the magic goes away and the spell ends. If a spell’s duration is variable the duration is rolled secretly (the caster doesn’t know how long the spell will last).

**Dividing the Duration (Communal Spells)**: Some spells, most of them named communal, let you divide their duration among several targets, each of which is a subject of the spell. Divide it as evenly as you can, in the increment the spell names: unless the spell says otherwise, no target can get less than one increment, and what is left over goes to one of the targets or is lost. For example, a 5th-level caster whose communal spell lasts 10 minutes per level has 50 minutes to divide; with four targets, each gets 10 minutes, and the last 10 minutes go to one of the four or are wasted. An alchemist's communal extract reaches other creatures only if it is infused ([[rangoric-srd/class-options/discoveries/Infusion (Discovery)|infusion]]). ^communal-spells

**Instantaneous**: The spell energy comes and goes the instant the spell is cast, though the consequences might be long-lasting.

**Permanent**: The energy remains as long as the effect does. This means the spell is vulnerable to dispel magic.

**Concentration**: The spell lasts as long as you concentrate on it. Concentrating to maintain a spell is a standard action that does not provoke attacks of opportunity. Anything that could break your concentration when casting a spell can also break your concentration while you’re maintaining one, causing the spell to end. You can’t cast a spell while concentrating on another one. Sometimes a spell lasts for a short time after you cease concentrating.

**Subjects, Effects, and Areas**: If the spell affects creatures directly the result travels with the subjects for the spell’s duration. If the spell creates an effect, the effect lasts for the duration. The effect might move or remain still. Such an effect can be destroyed prior to when its duration ends. If the spell affects an area then the spell stays with that area for its duration. Creatures become subject to the spell when they enter the area and are no longer subject to it when they leave.

**Touch Spells and Holding the Charge**: In most cases, if you don’t discharge a touch spell on the round you cast it, you can hold the charge (postpone the discharge of the spell) indefinitely. You can make touch attacks round after round. If you cast another spell, the touch spell dissipates.

Some touch spells allow you to touch multiple targets as part of the spell. You can’t hold the charge of such a spell; you must touch all targets of the spell in the same round that you finish casting the spell.

**Discharge**: Occasionally a spells lasts for a set duration or until triggered or discharged.

**(D) Dismissible**: If the Duration line ends with “(D),” you can dismiss the spell at will. You must be within range of the spell’s effect and must speak words of dismissal, which are usually a modified form of the spell’s verbal component. If the spell has no verbal component, you can dismiss the effect with a gesture. Dismissing a spell is a standard action that does not provoke attacks of opportunity. A spell that depends on concentration is dismissible by its very nature, and dismissing it does not take an action, since all you have to do to end the spell is to stop concentrating on your turn.

##### Defense

Usually a harmful spell attacks one of a target’s defenses, and a miss avoids some or all of the effect ([[rangoric-srd/rules/Saving Throws|Saving Throws]]). The Defense entry in a spell description defines which defense the spell attacks and describes what happens when it misses.

**The defense alone** (such as “Will”): The spell has no effect on a subject it misses.

**Partial**: The spell causes an effect on its subject. If it misses, some lesser effect occurs.

**Half**: The spell deals damage, and if it misses, the damage taken is halved (round down).

**None**: The spell attacks no defense.

**Disbelief**: If the spell misses, the subject can ignore the effect.

**(object)**: The spell can be cast on objects, which have defenses against it only if they are magical or if they are attended (held, worn, grasped, or the like) by a creature resisting the spell, in which case the object uses the creature’s defense unless its own defense is greater. (This notation does not mean that a spell can be cast only on objects. Some spells of this sort can be cast on creatures or objects.) A magic item’s defenses are each equal to 12 + one-half the item’s caster level.

**(harmless)**: The spell is usually beneficial, not harmful, but a targeted creature can defend against it if it desires.

**Spell Attack Bonus**: Your spell’s attack bonus against a defense is the level of the spell + your bonus for the relevant ability (Intelligence for a wizard, Charisma for a sorcerer, bard, or paladin, or Wisdom for a cleric, druid, or ranger). A spell’s level can vary depending on your class. Always use the spell level applicable to your class.

**Defending against a Spell**: A creature that a spell with no obvious physical effects misses feels a hostile force or a tingle, but cannot deduce the exact nature of the attack. Likewise, if your targeted spell misses a creature you sense that the spell has failed. You do not sense when effect and area spells miss creatures.

**Voluntarily Lowering a Defense**: A creature can voluntarily lower a defense and willingly accept a spell’s result. Even a character with a special resistance to magic can suppress this quality.

**Items Surviving after a Saving Throw**: Unless the descriptive text for the spell specifies otherwise, all items carried or worn by a creature are assumed to survive a magical attack. If the attack beats the creature’s defense by 10 or more, however, an exposed item is harmed (if the attack can harm objects). Refer to Table: Items Affected by Magical Attacks. Determine which four objects carried or worn by the creature are most likely to be affected and roll randomly among them. The attack is then rolled against the randomly determined item’s defense, and if it hits, the item takes whatever damage the attack deals.

If an item is not carried or worn and is not magical, it has no defense against the attack. It simply is dealt the appropriate damage.

**Table: Items Affected by Magical Attacks**

| Order (1) | Item                                               |
| --------- | -------------------------------------------------- |
| 1st       | Shield                                             |
| 2nd       | Armor                                              |
| 3rd       | Magic helmet, hat, or headband                     |
| 4th       | Item in hand (including weapon, wand, or the like) |
| 5th       | Magic cloak                                        |
| 6th       | Stowed or sheathed weapon                          |
| 7th       | Magic bracers                                      |
| 8th       | Magic clothing                                     |
| 9th       | Magic jewelry (including rings)                    |
| 10th      | Anything else                                      |

1 _In order of most likely to least likely to be affected._

##### Spell Resistance

Spell resistance is a special defensive ability. If your spell is being resisted by a creature with spell resistance, you must make a caster level check (1d20 + caster level) at least equal to the creature’s spell resistance for the spell to affect that creature. The defender’s spell resistance is like an Armor Class against magical attacks. Include any adjustments to your caster level to this caster level check.

The Spell Resistance entry and the descriptive text of a spell description tell you whether spell resistance protects creatures from the spell. In many cases, spell resistance applies only when a resistant creature is targeted by the spell, not when a resistant creature encounters a spell that is already in place.

The terms “object” and “harmless” mean the same thing for spell resistance as they do for defenses. A creature with spell resistance must voluntarily lower the resistance (a standard action) in order to be affected by a spell noted as harmless. In such a case, you do not need to make the caster level check described above.

##### Descriptive Text

This portion of a spell description details what the spell does and how it works. If one of the previous entries in the description included “see text,” this is where the explanation is found.

For advice on designing a new spell, see [[rangoric-srd/design-notes/Designing Spells|Designing Spells]].
