---
srd-type: "overview"
section: "Equipment"
status: draft
pi-review: 2026-11-10
cards:
  - id: weapon-proficiency-close
    name: "Weapon Proficiency (Close)"
    tags: [proficiency]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: [weapon-group/close]
  - id: query-weapon-size-larger
    name: "Wielder Larger than Weapon"
    tags: [query]
    steps:
      - count-subject-tags: fitted-to-wearer # no wearer is the wrong size for it, whatever size its dice are read at
      - multiply: -8 # as many steps as there are from fine to colossal
      - add-query: query-size-steps
      - subtract-subject: size
      - at-least: 0
  - id: query-weapon-size-smaller
    name: "Wielder Smaller than Weapon"
    tags: [query]
    steps:
      - count-subject-tags: fitted-to-wearer
      - multiply: -8
      - add-subject: size
      - subtract-query: query-size-steps
      - at-least: 0
  - id: query-weapon-size-penalty
    name: "Inappropriately Sized Weapon"
    tags: [query]
    steps:
      - add-query: query-weapon-size-larger
      - add-query: query-weapon-size-smaller
      - multiply: -2
      - add-value: Inappropriately Sized Weapon
        sum-of: [size-reduction]
      - at-most: 0
  - id: query-weapon-made-for-wielder
    name: "Made for the Wielder's Size"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-size-larger
      - subtract-query: query-weapon-size-smaller
      - at-least: 0
  - id: query-weapon-is-firearm
    name: "Firearm"
    tags: [query]
    steps:
      - count-subject-tags: weapon-group/firearms
  - id: query-weapon-effort-shifts
    name: "Effort Shifts with Size"
    tags: [query]
    steps:
      - count-subject-tags: light-weapon
      - count-subject-tags: one-handed
      - count-subject-tags: two-handed
      - at-most: 1
      - subtract-query: query-weapon-is-firearm
      - at-least: 0
  - id: query-weapon-effort
    name: "Effort for the Wielder"
    tags: [query]
    steps:
      - count-subject-tags: one-handed
      - count-subject-tags: two-handed
      - count-subject-tags: two-handed
      - subtract-query: query-weapon-size-larger
      - add-query: query-weapon-size-smaller
  - id: query-weapon-not-too-light
    name: "Not Too Light for the Wielder"
    tags: [query]
    steps:
      - add-query: query-weapon-effort
      - add: 1
      - at-least: 0
      - at-most: 1
  - id: query-weapon-not-too-heavy
    name: "Not Too Heavy for the Wielder"
    tags: [query]
    steps:
      - add: 3
      - subtract-query: query-weapon-effort
      - at-least: 0
      - at-most: 1
  - id: query-weapon-effort-hands
    name: "Hands for the Effort"
    tags: [query]
    steps:
      - add-query: query-weapon-effort
      - at-least: 1
      - at-most: 2
      - subtract-query: query-weapon-shield-brace # Shield Brace: a two-handed pole arm or spear in one hand
      - multiply-query: query-weapon-not-too-light
      - multiply-query: query-weapon-not-too-heavy
  - id: query-weapon-hands-unshifted
    name: "Hands Held (Effort Doesn't Shift)"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-effort-shifts
      - multiply-subject: uses
  - id: query-weapon-hands
    name: "Hands to Wield"
    tags: [query]
    steps:
      - add-query: query-weapon-effort-hands
      - multiply-query: query-weapon-effort-shifts
      - add-query: query-weapon-hands-unshifted
      - multiply-query: query-weapon-not-barred
  - id: query-weapon-not-barred # 0 while something bars this attack (a prone wielder's bow)
    name: "Attack Not Barred"
    tags: [query]
    steps:
      - add-value: Attack Barred
        best-of: [base]
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: glove-hand-weapon # in a worn glove weapon's Hand deck while that hand wields a weapon: the glove is no second weapon; which hand that is, the wearer says
    name: "Hand Wields a Weapon"
    tags: [hand-full]
    on: Claw Kept # a blow with the glove costs no claw: the full hand has none
    type: base
    magnitude: 1
    for: self
    conditional-when-query: query-hands-full
  - id: glove-hand-holds # in a worn glove weapon's Hand deck while that hand holds something it doesn't wield: a wand, or a weapon in a hand that wears brass knuckles or a knuckle axe
    base: glove-hand-weapon
    name: "Hand Holds, Doesn't Wield"
  - id: glove-hand-shield # in a worn glove weapon's Hand deck while its arm bears a shield whose hand can't use weapons
    name: "Shield Arm"
    tags: [hand-full]
    on: Attack Barred
    type: base
    magnitude: 1
    for: self
    conditional-when-query: query-shield-hands
  - id: query-shield-hands # hands that can't use a weapon for the shield on the arm: a light, heavy or tower one's, not a buckler's
    name: "Shield Hands"
    tags: [query]
    steps:
      - count-uses-by-tags: [shield, held]
      - count-cards-by-tags: [shield, arms]
      - subtract-query: query-shield-hand-holds-firearm
      - at-least: 0
  - id: query-weapon-hands-taken # hands that wield a held weapon or bear such a shield; a wand's or a potion's isn't one, nor one that only holds a weapon
    name: "Weapon Hands Taken"
    tags: [query]
    steps:
      - count-cards-by-template: glove-hand-holds
      - multiply: -1
      - count-uses-by-tags: [weapon, held]
      - at-least: 0
      - multiply-query: query-knuckles-leave-a-hand # equipment/weapons/Brass Knuckles
      - add-query: query-shield-hands
  - id: query-glove-weapons # worn glove weapons that can strike while their hand is full: all but claw blades and cat gloves
    name: "Glove Weapons"
    tags: [query]
    steps:
      - count-cards-by-template: claw-blades
      - count-cards-by-template: cat-glove
      - multiply: -1
      - count-cards-by-tags: worn-on-hand
  - id: query-worn-weapons-free # weapons worn on a hand that wields nothing else, each the weapon in that hand; its callers ask only whether there is one
    name: "Worn Weapons on a Free Hand"
    tags: [query]
    steps:
      - count-cards-by-template: glove-hand-weapon
      - count-cards-by-template: glove-hand-shield
      - multiply: -1
      - add-query: query-weapon-hands-taken
      - at-least: 0
      - add-query: query-glove-weapons
      - add-query: query-claw-blades-free # equipment/weapons/Claw Blades
      - add-query: query-cat-gloves-free # equipment/weapons/Cat Glove
      - at-most: 2
      - subtract-query: query-weapon-hands-taken
      - at-least: 0
  - id: glove-struck # until her turn ends: a glove weapon struck on a hand with a claw, which has no claw attack this turn
    name: "Struck with a Glove"
    tags: [buff, unique]
    on: Attack Barred
    type: base
    magnitude: 1
    for-query: query-weapon-claw-hand-used
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: glove-struck-off-hand # the same for an off-hand attack, made with the glove on the other hand
    base: glove-struck
    name: "Struck with an Off-Hand Glove"
  - id: claw-struck # until her turn ends, one for each claw or pincers she attacked with: with no hand unused, neither a glove nor another claw can strike, such as the claws a shifter extends after using her own
    name: "Struck with a Claw"
    tags: [buff]
    effects:
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-glove-hand-used
      - on: Attack Barred
        type: base
        magnitude: 1
        for-query: query-weapon-claw-hand-used
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: claw-blades-struck # until her turn ends: she attacked with claw blades, whose attack is a claw's
    name: "Struck with Claw Blades"
    tags: [buff, unique]
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: query-claw-attacked # over 0 once she has attacked with a claw or claw blades this turn: no claw can be turned into another attack
    name: "Attacked with a Claw"
    tags: [query]
    steps:
      - count-cards-by-template: claw-struck
      - count-cards-by-template: claw-blades-struck
  - id: query-weapon-costs-claw # 1 for an attack on her turn with a glove weapon whose hand could claw instead
    name: "Costs a Claw"
    tags: [query]
    steps:
      - count-subject-tags: worn-on-hand
      - subtract-value: Claw Kept # claw blades, or a glove whose hand is full
        best-of: [base]
      - subtract-query: query-weapon-has-tag
        query-params:
          tag: attack-of-opportunity
      - at-least: 0
      - multiply-query: query-hand-natural-weapons
      - at-most: 1
  - id: query-weapon-made-with-claw-hand # 1 for a natural attack on her turn made with a hand: a claw or pincers
    name: "Natural Attack of a Hand"
    tags: [query]
    steps:
      - count-subject-tags: natural-weapon/claw
      - count-subject-tags: natural-weapon/pincers
      - at-most: 1
      - multiply-query: query-weapon-natural-attack-on-turn
  - id: query-hand-natural-weapons # claws and pincers, the natural weapons made with a hand
    name: "Natural Weapons of the Hands"
    tags: [query]
    steps:
      - count-cards-by-tags: natural-weapon/claw
      - count-cards-by-tags: natural-weapon/pincers
  - id: query-claw-hands-unused # hands that could still claw this turn: two, or as many as she has claws, less the ones that are full or wear claw blades and the ones that have clawed or struck with a glove; a claw turned into another attack costs none, since a glove may be on its hand
    name: "Claw Hands Unused"
    tags: [query]
    steps:
      - add-query: query-hand-natural-weapons
      - at-least: 2
      - subtract-query: query-hands-full-or-bladed # equipment/weapons/Claw Blades
      - add-query: query-pincers-under-blades
      - subtract-query: query-claw-hands-struck
  - id: query-pincers-under-blades # 1 while her pincers are the claw under a set of claw blades: that hand can still strike
    name: "Pincers under Claw Blades"
    tags: [query]
    steps:
      - count-cards-by-template: claw-blades-hand-full
      - subtract-query: query-hands-full
      - at-least: 0
      - at-most: 1
      - multiply-query: query-card-by-id
        query-params:
          id: shifter-pincers
  - id: query-claw-hands-struck # hands that have clawed or struck with a glove this turn
    name: "Claw Hands Struck With"
    tags: [query]
    steps:
      - count-cards-by-template: claw-struck
      - count-cards-by-template: glove-struck
      - count-cards-by-template: glove-struck-off-hand
  - id: query-weapon-own-glove-struck # 1 for a glove whose own hand has struck: the off-hand one's mark for an off-hand attack, else the other mark
    name: "Glove's Hand Has Struck"
    tags: [query]
    steps:
      - count-cards-by-template: glove-struck
      - multiply: -1
      - count-cards-by-template: glove-struck-off-hand
      - multiply-query: query-weapon-off-hand
      - count-cards-by-template: glove-struck
  - id: query-weapon-claw-hand-used # 1 for a claw when no hand is unused
    name: "Claw's Hand Used"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-claw-hands-unused
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-made-with-claw-hand
  - id: query-weapon-glove-hand-used # 1 for a glove when no hand is unused, unless its own hand is one that struck with it
    name: "Glove's Hand Used"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-claw-hands-unused
      - subtract-query: query-weapon-own-glove-struck
      - at-least: 0
      - multiply-query: query-weapon-costs-claw
  - id: query-weapon-held-two-handed # 1 while the attack's weapon is held in two hands
    name: "Held in Two Hands"
    tags: [query]
    steps:
      - add-subject: uses
      - subtract: 1
      - at-least: 0
      - at-most: 1
  - id: query-weapon-thrown-away # 1 for a throw that lets go of the weapon: a ranged attack tagged thrown, but not one whose weapon comes back to the hand
    name: "Thrown Away"
    tags: [query]
    steps:
      - count-subject-tags: returns-to-hand
      - multiply: -1
      - count-subject-tags: [ranged, thrown]
      - at-least: 0
  - id: query-weapon-thrown-used-up # 1 for a throw that uses up its weapon, hit or miss (a jolting dart; one shuriken of the stack)
    name: "Thrown and Used Up"
    tags: [query]
    steps:
      - count-subject-tags: [ranged, thrown, destroyed-when-thrown]
  - id: query-weapon-thrown-destroyed-on-hit # 1 for a throw whose weapon is destroyed when it hits (a pilum); a miss lands as any throw does
    name: "Thrown and Destroyed on a Hit"
    tags: [query]
    steps:
      - count-subject-tags: [ranged, thrown, destroyed-on-hit]
  - id: query-weapon-thrown-sticks-on-critical # 1 for a throw whose weapon sticks in the foe on a critical hit and doesn't come back (a rang blade)
    name: "Thrown and Stuck on a Critical"
    tags: [query]
    steps:
      - count-subject-tags: [ranged, thrown, sticks-on-critical]
  - id: query-weapon-spiked # 1 while the attack's shield or armor has spikes
    name: "Spiked"
    tags: [query]
    steps:
      - add-subject: spiked
      - at-least: 0
      - at-most: 1
  - id: query-weapon-unspiked
    name: "Not Spiked"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-spiked
  - id: query-weapon-light-or-one-handed
    name: "Light or One-Handed for the Wielder"
    tags: [query]
    steps:
      - add: 2
      - subtract-query: query-weapon-effort
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-not-too-light
      - multiply-query: query-weapon-effort-shifts
  - id: query-weapon-light # 1 for a weapon light for its wielder; 0 for one with no effort tag
    name: "Light for the Wielder"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-effort
      - at-least: 0
      - at-most: 1
      - multiply-query: query-weapon-effort-shifts
  - id: query-weapon-larger-two-handed
    name: "Larger Wielder, Two Hands"
    tags: [query]
    steps:
      - add-query: query-weapon-size-larger
      - at-most: 1
      - multiply-subject: uses
      - subtract: 1
      - at-least: 0
  - id: query-weapon-larger-one-handed
    name: "Larger Wielder, One Hand"
    tags: [query]
    steps:
      - add: 2
      - subtract-subject: uses
      - at-least: 0
      - multiply-query: query-weapon-size-larger
      - at-most: 1
---

## Equipment

### Weapons

##### Weapon Categories

Weapons are grouped into several interlocking sets of categories. These categories pertain to what training is needed to become proficient in a weapon’s use (simple, martial, or exotic), the weapon’s usefulness either in close combat (melee) or at a distance (ranged, which includes both thrown and projectile weapons), its relative encumbrance (light, one-handed, or two-handed), and its size (Small, Medium, or Large).

**Simple, Martial, and Exotic Weapons**: Characters of most classes are proficient with all simple weapons; each class says which weapons it is proficient with. Characters of some classes are proficient with all simple and all martial weapons. Characters of other classes are proficient with an assortment of mainly simple weapons and possibly also some martial or even exotic weapons. A character who uses a weapon with which he or she is not proficient takes a –4 penalty on attack rolls.

**Melee and Ranged Weapons**: Melee weapons are used for making melee attacks, though some of them can be thrown as well. Ranged weapons are thrown weapons or projectile weapons that are not effective in melee.

_Reach Weapons_: Glaives, guisarmes, horsechoppers, lances, longspears, ranseurs, spiked chains, and whips are reach weapons. A reach weapon is a melee weapon that allows its wielder to strike at targets that aren’t adjacent to him or her. Most reach weapons double the wielder’s natural reach, meaning that a typical Small or Medium wielder of such a weapon can attack a creature 10 feet away, but not a creature in an adjacent square. A typical Large character wielding a reach weapon of the appropriate size can attack a creature 15 or 20 feet away, but not adjacent creatures or creatures up to 10 feet away.

_Double Weapons_: Dire flails, dwarven urgroshes, gnome hooked hammers, orc double axes, quarterstaffs, and two-bladed swords are double weapons. A character can fight with both ends of a double weapon as if fighting with two weapons, but he or she incurs all the normal attack penalties associated with two-weapon combat, just as though the character were wielding a one-handed weapon and a light weapon. The character can also choose to use a double weapon two-handed, attacking with only one end of it. A creature wielding a double weapon in one hand can’t use it as a double weapon—only one end of the weapon can be used in any given round.

_Thrown Weapons_: Daggers, clubs, shortspears, spears, darts, javelins, throwing axes, light hammers, tridents, shuriken, and nets are thrown weapons. The wielder applies his or her Strength modifier to damage dealt by thrown weapons (except for splash weapons). It is possible to throw a weapon that isn’t designed to be thrown (that is, a melee weapon that doesn’t have a numeric entry in the Range Increment column on Table: Weapons), but a character who does so takes a –4 penalty on the attack roll. Throwing a light or one-handed weapon is a standard action, while throwing a two-handed weapon is a full action. Regardless of the type of weapon, such an attack scores a threat only on a natural roll of 20 and deals double damage on a critical hit. Such a weapon has a range increment of 10 feet.

_Projectile Weapons_: Blowguns, light crossbows, slings, heavy crossbows, shortbows, composite shortbows, longbows, composite longbows, hand crossbows, and repeating crossbows are projectile weapons. Most projectile weapons require two hands to use (see specific weapon descriptions). A character gets no Strength bonus on damage rolls with a projectile weapon unless it’s a specially built composite shortbow, specially built composite longbow, or sling. If the character has a penalty for low Strength, apply it to damage rolls when he or she uses a bow or a sling.

_Ammunition_: Projectile weapons use ammunition: arrows (for bows), bolts (for crossbows), darts (for blowguns), or sling bullets (for slings). When using a bow, a character can draw ammunition as a free action; crossbows and slings require an action for reloading. Generally speaking, ammunition that hits its target is destroyed or rendered useless, while normal ammunition that misses has a 50% chance of being destroyed or lost.

Although they are thrown weapons, shuriken are treated as ammunition for the purposes of drawing them, crafting masterwork or otherwise special versions of them (see Masterwork Weapons), and what happens to them after they are thrown.

**Light, One-Handed, and Two-Handed Melee Weapons**: This designation is a measure of how much effort it takes to wield a weapon in combat. It indicates whether a melee weapon, when wielded by a character of the weapon’s size category, is considered a light weapon, a one-handed weapon, or a two-handed weapon.

_Light_: A light weapon is easier to use in one’s off hand than a one-handed weapon is, and it can be used while grappling. A light weapon is used in one hand. Add the wielder’s Strength bonus (if any) to damage rolls for melee attacks with a light weapon if it’s used in the primary hand, or one-half the wielder’s Strength bonus if it’s used in the off hand. Using two hands to wield a light weapon gives no advantage on damage; the Strength bonus applies as though the weapon were held in the wielder’s primary hand only.

An unarmed strike is always considered a light weapon.

_One-Handed_: A one-handed weapon can be used in either the primary hand or the off hand. Add the wielder’s Strength bonus to damage rolls for melee attacks with a one-handed weapon if it’s used in the primary hand, or 1/2 his or her Strength bonus if it’s used in the off hand. If a one-handed weapon is wielded with two hands during melee combat, add 1-1/2 times the character’s Strength bonus to damage rolls.

_Two-Handed_: Two hands are required to use a two-handed melee weapon effectively. Apply 1-1/2 times the character’s Strength bonus to damage rolls for melee attacks with such a weapon.

**Weapon Size**: Every weapon has a size category. This designation indicates the size of the creature for which the weapon was designed.

A weapon’s size category isn’t the same as its size as an object. Instead, a weapon’s size category is keyed to the size of the intended wielder. In general, a light weapon is an object two size categories smaller than the wielder, a one-handed weapon is an object one size category smaller than the wielder, and a two-handed weapon is an object of the same size category as the wielder.

_Inappropriately Sized Weapons_: A creature can’t make optimum use of a weapon that isn’t properly sized for it. A cumulative –2 penalty applies on attack rolls for each size category of difference between the size of its intended wielder and the size of its actual wielder. If the creature isn’t proficient with the weapon a –4 nonproficiency penalty also applies.

The measure of how much effort it takes to use a weapon (whether the weapon is designated as a light, one-handed, or two-handed weapon for a particular wielder) is altered by one step for each size category of difference between the wielder’s size and the size of the creature for which the weapon was designed. If a weapon’s designation would be changed to something other than light, one-handed, or two-handed by this alteration, the creature can’t wield the weapon at all.

**Improvised Weapons**: Sometimes objects not crafted to be weapons nonetheless see use in combat. Because such objects are not designed for this use, any creature that uses one in combat is considered to be nonproficient with it and takes a –4 penalty on attack rolls made with that object. To determine the size category and appropriate damage for an improvised weapon, compare its relative size and damage potential to the weapon list to find a reasonable match. An improvised weapon scores a threat on a natural roll of 20 and deals double damage on a critical hit. An improvised thrown weapon has a range increment of 10 feet. ^improvised-weapons

##### Weapon Groups

Some class features, such as the [[rangoric-srd/classes/Fighter#^fighter-weapon-training|fighter’s weapon training]], work with a group of weapons. The groups are defined as follows (GMs may add other weapons to these groups, or add entirely new groups). ^weapon-groups

%% generated: weapon groups %%

**Axes**: [[rangoric-srd/equipment/weapons/Axe-Hammer|axe-hammer]], [[rangoric-srd/equipment/weapons/Battering Axe|battering axe]], [[rangoric-srd/equipment/weapons/Battleaxe|battleaxe]], [[rangoric-srd/equipment/weapons/Bloodaxe|bloodaxe]], [[rangoric-srd/equipment/weapons/Chained Axe|chained axe]], [[rangoric-srd/equipment/weapons/Crushing Axe|crushing axe]], [[rangoric-srd/equipment/weapons/Double-Chained Axe|double-chained axe]], [[rangoric-srd/equipment/weapons/Double-Headed Axe|double-headed axe]], [[rangoric-srd/equipment/weapons/Dwarven Double Waraxe|dwarven double waraxe]], [[rangoric-srd/equipment/weapons/Dwarven Longaxe|dwarven longaxe]], [[rangoric-srd/equipment/weapons/Dwarven Waraxe|dwarven waraxe]], [[rangoric-srd/equipment/weapons/Elephant Axe|elephant axe]], [[rangoric-srd/equipment/weapons/Extended Rafter's Pick|extended rafter's pick]], [[rangoric-srd/equipment/weapons/Great Poleaxe|great poleaxe]], [[rangoric-srd/equipment/weapons/Greataxe|greataxe]], [[rangoric-srd/equipment/weapons/Handaxe|handaxe]], [[rangoric-srd/equipment/weapons/Heavy Cleaver|heavy cleaver]], [[rangoric-srd/equipment/weapons/Heavy Pick|heavy pick]], [[rangoric-srd/equipment/weapons/Hokk|hokk]], [[rangoric-srd/equipment/weapons/Hooked Axe|hooked axe]], [[rangoric-srd/equipment/weapons/Hooked Axe (Gladiator)|hooked axe (gladiator)]], [[rangoric-srd/equipment/weapons/Knuckle Axe|knuckle axe]], [[rangoric-srd/equipment/weapons/Light Pick|light pick]], [[rangoric-srd/equipment/weapons/Mattock|mattock]], [[rangoric-srd/equipment/weapons/Orc Double Axe|orc double axe]], [[rangoric-srd/equipment/weapons/Pata|pata]], [[rangoric-srd/equipment/weapons/Rafter's Pick|rafter's pick]], [[rangoric-srd/equipment/weapons/Throwing Axe|throwing axe]], and [[rangoric-srd/equipment/weapons/Widowmaker Axe|widowmaker axe]].

**Blades, Heavy**: [[rangoric-srd/equipment/weapons/Angel's Blade|angel's blade]], [[rangoric-srd/equipment/weapons/Basket-Hilted Backsword|basket-hilted backsword]], [[rangoric-srd/equipment/weapons/Bastard Sword|bastard sword]], [[rangoric-srd/equipment/weapons/Bladeharp|bladeharp]], [[rangoric-srd/equipment/weapons/Bladestaff|bladestaff]], [[rangoric-srd/equipment/weapons/Chainblade|chainblade]], [[rangoric-srd/equipment/weapons/Cicada Wing Sword|cicada wing sword]], [[rangoric-srd/equipment/weapons/Claymore|claymore]], [[rangoric-srd/equipment/weapons/Dadao|dadao]], [[rangoric-srd/equipment/weapons/Double Chicken Saber|double chicken saber]], [[rangoric-srd/equipment/weapons/Double Short Sword|double short sword]], [[rangoric-srd/equipment/weapons/Double Walking Stick Katana|double walking stick katana]], [[rangoric-srd/equipment/weapons/Double-Bladed Sword|double-bladed sword]], [[rangoric-srd/equipment/weapons/Duck Blade|duck blade]], [[rangoric-srd/equipment/weapons/Elven Curve Blade|elven curve blade]], [[rangoric-srd/equipment/weapons/Executioner's Sword|executioner's sword]], [[rangoric-srd/equipment/weapons/Falcata|falcata]], [[rangoric-srd/equipment/weapons/Falchion|falchion]], [[rangoric-srd/equipment/weapons/Fanged Blade|fanged blade]], [[rangoric-srd/equipment/weapons/Ghost Head Sword|ghost head sword]], [[rangoric-srd/equipment/weapons/Greatsword|greatsword]], [[rangoric-srd/equipment/weapons/Heaven and Earth, Sun and Moon Sword|heaven and earth, sun and moon sword]], [[rangoric-srd/equipment/weapons/Katana|katana]], [[rangoric-srd/equipment/weapons/Khopesh|khopesh]], [[rangoric-srd/equipment/weapons/Longsword|longsword]], [[rangoric-srd/equipment/weapons/Nine-Ring Broadsword|nine-ring broadsword]], [[rangoric-srd/equipment/weapons/Nodachi|nodachi]], [[rangoric-srd/equipment/weapons/Pole Sword|pole sword]], [[rangoric-srd/equipment/weapons/Rang Blade|rang blade]], [[rangoric-srd/equipment/weapons/Rhoka Sword|rhoka sword]], [[rangoric-srd/equipment/weapons/Ribbon Sword|ribbon sword]], [[rangoric-srd/equipment/weapons/Ring Blade|ring blade]], [[rangoric-srd/equipment/weapons/Rooster Blade|rooster blade]], [[rangoric-srd/equipment/weapons/Sawtooth Sabre|sawtooth sabre]], [[rangoric-srd/equipment/weapons/Schiavona|schiavona]], [[rangoric-srd/equipment/weapons/Scimitar|scimitar]], [[rangoric-srd/equipment/weapons/Scythe|scythe]], [[rangoric-srd/equipment/weapons/Seven-Branched Sword|seven-branched sword]], [[rangoric-srd/equipment/weapons/Shotel|shotel]], [[rangoric-srd/equipment/weapons/Straightsword|straightsword]], [[rangoric-srd/equipment/weapons/Temple Sword|temple sword]], [[rangoric-srd/equipment/weapons/Terbutje|terbutje]], [[rangoric-srd/equipment/weapons/Terbutje, Great|terbutje, great]], [[rangoric-srd/equipment/weapons/Tiger Hook Sword|tiger hook sword]], [[rangoric-srd/equipment/weapons/Two-Bladed Sword|two-bladed sword]], [[rangoric-srd/equipment/weapons/Unicorn Horn Sword|unicorn horn sword]], [[rangoric-srd/equipment/weapons/War Cleaver|war cleaver]], [[rangoric-srd/equipment/weapons/Water Parting Blade|water parting blade]], and [[rangoric-srd/equipment/weapons/Weighted Greatsword|weighted greatsword]].

**Blades, Light**: [[rangoric-srd/equipment/weapons/Bayonet|bayonet]], [[rangoric-srd/equipment/weapons/Beak Dagger|beak dagger]], [[rangoric-srd/equipment/weapons/Black Knife|black knife]], [[rangoric-srd/equipment/weapons/Bracerblade|bracerblade]], [[rangoric-srd/equipment/weapons/Bushknife|bushknife]], [[rangoric-srd/equipment/weapons/Butterfly Sword|butterfly sword]], [[rangoric-srd/equipment/weapons/Cinqueda|cinqueda]], [[rangoric-srd/equipment/weapons/Claw Blades|claw blades]], [[rangoric-srd/equipment/weapons/Dagger|dagger]], [[rangoric-srd/equipment/weapons/Deggar|deggar]], [[rangoric-srd/equipment/weapons/Dirk|dirk]], [[rangoric-srd/equipment/weapons/Dogslicer|dogslicer]], [[rangoric-srd/equipment/weapons/Duck Spade|duck spade]], [[rangoric-srd/equipment/weapons/Elven Long Knife|elven long knife]], [[rangoric-srd/equipment/weapons/Emei Piercer|emei piercer]], [[rangoric-srd/equipment/weapons/Fencing Saber|fencing saber]], [[rangoric-srd/equipment/weapons/Fixed Razor|fixed razor]], [[rangoric-srd/equipment/weapons/Gladius|gladius]], [[rangoric-srd/equipment/weapons/Gutblade|gutblade]], [[rangoric-srd/equipment/weapons/Hunga Munga|hunga munga]], [[rangoric-srd/equipment/weapons/Judge's Brush|judge's brush]], [[rangoric-srd/equipment/weapons/Kama|kama]], [[rangoric-srd/equipment/weapons/Kerambit|kerambit]], [[rangoric-srd/equipment/weapons/Kukri|kukri]], [[rangoric-srd/equipment/weapons/Leeching Dagger|leeching dagger]], [[rangoric-srd/equipment/weapons/Machete|machete]], [[rangoric-srd/equipment/weapons/Pata|pata]], [[rangoric-srd/equipment/weapons/Poisoned Hairpin|poisoned hairpin]], [[rangoric-srd/equipment/weapons/Quadrens|quadrens]], [[rangoric-srd/equipment/weapons/Rapier|rapier]], [[rangoric-srd/equipment/weapons/Ribbon Dagger|ribbon dagger]], [[rangoric-srd/equipment/weapons/Sea-Knife|sea-knife]], [[rangoric-srd/equipment/weapons/Short Sword|short sword]], [[rangoric-srd/equipment/weapons/Sica|sica]], [[rangoric-srd/equipment/weapons/Sickle|sickle]], [[rangoric-srd/equipment/weapons/Snake Ring|snake ring]], [[rangoric-srd/equipment/weapons/Starknife|starknife]], [[rangoric-srd/equipment/weapons/Stiletto|stiletto]], [[rangoric-srd/equipment/weapons/Sword Cane|sword cane]], [[rangoric-srd/equipment/weapons/Sword Gauntlet|sword gauntlet]], [[rangoric-srd/equipment/weapons/Swordbreaker Dagger|swordbreaker dagger]], [[rangoric-srd/equipment/weapons/Ta Mo Dagger|ta mo dagger]], [[rangoric-srd/equipment/weapons/Tailblade|tailblade]], [[rangoric-srd/equipment/weapons/Throwing Knife|throwing knife]], [[rangoric-srd/equipment/weapons/Triple-Bladed Dagger|triple-bladed dagger]], [[rangoric-srd/equipment/weapons/Wakizashi|wakizashi]], and [[rangoric-srd/equipment/weapons/Wind and Fire Wheel|wind and fire wheel]].

**Bows**: [[rangoric-srd/equipment/weapons/Composite Greatbow|composite greatbow]], [[rangoric-srd/equipment/weapons/Composite Longbow|composite longbow]], [[rangoric-srd/equipment/weapons/Composite Shortbow|composite shortbow]], [[rangoric-srd/equipment/weapons/Double Recurve Bow|double recurve bow]], [[rangoric-srd/equipment/weapons/Greatbow|greatbow]], [[rangoric-srd/equipment/weapons/Horse Archer's Composite Longbow|horse archer's composite longbow]], [[rangoric-srd/equipment/weapons/Horse Archer's Composite Shortbow|horse archer's composite shortbow]], [[rangoric-srd/equipment/weapons/Horse Archer's Longbow|horse archer's longbow]], [[rangoric-srd/equipment/weapons/Horse Archer's Shortbow|horse archer's shortbow]], [[rangoric-srd/equipment/weapons/Light War Bow|light war bow]], [[rangoric-srd/equipment/weapons/Longbow|longbow]], and [[rangoric-srd/equipment/weapons/Shortbow|shortbow]].

**Close**: [[rangoric-srd/equipment/weapons/Battle Gauntlet|battle gauntlet]], [[rangoric-srd/equipment/weapons/Bayonet|bayonet]], [[rangoric-srd/equipment/weapons/Bladed Buckler|bladed buckler]], [[rangoric-srd/equipment/weapons/Bracerblade|bracerblade]], [[rangoric-srd/equipment/weapons/Brass Knuckles|brass knuckles]], [[rangoric-srd/equipment/weapons/Buckler-Blade|buckler-blade]], [[rangoric-srd/equipment/weapons/Cat Glove|cat glove]], [[rangoric-srd/equipment/weapons/Cestus|cestus]], [[rangoric-srd/equipment/weapons/Claws of the Weasel|claws of the weasel]], [[rangoric-srd/equipment/weapons/Combat Hook|combat hook]], [[rangoric-srd/equipment/weapons/Dan Bong|dan bong]], [[rangoric-srd/equipment/weapons/Dwarven Boulder Helmet|dwarven boulder helmet]], [[rangoric-srd/equipment/weapons/Fighting Claw|fighting claw]], [[rangoric-srd/equipment/weapons/Fighting Fan|fighting fan]], [[rangoric-srd/equipment/weapons/Gaff|gaff]], [[rangoric-srd/equipment/weapons/Gauntlet|gauntlet]], [[rangoric-srd/equipment/weapons/Heavy Shield|heavy shield]], [[rangoric-srd/equipment/weapons/Heavy Spiked Shield|heavy spiked shield]], [[rangoric-srd/equipment/weapons/Iron Brush|iron brush]], [[rangoric-srd/equipment/weapons/Iron Comb|iron comb]], [[rangoric-srd/equipment/weapons/Light Shield|light shield]], [[rangoric-srd/equipment/weapons/Light Spiked Shield|light spiked shield]], [[rangoric-srd/equipment/weapons/Madu, Leather|madu, leather]], [[rangoric-srd/equipment/weapons/Madu, Steel|madu, steel]], [[rangoric-srd/equipment/weapons/Mere Club|mere club]], [[rangoric-srd/equipment/weapons/Punching Dagger|punching dagger]], [[rangoric-srd/equipment/weapons/Push Knife|push knife]], [[rangoric-srd/equipment/weapons/Sap|sap]], [[rangoric-srd/equipment/weapons/Scizore|scizore]], [[rangoric-srd/equipment/weapons/Spiked Armor|spiked armor]], [[rangoric-srd/equipment/weapons/Spiked Gauntlet|spiked gauntlet]], [[rangoric-srd/equipment/weapons/Sword Gauntlet|sword gauntlet]], [[rangoric-srd/equipment/weapons/Tekko-Kagi|tekko-kagi]], [[rangoric-srd/equipment/weapons/Tonfa|tonfa]], [[rangoric-srd/equipment/weapons/Unarmed Strike|unarmed strike]], [[rangoric-srd/equipment/weapons/Wire Garrote|wire garrote]], [[rangoric-srd/equipment/weapons/Wooden Stake|wooden stake]], and [[rangoric-srd/equipment/weapons/Wushu Dart|wushu dart]].

**Crossbows**: [[rangoric-srd/equipment/weapons/Double Crossbow|double crossbow]], [[rangoric-srd/equipment/weapons/Dual Crossbow|dual crossbow]], [[rangoric-srd/equipment/weapons/Flask Launcher|flask launcher]], [[rangoric-srd/equipment/weapons/Hand Crossbow|hand crossbow]], [[rangoric-srd/equipment/weapons/Harpoon|harpoon]], [[rangoric-srd/equipment/weapons/Heavy Crossbow|heavy crossbow]], [[rangoric-srd/equipment/weapons/Heavy Repeating Crossbow|heavy repeating crossbow]], [[rangoric-srd/equipment/weapons/Heavy Slaver's Crossbow|heavy slaver's crossbow]], [[rangoric-srd/equipment/weapons/Light Crossbow|light crossbow]], [[rangoric-srd/equipment/weapons/Light Repeating Crossbow|light repeating crossbow]], [[rangoric-srd/equipment/weapons/Light Slaver's Crossbow|light slaver's crossbow]], [[rangoric-srd/equipment/weapons/Repeating Hand Crossbow|repeating hand crossbow]], [[rangoric-srd/equipment/weapons/Triple-Threat Crossbow|triple-threat crossbow]], [[rangoric-srd/equipment/weapons/Tube Arrow Shooter|tube arrow shooter]], [[rangoric-srd/equipment/weapons/Underwater Heavy Crossbow|underwater heavy crossbow]], and [[rangoric-srd/equipment/weapons/Underwater Light Crossbow|underwater light crossbow]].

**Double**: [[rangoric-srd/equipment/weapons/Balled Chain|balled chain]], [[rangoric-srd/equipment/weapons/Bane Spear|bane spear]], [[rangoric-srd/equipment/weapons/Bladeharp|bladeharp]], [[rangoric-srd/equipment/weapons/Bo Staff|bo staff]], [[rangoric-srd/equipment/weapons/Chain Spear|chain spear]], [[rangoric-srd/equipment/weapons/Cicada Wing Sword|cicada wing sword]], [[rangoric-srd/equipment/weapons/Crushing Axe|crushing axe]], [[rangoric-srd/equipment/weapons/Dire Flail|dire flail]], [[rangoric-srd/equipment/weapons/Double Hammer|double hammer]], [[rangoric-srd/equipment/weapons/Double Mace|double mace]], [[rangoric-srd/equipment/weapons/Double Short Sword|double short sword]], [[rangoric-srd/equipment/weapons/Double Walking Stick Katana|double walking stick katana]], [[rangoric-srd/equipment/weapons/Double-Chained Kama|double-chained kama]], [[rangoric-srd/equipment/weapons/Dwarven Urgrosh|dwarven urgrosh]], [[rangoric-srd/equipment/weapons/Gnome Hooked Hammer|gnome hooked hammer]], [[rangoric-srd/equipment/weapons/Heaven and Earth, Sun and Moon Sword|heaven and earth, sun and moon sword]], [[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm|heaven lotus phoenix tail polearm]], [[rangoric-srd/equipment/weapons/Horse Hacking Polearm|horse hacking polearm]], [[rangoric-srd/equipment/weapons/Meteor Hammer|meteor hammer]], [[rangoric-srd/equipment/weapons/Monk's Spade|monk's spade]], [[rangoric-srd/equipment/weapons/Mother and Son Hammer|mother and son hammer]], [[rangoric-srd/equipment/weapons/Orc Double Axe|orc double axe]], [[rangoric-srd/equipment/weapons/Quarterstaff|quarterstaff]], [[rangoric-srd/equipment/weapons/Slave Catcher|slave catcher]], [[rangoric-srd/equipment/weapons/Spike Staff|spike staff]], [[rangoric-srd/equipment/weapons/Staff-Spear|staff-spear]], [[rangoric-srd/equipment/weapons/Taiaha|taiaha]], [[rangoric-srd/equipment/weapons/Telescopic Staff|telescopic staff]], and [[rangoric-srd/equipment/weapons/Two-Bladed Sword|two-bladed sword]].

**Firearms**: [[rangoric-srd/equipment/weapons/Axe Musket|axe musket]], [[rangoric-srd/equipment/weapons/Blunderbuss|blunderbuss]], [[rangoric-srd/equipment/weapons/Buckler Gun|buckler gun]], [[rangoric-srd/equipment/weapons/Coat Pistol|coat pistol]], [[rangoric-srd/equipment/weapons/Culverin|culverin]], [[rangoric-srd/equipment/weapons/Dagger Pistol|dagger pistol]], [[rangoric-srd/equipment/weapons/Double Hackbut|double hackbut]], [[rangoric-srd/equipment/weapons/Double-Barreled Musket|double-barreled musket]], [[rangoric-srd/equipment/weapons/Double-Barreled Pistol|double-barreled pistol]], [[rangoric-srd/equipment/weapons/Double-Barreled Shotgun|double-barreled shotgun]], [[rangoric-srd/equipment/weapons/Dragon Pistol|dragon pistol]], [[rangoric-srd/equipment/weapons/Fire Lance|fire lance]], [[rangoric-srd/equipment/weapons/Musket|musket]], [[rangoric-srd/equipment/weapons/Pepperbox|pepperbox]], [[rangoric-srd/equipment/weapons/Pepperbox Rifle|pepperbox rifle]], [[rangoric-srd/equipment/weapons/Pistol|pistol]], [[rangoric-srd/equipment/weapons/Revolver|revolver]], [[rangoric-srd/equipment/weapons/Rifle|rifle]], [[rangoric-srd/equipment/weapons/Shotgun|shotgun]], [[rangoric-srd/equipment/weapons/Sword Cane Pistol|sword cane pistol]], and [[rangoric-srd/equipment/weapons/Warhammer Musket|warhammer musket]].

**Flails**: [[rangoric-srd/equipment/weapons/Balled Chain|balled chain]], [[rangoric-srd/equipment/weapons/Chain Spear|chain spear]], [[rangoric-srd/equipment/weapons/Chained Axe|chained axe]], [[rangoric-srd/equipment/weapons/Chained Mace|chained mace]], [[rangoric-srd/equipment/weapons/Dire Flail|dire flail]], [[rangoric-srd/equipment/weapons/Double Flying Claw|double flying claw]], [[rangoric-srd/equipment/weapons/Double-Chained Axe|double-chained axe]], [[rangoric-srd/equipment/weapons/Double-Chained Kama|double-chained kama]], [[rangoric-srd/equipment/weapons/Dragon Head Chain|dragon head chain]], [[rangoric-srd/equipment/weapons/Flail|flail]], [[rangoric-srd/equipment/weapons/Flindbar|flindbar]], [[rangoric-srd/equipment/weapons/Flying Blade|flying blade]], [[rangoric-srd/equipment/weapons/Flying Weight|flying weight]], [[rangoric-srd/equipment/weapons/Four-Section Sickle|four-section sickle]], [[rangoric-srd/equipment/weapons/Heavy Flail|heavy flail]], [[rangoric-srd/equipment/weapons/Hook Flail|hook flail]], [[rangoric-srd/equipment/weapons/Kusarigama|kusarigama]], [[rangoric-srd/equipment/weapons/Kyoketsu Shoge|kyoketsu shoge]], [[rangoric-srd/equipment/weapons/Ladies' Chain|ladies' chain]], [[rangoric-srd/equipment/weapons/Manticore Tail Whip|manticore tail whip]], [[rangoric-srd/equipment/weapons/Meteor Hammer|meteor hammer]], [[rangoric-srd/equipment/weapons/Morningstar|morningstar]], [[rangoric-srd/equipment/weapons/Mother and Son Hammer|mother and son hammer]], [[rangoric-srd/equipment/weapons/Nine-Section Whip|nine-section whip]], [[rangoric-srd/equipment/weapons/Nunchaku|nunchaku]], [[rangoric-srd/equipment/weapons/Sansetsukon|sansetsukon]], [[rangoric-srd/equipment/weapons/Scarf Chain|scarf chain]], [[rangoric-srd/equipment/weapons/Scorpion Whip|scorpion whip]], [[rangoric-srd/equipment/weapons/Slave Catcher|slave catcher]], [[rangoric-srd/equipment/weapons/Spiked Chain|spiked chain]], [[rangoric-srd/equipment/weapons/Training Whip|training whip]], [[rangoric-srd/equipment/weapons/Urumi|urumi]], and [[rangoric-srd/equipment/weapons/Whip|whip]].

**Hammers**: [[rangoric-srd/equipment/weapons/Aklys|aklys]], [[rangoric-srd/equipment/weapons/Axe-Hammer|axe-hammer]], [[rangoric-srd/equipment/weapons/Battle Aspergillum|battle aspergillum]], [[rangoric-srd/equipment/weapons/Battle Staff|battle staff]], [[rangoric-srd/equipment/weapons/Bladed Maul|bladed maul]], [[rangoric-srd/equipment/weapons/Club|club]], [[rangoric-srd/equipment/weapons/Crushing Axe|crushing axe]], [[rangoric-srd/equipment/weapons/Double Hammer|double hammer]], [[rangoric-srd/equipment/weapons/Double Mace|double mace]], [[rangoric-srd/equipment/weapons/Dwarven Battlehammer|dwarven battlehammer]], [[rangoric-srd/equipment/weapons/Dwarven Longhammer|dwarven longhammer]], [[rangoric-srd/equipment/weapons/Earth Breaker|earth breaker]], [[rangoric-srd/equipment/weapons/Golden Melon Hammer|golden melon hammer]], [[rangoric-srd/equipment/weapons/Greatclub|greatclub]], [[rangoric-srd/equipment/weapons/Heavy Mace|heavy mace]], [[rangoric-srd/equipment/weapons/Iron Flute|iron flute]], [[rangoric-srd/equipment/weapons/Iron Pipe|iron pipe]], [[rangoric-srd/equipment/weapons/Lashing Staff|lashing staff]], [[rangoric-srd/equipment/weapons/Light Hammer|light hammer]], [[rangoric-srd/equipment/weapons/Light Mace|light mace]], [[rangoric-srd/equipment/weapons/Mere Club|mere club]], [[rangoric-srd/equipment/weapons/Monk's Cudgel|monk's cudgel]], [[rangoric-srd/equipment/weapons/Ogre Maul|ogre maul]], [[rangoric-srd/equipment/weapons/Ox Head Mace|ox head mace]], [[rangoric-srd/equipment/weapons/Spike Staff|spike staff]], [[rangoric-srd/equipment/weapons/Taiaha|taiaha]], [[rangoric-srd/equipment/weapons/Telescopic Staff|telescopic staff]], [[rangoric-srd/equipment/weapons/Tetsubo|tetsubo]], [[rangoric-srd/equipment/weapons/Two-Handed Mace|two-handed mace]], [[rangoric-srd/equipment/weapons/Wahaika|wahaika]], [[rangoric-srd/equipment/weapons/War Maul|war maul]], [[rangoric-srd/equipment/weapons/Warhammer|warhammer]], and [[rangoric-srd/equipment/weapons/Wolf Teeth Club|wolf teeth club]].

**Kobold Tail Attachments**: [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Long Lash|kobold tail attachment, long lash]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Pounder|kobold tail attachment, pounder]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Razored|kobold tail attachment, razored]], [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Spiked|kobold tail attachment, spiked]], and [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Sweeper|kobold tail attachment, sweeper]].

**Monk**: [[rangoric-srd/equipment/weapons/Bo Staff|bo staff]], [[rangoric-srd/equipment/weapons/Brass Knuckles|brass knuckles]], [[rangoric-srd/equipment/weapons/Butterfly Sword|butterfly sword]], [[rangoric-srd/equipment/weapons/Cestus|cestus]], [[rangoric-srd/equipment/weapons/Dan Bong|dan bong]], [[rangoric-srd/equipment/weapons/Double Chicken Saber|double chicken saber]], [[rangoric-srd/equipment/weapons/Double-Chained Kama|double-chained kama]], [[rangoric-srd/equipment/weapons/Emei Piercer|emei piercer]], [[rangoric-srd/equipment/weapons/Fighting Fan|fighting fan]], [[rangoric-srd/equipment/weapons/Iron Pipe|iron pipe]], [[rangoric-srd/equipment/weapons/Jutte|jutte]], [[rangoric-srd/equipment/weapons/Kama|kama]], [[rangoric-srd/equipment/weapons/Kusarigama|kusarigama]], [[rangoric-srd/equipment/weapons/Kyoketsu Shoge|kyoketsu shoge]], [[rangoric-srd/equipment/weapons/Lungchuan Tamo|lungchuan tamo]], [[rangoric-srd/equipment/weapons/Monk's Cudgel|monk's cudgel]], [[rangoric-srd/equipment/weapons/Monk's Spade|monk's spade]], [[rangoric-srd/equipment/weapons/Nine-Ring Broadsword|nine-ring broadsword]], [[rangoric-srd/equipment/weapons/Nine-Section Whip|nine-section whip]], [[rangoric-srd/equipment/weapons/Nunchaku|nunchaku]], [[rangoric-srd/equipment/weapons/Quarterstaff|quarterstaff]], [[rangoric-srd/equipment/weapons/Rake|rake]], [[rangoric-srd/equipment/weapons/Rope Dart|rope dart]], [[rangoric-srd/equipment/weapons/Sai|sai]], [[rangoric-srd/equipment/weapons/Sansetsukon|sansetsukon]], [[rangoric-srd/equipment/weapons/Seven-Branched Sword|seven-branched sword]], [[rangoric-srd/equipment/weapons/Shang Gou|shang gou]], [[rangoric-srd/equipment/weapons/Shuriken|shuriken]], [[rangoric-srd/equipment/weapons/Siangham|siangham]], [[rangoric-srd/equipment/weapons/Temple Sword|temple sword]], [[rangoric-srd/equipment/weapons/Tiger Fork|tiger fork]], [[rangoric-srd/equipment/weapons/Tonfa|tonfa]], [[rangoric-srd/equipment/weapons/Tri-Point Double-Edged Sword|tri-point double-edged sword]], [[rangoric-srd/equipment/weapons/Unarmed Strike|unarmed strike]], [[rangoric-srd/equipment/weapons/Urumi|urumi]], and [[rangoric-srd/equipment/weapons/Wushu Dart|wushu dart]].

**Natural**: [[rangoric-srd/equipment/weapons/Serrated Horncaps|serrated horncaps]], [[rangoric-srd/equipment/weapons/Unarmed Strike|unarmed strike]], and all natural weapons, such as bite, claw, gore, tail, and wing.

**Pole Arms**: [[rangoric-srd/equipment/weapons/Bardiche|bardiche]], [[rangoric-srd/equipment/weapons/Bec de Corbin|bec de corbin]], [[rangoric-srd/equipment/weapons/Bill|bill]], [[rangoric-srd/equipment/weapons/Dragon Whisker Fork|dragon whisker fork]], [[rangoric-srd/equipment/weapons/Extended Rafter's Pick|extended rafter's pick]], [[rangoric-srd/equipment/weapons/Glaive|glaive]], [[rangoric-srd/equipment/weapons/Glaive-Guisarme|glaive-guisarme]], [[rangoric-srd/equipment/weapons/Gold Coin Spade|gold coin spade]], [[rangoric-srd/equipment/weapons/Great Poleaxe|great poleaxe]], [[rangoric-srd/equipment/weapons/Guisarme|guisarme]], [[rangoric-srd/equipment/weapons/Halberd|halberd]], [[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm|heaven lotus phoenix tail polearm]], [[rangoric-srd/equipment/weapons/Hooked Lance|hooked lance]], [[rangoric-srd/equipment/weapons/Horse Hacking Polearm|horse hacking polearm]], [[rangoric-srd/equipment/weapons/Horse Halberd|horse halberd]], [[rangoric-srd/equipment/weapons/Horsechopper|horsechopper]], [[rangoric-srd/equipment/weapons/Lucerne Hammer|lucerne hammer]], [[rangoric-srd/equipment/weapons/Mancatcher|mancatcher]], [[rangoric-srd/equipment/weapons/Monk's Spade|monk's spade]], [[rangoric-srd/equipment/weapons/Naginata|naginata]], [[rangoric-srd/equipment/weapons/Nine Teeth Hook|nine teeth hook]], [[rangoric-srd/equipment/weapons/Nodachi|nodachi]], [[rangoric-srd/equipment/weapons/Ogre Hook|ogre hook]], [[rangoric-srd/equipment/weapons/Pen Polearm|pen polearm]], [[rangoric-srd/equipment/weapons/Pole Sword|pole sword]], [[rangoric-srd/equipment/weapons/Poleaxe|poleaxe]], [[rangoric-srd/equipment/weapons/Rake|rake]], [[rangoric-srd/equipment/weapons/Ranseur|ranseur]], [[rangoric-srd/equipment/weapons/Rhomphaia|rhomphaia]], [[rangoric-srd/equipment/weapons/Tepoztopilli|tepoztopilli]], [[rangoric-srd/equipment/weapons/Tiger Fork|tiger fork]], [[rangoric-srd/equipment/weapons/War Fork|war fork]], and [[rangoric-srd/equipment/weapons/Zhua Claw|zhua claw]].

**Siege Engines**: [[rangoric-srd/equipment/siege-engines/Assault Bridge, Colossal|assault bridge, colossal]], [[rangoric-srd/equipment/siege-engines/Assault Bridge, Gargantuan|assault bridge, gargantuan]], [[rangoric-srd/equipment/siege-engines/Assault Bridge, Huge|assault bridge, huge]], [[rangoric-srd/equipment/siege-engines/Assault Bridge, Large|assault bridge, large]], [[rangoric-srd/equipment/siege-engines/Ballista, Gate Breaker|ballista, gate breaker]], [[rangoric-srd/equipment/siege-engines/Ballista, Heavy|ballista, heavy]], [[rangoric-srd/equipment/siege-engines/Ballista, Light|ballista, light]], [[rangoric-srd/equipment/siege-engines/Bombard, Heavy|bombard, heavy]], [[rangoric-srd/equipment/siege-engines/Bombard, Light|bombard, light]], [[rangoric-srd/equipment/siege-engines/Bombard, Standard|bombard, standard]], [[rangoric-srd/equipment/siege-engines/Cannon (Siege Engine)|cannon (siege engine)]], [[rangoric-srd/equipment/siege-engines/Catapult, Heavy|catapult, heavy]], [[rangoric-srd/equipment/siege-engines/Catapult, Light|catapult, light]], [[rangoric-srd/equipment/siege-engines/Catapult, Standard|catapult, standard]], [[rangoric-srd/equipment/siege-engines/Corvus|corvus]], [[rangoric-srd/equipment/siege-engines/Escalade Ladder, Colossal|escalade ladder, colossal]], [[rangoric-srd/equipment/siege-engines/Escalade Ladder, Gargantuan|escalade ladder, gargantuan]], [[rangoric-srd/equipment/siege-engines/Escalade Ladder, Huge|escalade ladder, huge]], [[rangoric-srd/equipment/siege-engines/Escalade Ladder, Large|escalade ladder, large]], [[rangoric-srd/equipment/siege-engines/Fiend's Mouth Cannon|fiend's mouth cannon]], [[rangoric-srd/equipment/siege-engines/Firedrake|firedrake]], [[rangoric-srd/equipment/siege-engines/Firewyrm|firewyrm]], [[rangoric-srd/equipment/siege-engines/Gallery, Colossal|gallery, colossal]], [[rangoric-srd/equipment/siege-engines/Gallery, Gargantuan|gallery, gargantuan]], [[rangoric-srd/equipment/siege-engines/Gallery, Huge|gallery, huge]], [[rangoric-srd/equipment/siege-engines/Gallery, Large|gallery, large]], [[rangoric-srd/equipment/siege-engines/Ram, Colossal|ram, colossal]], [[rangoric-srd/equipment/siege-engines/Ram, Gargantuan|ram, gargantuan]], [[rangoric-srd/equipment/siege-engines/Ram, Huge|ram, huge]], [[rangoric-srd/equipment/siege-engines/Ram, Large|ram, large]], [[rangoric-srd/equipment/siege-engines/Siege Tower, Colossal|siege tower, colossal]], [[rangoric-srd/equipment/siege-engines/Siege Tower, Gargantuan|siege tower, gargantuan]], [[rangoric-srd/equipment/siege-engines/Siege Tower, Huge|siege tower, huge]], [[rangoric-srd/equipment/siege-engines/Siege Tower, Large|siege tower, large]], [[rangoric-srd/equipment/siege-engines/Springal, Arrow|springal, arrow]], [[rangoric-srd/equipment/siege-engines/Springal, Rocket|springal, rocket]], [[rangoric-srd/equipment/siege-engines/Trebuchet, Heavy|trebuchet, heavy]], [[rangoric-srd/equipment/siege-engines/Trebuchet, Light|trebuchet, light]], and [[rangoric-srd/equipment/siege-engines/Trebuchet, Standard|trebuchet, standard]].

**Spears**: [[rangoric-srd/equipment/weapons/Amentum|amentum]], [[rangoric-srd/equipment/weapons/Angon|angon]], [[rangoric-srd/equipment/weapons/Bane Spear|bane spear]], [[rangoric-srd/equipment/weapons/Boar Spear|boar spear]], [[rangoric-srd/equipment/weapons/Chain Spear|chain spear]], [[rangoric-srd/equipment/weapons/Double-Headed Spear|double-headed spear]], [[rangoric-srd/equipment/weapons/Dragon Whisker Fork|dragon whisker fork]], [[rangoric-srd/equipment/weapons/Dwarven Charge Breaker Pike|dwarven charge breaker pike]], [[rangoric-srd/equipment/weapons/Elven Light Spear|elven light spear]], [[rangoric-srd/equipment/weapons/Gae Bolga|gae bolga]], [[rangoric-srd/equipment/weapons/Hooked Spear|hooked spear]], [[rangoric-srd/equipment/weapons/Javelin|javelin]], [[rangoric-srd/equipment/weapons/Jump Spear|jump spear]], [[rangoric-srd/equipment/weapons/Lance|lance]], [[rangoric-srd/equipment/weapons/Longspear|longspear]], [[rangoric-srd/equipment/weapons/Pike|pike]], [[rangoric-srd/equipment/weapons/Pilam|pilam]], [[rangoric-srd/equipment/weapons/Pilum|pilum]], [[rangoric-srd/equipment/weapons/Shortspear|shortspear]], [[rangoric-srd/equipment/weapons/Sibat|sibat]], [[rangoric-srd/equipment/weapons/Sky Lance|sky lance]], [[rangoric-srd/equipment/weapons/Spear|spear]], [[rangoric-srd/equipment/weapons/Staff-Spear|staff-spear]], [[rangoric-srd/equipment/weapons/Star-Bite Javelin|star-bite javelin]], [[rangoric-srd/equipment/weapons/Tiger Fork|tiger fork]], [[rangoric-srd/equipment/weapons/Trident|trident]], and [[rangoric-srd/equipment/weapons/Wolf Spear|wolf spear]].

**Thrown**: [[rangoric-srd/equipment/weapons/Aklys|aklys]], [[rangoric-srd/equipment/weapons/Amentum|amentum]], [[rangoric-srd/equipment/weapons/Atlatl|atlatl]], [[rangoric-srd/equipment/weapons/Bane Spear|bane spear]], [[rangoric-srd/equipment/weapons/Beak Dagger|beak dagger]], [[rangoric-srd/equipment/weapons/Blowgun|blowgun]], [[rangoric-srd/equipment/weapons/Bolas|bolas]], [[rangoric-srd/equipment/weapons/Boomerang|boomerang]], [[rangoric-srd/equipment/weapons/Chakram|chakram]], [[rangoric-srd/equipment/weapons/Club|club]], [[rangoric-srd/equipment/weapons/Dagger|dagger]], [[rangoric-srd/equipment/weapons/Dan Bong|dan bong]], [[rangoric-srd/equipment/weapons/Dart|dart]], [[rangoric-srd/equipment/weapons/Double-Headed Spear|double-headed spear]], [[rangoric-srd/equipment/weapons/Dragon Whisker Fork|dragon whisker fork]], [[rangoric-srd/equipment/weapons/Dueling Cloak|dueling cloak]], [[rangoric-srd/equipment/weapons/Elven Light Spear|elven light spear]], [[rangoric-srd/equipment/weapons/Elven Long Knife|elven long knife]], [[rangoric-srd/equipment/weapons/Flutegun|flutegun]], [[rangoric-srd/equipment/weapons/Flying Weight|flying weight]], [[rangoric-srd/equipment/weapons/Gae Bolga|gae bolga]], [[rangoric-srd/equipment/weapons/Halfling Sling Staff|halfling sling staff]], [[rangoric-srd/equipment/weapons/Halfling Slingstick|halfling slingstick]], [[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm|heaven lotus phoenix tail polearm]], [[rangoric-srd/equipment/weapons/Hooked Spear|hooked spear]], [[rangoric-srd/equipment/weapons/Hunga Munga|hunga munga]], [[rangoric-srd/equipment/weapons/Iron Brush|iron brush]], [[rangoric-srd/equipment/weapons/Javelin|javelin]], [[rangoric-srd/equipment/weapons/Javelin Thrower|javelin thrower]], [[rangoric-srd/equipment/weapons/Jolting Dart|jolting dart]], [[rangoric-srd/equipment/weapons/Judge's Brush|judge's brush]], [[rangoric-srd/equipment/weapons/Kestros|kestros]], [[rangoric-srd/equipment/weapons/Lasso|lasso]], [[rangoric-srd/equipment/weapons/Light Hammer|light hammer]], [[rangoric-srd/equipment/weapons/Lungchuan Tamo|lungchuan tamo]], [[rangoric-srd/equipment/weapons/Machete|machete]], [[rangoric-srd/equipment/weapons/Mini Blowgun|mini blowgun]], [[rangoric-srd/equipment/weapons/Net|net]], [[rangoric-srd/equipment/weapons/Pilam|pilam]], [[rangoric-srd/equipment/weapons/Pilum|pilum]], [[rangoric-srd/equipment/weapons/Poisoned Sand Tube|poisoned sand tube]], [[rangoric-srd/equipment/weapons/Rang Blade|rang blade]], [[rangoric-srd/equipment/weapons/Razor Disk Launcher|razor disk launcher]], [[rangoric-srd/equipment/weapons/Ribbon Dagger|ribbon dagger]], [[rangoric-srd/equipment/weapons/Rope Dart|rope dart]], [[rangoric-srd/equipment/weapons/Sandsling|sandsling]], [[rangoric-srd/equipment/weapons/Shortspear|shortspear]], [[rangoric-srd/equipment/weapons/Shuriken|shuriken]], [[rangoric-srd/equipment/weapons/Sibat|sibat]], [[rangoric-srd/equipment/weapons/Slave Catcher|slave catcher]], [[rangoric-srd/equipment/weapons/Sling|sling]], [[rangoric-srd/equipment/weapons/Snag Net|snag net]], [[rangoric-srd/equipment/weapons/Spear|spear]], [[rangoric-srd/equipment/weapons/Starknife|starknife]], [[rangoric-srd/equipment/weapons/Ta Mo Dagger|ta mo dagger]], [[rangoric-srd/equipment/weapons/Throwing Axe|throwing axe]], [[rangoric-srd/equipment/weapons/Tiger Fork|tiger fork]], [[rangoric-srd/equipment/weapons/Trident|trident]], [[rangoric-srd/equipment/weapons/Wahaika|wahaika]], [[rangoric-srd/equipment/weapons/Wooden Stake|wooden stake]], and [[rangoric-srd/equipment/weapons/Wushu Dart|wushu dart]].

%% end generated %%

##### Eastern Weapons

Some rules name eastern weapons, weapons from the martial traditions of Asia. They are tagged `eastern`: ^eastern-weapons

%% generated: eastern weapons %%

[[rangoric-srd/equipment/weapons/Bamboo Shaft Arrows|bamboo shaft arrows]], [[rangoric-srd/equipment/weapons/Bo Staff|bo staff]], [[rangoric-srd/equipment/weapons/Butterfly Sword|butterfly sword]], [[rangoric-srd/equipment/weapons/Cicada Wing Sword|cicada wing sword]], [[rangoric-srd/equipment/weapons/Dadao|dadao]], [[rangoric-srd/equipment/weapons/Dan Bong|dan bong]], [[rangoric-srd/equipment/weapons/Double Chicken Saber|double chicken saber]], [[rangoric-srd/equipment/weapons/Double Flying Claw|double flying claw]], [[rangoric-srd/equipment/weapons/Double Walking Stick Katana|double walking stick katana]], [[rangoric-srd/equipment/weapons/Double-Chained Kama|double-chained kama]], [[rangoric-srd/equipment/weapons/Double-Headed Spear|double-headed spear]], [[rangoric-srd/equipment/weapons/Dragon Head Chain|dragon head chain]], [[rangoric-srd/equipment/weapons/Dragon Whisker Fork|dragon whisker fork]], [[rangoric-srd/equipment/weapons/Duck Blade|duck blade]], [[rangoric-srd/equipment/weapons/Duck Spade|duck spade]], [[rangoric-srd/equipment/weapons/Emei Piercer|emei piercer]], [[rangoric-srd/equipment/weapons/Fighting Fan|fighting fan]], [[rangoric-srd/equipment/weapons/Flying Weight|flying weight]], [[rangoric-srd/equipment/weapons/Four-Section Sickle|four-section sickle]], [[rangoric-srd/equipment/weapons/Ghost Head Sword|ghost head sword]], [[rangoric-srd/equipment/weapons/Gold Coin Spade|gold coin spade]], [[rangoric-srd/equipment/weapons/Golden Melon Hammer|golden melon hammer]], [[rangoric-srd/equipment/weapons/Heaven and Earth, Sun and Moon Sword|heaven and earth, sun and moon sword]], [[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm|heaven lotus phoenix tail polearm]], [[rangoric-srd/equipment/weapons/Hooked Lance|hooked lance]], [[rangoric-srd/equipment/weapons/Hooked Spear|hooked spear]], [[rangoric-srd/equipment/weapons/Horse Hacking Polearm|horse hacking polearm]], [[rangoric-srd/equipment/weapons/Horse Halberd|horse halberd]], [[rangoric-srd/equipment/weapons/Iron Brush|iron brush]], [[rangoric-srd/equipment/weapons/Iron Comb|iron comb]], [[rangoric-srd/equipment/weapons/Iron Flute|iron flute]], [[rangoric-srd/equipment/weapons/Iron Pipe|iron pipe]], [[rangoric-srd/equipment/weapons/Iron-Tipped Distance Arrows|iron-tipped distance arrows]], [[rangoric-srd/equipment/weapons/Judge's Brush|judge's brush]], [[rangoric-srd/equipment/weapons/Jutte|jutte]], [[rangoric-srd/equipment/weapons/Kama|kama]], [[rangoric-srd/equipment/weapons/Katana|katana]], [[rangoric-srd/equipment/weapons/Kerambit|kerambit]], [[rangoric-srd/equipment/weapons/Kusarigama|kusarigama]], [[rangoric-srd/equipment/weapons/Kyoketsu Shoge|kyoketsu shoge]], [[rangoric-srd/equipment/weapons/Lashing Staff|lashing staff]], [[rangoric-srd/equipment/weapons/Lungchuan Tamo|lungchuan tamo]], [[rangoric-srd/equipment/weapons/Meteor Hammer|meteor hammer]], [[rangoric-srd/equipment/weapons/Monk's Cudgel|monk's cudgel]], [[rangoric-srd/equipment/weapons/Monk's Spade|monk's spade]], [[rangoric-srd/equipment/weapons/Mother and Son Hammer|mother and son hammer]], [[rangoric-srd/equipment/weapons/Naginata|naginata]], [[rangoric-srd/equipment/weapons/Nine Teeth Hook|nine teeth hook]], [[rangoric-srd/equipment/weapons/Nine-Ring Broadsword|nine-ring broadsword]], [[rangoric-srd/equipment/weapons/Nine-Section Whip|nine-section whip]], [[rangoric-srd/equipment/weapons/Nodachi|nodachi]], [[rangoric-srd/equipment/weapons/Nunchaku|nunchaku]], [[rangoric-srd/equipment/weapons/Ox Head Mace|ox head mace]], [[rangoric-srd/equipment/weapons/Pen Polearm|pen polearm]], [[rangoric-srd/equipment/weapons/Poisoned Sand Tube|poisoned sand tube]], [[rangoric-srd/equipment/weapons/Push Knife|push knife]], [[rangoric-srd/equipment/weapons/Rake|rake]], [[rangoric-srd/equipment/weapons/Ribbon Sword|ribbon sword]], [[rangoric-srd/equipment/weapons/Rooster Blade|rooster blade]], [[rangoric-srd/equipment/weapons/Rope Dart|rope dart]], [[rangoric-srd/equipment/weapons/Sai|sai]], [[rangoric-srd/equipment/weapons/Sansetsukon|sansetsukon]], [[rangoric-srd/equipment/weapons/Seven-Branched Sword|seven-branched sword]], [[rangoric-srd/equipment/weapons/Shang Gou|shang gou]], [[rangoric-srd/equipment/weapons/Shuriken|shuriken]], [[rangoric-srd/equipment/weapons/Siangham|siangham]], [[rangoric-srd/equipment/weapons/Sibat|sibat]], [[rangoric-srd/equipment/weapons/Snake Ring|snake ring]], [[rangoric-srd/equipment/weapons/Straightsword|straightsword]], [[rangoric-srd/equipment/weapons/Ta Mo Dagger|ta mo dagger]], [[rangoric-srd/equipment/weapons/Tekko-Kagi|tekko-kagi]], [[rangoric-srd/equipment/weapons/Tetsubo|tetsubo]], [[rangoric-srd/equipment/weapons/Tiger Fork|tiger fork]], [[rangoric-srd/equipment/weapons/Tiger Hook Sword|tiger hook sword]], [[rangoric-srd/equipment/weapons/Tonfa|tonfa]], [[rangoric-srd/equipment/weapons/Tri-Point Double-Edged Sword|tri-point double-edged sword]], [[rangoric-srd/equipment/weapons/Tube Arrow Shooter|tube arrow shooter]], [[rangoric-srd/equipment/weapons/Unicorn Horn Sword|unicorn horn sword]], [[rangoric-srd/equipment/weapons/Urumi|urumi]], [[rangoric-srd/equipment/weapons/Wakizashi|wakizashi]], [[rangoric-srd/equipment/weapons/Water Parting Blade|water parting blade]], [[rangoric-srd/equipment/weapons/Whistling Arrows|whistling arrows]], [[rangoric-srd/equipment/weapons/Wind and Fire Wheel|wind and fire wheel]], [[rangoric-srd/equipment/weapons/Wolf Spear|wolf spear]], [[rangoric-srd/equipment/weapons/Wolf Teeth Club|wolf teeth club]], [[rangoric-srd/equipment/weapons/Wushu Dart|wushu dart]], and [[rangoric-srd/equipment/weapons/Zhua Claw|zhua claw]].

%% end generated %%

##### Weapon Qualities

Here is the format for weapon entries (given as column headings on Table: Weapons, below).

**Cost**: This value is the weapon’s cost in gold pieces (gp) or silver pieces (sp). The cost includes miscellaneous gear that goes with the weapon. This cost is the same for a Small or Medium version of the weapon. A Large version costs twice the listed price.

**Damage**: The Damage columns give the damage dealt by the weapon on a successful hit. The column labeled “Dmg (S)” is for Small weapons. The column labeled “Dmg (M)” is for Medium weapons. If two damage ranges are given then the weapon is a double weapon. Use the second damage figure given for the double weapon’s extra attack. Table: Tiny and Large Weapon Damage gives weapon damage values for weapons of those sizes.

**Table: Tiny and Large Weapon Damage**

| Medium Weapon Damage | Tiny Weapon Damage | Large Weapon Damage |
| -------------------- | ------------------ | ------------------- |
| 1d2                  | —                  | 1d3                 |
| 1d3                  | 1                  | 1d4                 |
| 1d4                  | 1d2                | 1d6                 |
| 1d6                  | 1d3                | 1d8                 |
| 1d8                  | 1d4                | 2d6                 |
| 1d10                 | 1d6                | 2d8                 |
| 1d12                 | 1d8                | 3d6                 |
| 2d4                  | 1d4                | 2d6                 |
| 2d6                  | 1d8                | 3d6                 |
| 2d8                  | 1d10               | 3d8                 |
| 2d10                 | 2d6                | 4d8                 |

**Critical**: The entry in this column notes how the weapon is used with the rules for critical hits. When your character scores a critical hit, roll the damage two, three, or four times, as indicated by its critical multiplier (using all applicable modifiers on each roll), and add all the results together.

_Exception_: Extra damage over and above a weapon’s normal damage is not multiplied when you score a critical hit.

_x2_: The weapon deals double damage on a critical hit.

_x3_: The weapon deals triple damage on a critical hit.

_x3/x4_: One head of this double weapon deals triple damage on a critical hit. The other head deals quadruple damage on a critical hit.

_x4_: The weapon deals quadruple damage on a critical hit.

_19–20/x2_: The weapon scores a threat on a natural roll of 19 or 20 (instead of just 20) and deals double damage on a critical hit. (The weapon has a threat range of 19–20.)

_18–20/x2_: The weapon scores a threat on a natural roll of 18, 19, or 20 (instead of just 20) and deals double damage on a critical hit. (The weapon has a threat range of 18–20.)

**Range Increment**: Any attack at less than this distance is not penalized for range. However, each full range increment imposes a cumulative –2 penalty on the attack roll. A thrown weapon has a maximum range of five range increments. A projectile weapon can shoot out to ten range increments.

**Weight**: This column gives the weight of a Medium version of the weapon. Halve this number for Small weapons and double it for Large weapons.

**Type**: Weapons are classified according to the type of damage they deal: bludgeoning, piercing, or slashing. Some monsters may be resistant or immune to attacks from certain types of weapons.

Some weapons deal damage of multiple types. If a weapon is of two types, the damage it deals is not half one type and half another; all of it is both types. Therefore, a creature would have to be immune to both types of damage to ignore any of the damage from such a weapon.

In other cases, a weapon can deal either of two types of damage. In a situation when the damage type is significant, the wielder can choose which type of damage to deal with such a weapon.

**Special**: Some weapons have special features. See the weapon descriptions for details.

Seven special features recur, and the weapon descriptions name them:

_Blocking_: When you use this weapon to [[rangoric-srd/combat/Combat Actions#Attack|fight defensively]], you gain a +1 shield bonus to AC. ^weapon-blocking

_Brace_: If you use a ready action to set a brace weapon against a charge, you deal double damage on a successful hit against a charging creature. ^weapon-brace

_Deadly_: When this weapon delivers a [[rangoric-srd/combat/Combat Modifiers|coup de grace]], it gains +4 to damage when calculating the attack bonus of the Fortitude attack to see whether the target of the coup de grace dies from the attack. The bonus is not added to the actual damage of the coup de grace attack. ^weapon-deadly

_Disarm_: You get a +2 bonus on combat maneuver checks made to [[rangoric-srd/combat/Combat Maneuvers#Disarm|disarm]] an opponent with this weapon. ^weapon-disarm

_Distracting_: You gain a +2 bonus on [[rangoric-srd/skills/Deception|Deception]] checks to feint in combat while wielding this weapon. ^weapon-distracting

_Grapple_: On a successful critical hit with a weapon of this type, you can grapple the target of the attack. You can then attempt a combat maneuver check to [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple]] your opponent as a free action. This grapple attempt does not provoke an attack of opportunity from the creature you are attempting to grapple if that creature is not threatening you. While you grapple the target with a grappling weapon, you can only move or damage the creature on your turn. You are still considered grappled, though you do not have to be adjacent to the creature to continue the grapple. If you move far enough away to be out of the weapon’s reach, you end the grapple with that action. ^weapon-grapple

_Trip_: You can use this weapon to make [[rangoric-srd/combat/Combat Maneuvers#Trip|trip]] attacks. If you are tripped during your own trip attempt, you can drop the weapon to avoid being tripped. ^weapon-trip

##### Weapon Descriptions

Each weapon has its own note in the `weapons` folder, linked from the table. The table and the descriptions below are built from those notes.

**Table: Weapons**

%% generated: weapons table %%

| Simple Weapons                                                                          | Cost   | Dmg (S) | Dmg (M) | Critical | Range Increment | Weight (1) | Type (2)                 |
| --------------------------------------------------------------------------------------- | ------ | ------- | ------- | -------- | --------------- | ---------- | ------------------------ |
| _Unarmed Attacks_                                                                       |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Brass Knuckles\|Brass knuckles]]                       | 1 gp   | 1d2     | 1d3     | x2       | —               | 1 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Ladies' Chain\|Chain, ladies’]]                        | 5 gp   | 1d2     | 1d3     | x2       | —               | 1/4 lb.    | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Gauntlet\|Gauntlet]]                                   | 2 gp   | 1d2     | 1d3     | x2       | —               | 1 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Push Knife\|Knife, push]]                              | 1 gp   | 1d2     | 1d3     | x3       | —               | 1/2 lb.    | Piercing                 |
| [[rangoric-srd/equipment/weapons/Fixed Razor\|Razor, fixed]]                            | 3 sp   | 1d2     | 1d3     | x2       | —               | 1/2 lb.    | Slashing                 |
| [[rangoric-srd/equipment/weapons/Unarmed Strike\|Unarmed strike]]                       | —      | 1d2 (3) | 1d3 (3) | x2       | —               | —          | Bludgeoning              |
| _Light Melee Weapons_                                                                   |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Battle Aspergillum\|Battle Aspergillum]]               | 5 gp   | 1d4     | 1d6     | x2       | —               | 4 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Cestus\|Cestus]]                                       | 5 gp   | 1d3     | 1d4     | 19–20/x2 | —               | 1 lb.      | Bludgeoning or piercing  |
| [[rangoric-srd/equipment/weapons/Claws of the Weasel\|Claws of the weasel]]             | 5 gp   | 1d3     | 1d4     | x4       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Iron Comb\|Comb, iron]]                                | 2 gp   | 1d3     | 1d4     | x3       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Dagger\|Dagger]]                                       | 2 gp   | 1d3     | 1d4     | 19–20/x2 | 10 ft.          | 1 lb.      | Piercing or slashing     |
| [[rangoric-srd/equipment/weapons/Beak Dagger\|Dagger, beak]]                            | 40 gp  | 1d3+1   | 1d4+1   | 19-20/x2 | 10 ft.          | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Leeching Dagger\|Dagger, leeching]]                    | 10 gp  | 1d3     | 1d4     | 19-20/x2 | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Punching Dagger\|Dagger, punching]]                    | 2 gp   | 1d3     | 1d4     | x3       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Ta Mo Dagger\|Dagger, Ta Mo]]                          | 6 gp   | 1d3     | 1d4     | 19-20/x2 | 10 ft.          | 2 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Dirk\|Dirk]]                                           | 2 gp   | 1d3     | 1d4     | 19-20/x2 | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Gaff\|Gaff]]                                           | 2 gp   | 1d4     | 1d4     | x3       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Wire Garrote\|Garrote, wire]]                          | 2 sp   | 1d2     | 1d2     | —        | —               | 1/4 lb.    | Slashing                 |
| [[rangoric-srd/equipment/weapons/Spiked Gauntlet\|Gauntlet, spiked]]                    | 5 gp   | 1d3     | 1d4     | x2       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Gutblade\|Gutblade]]                                   | 5 gp   | 1d3     | 1d4     | 18-20/x2 | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Black Knife\|Knife, black]]                            | 2 gp   | 1d2     | 1d3     | 19-20/x2 | —               | 1/2 lb.    | Piercing                 |
| [[rangoric-srd/equipment/weapons/Light Mace\|Mace, light]]                              | 5 gp   | 1d4     | 1d6     | x2       | —               | 4 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Sickle\|Sickle]] (6)                                   | 6 gp   | 1d4     | 1d6     | x2       | —               | 2 lb.      | Slashing                 |
| [[rangoric-srd/equipment/weapons/Stiletto\|Stiletto]]                                   | 4 gp   | 1d3     | 1d4     | 19-20/x2 | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Wooden Stake\|Wooden Stake]]                           | —      | 1d3     | 1d4     | x2       | 10 ft.          | 1 lb.      | Piercing                 |
| _One-Handed Melee Weapons_                                                              |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Fighting Claw\|Claw, fighting]]                        | 5 gp   | 1d4     | 1d6     | x3       | —               | 2 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Club\|Club]]                                           | —      | 1d4     | 1d6     | x2       | 10 ft.          | 3 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Iron Flute\|Flute, iron]]                              | 5 gp   | 1d3     | 1d4     | x2       | —               | 1 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Chained Mace\|Mace, chained]] (6, 7)                   | 75 gp  | 1d6     | 1d8     | x2       | —               | 12 lb.     | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Heavy Mace\|Mace, heavy]]                              | 12 gp  | 1d6     | 1d8     | x2       | —               | 8 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Machete\|Machete]]                                     | 5 gp   | 1d4     | 1d6     | x2       | 10 ft.          | 2 lb.      | Slashing                 |
| [[rangoric-srd/equipment/weapons/Mere Club\|Mere club]]                                 | 2 gp   | 1d3     | 1d4     | x2       | —               | 2 lb.      | Bludgeoning or piercing  |
| [[rangoric-srd/equipment/weapons/Morningstar\|Morningstar]]                             | 8 gp   | 1d6     | 1d8     | x2       | —               | 6 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Pilam\|Pilam]]                                         | 2 gp   | 1d4     | 1d6     | x3       | 20 ft.          | 4 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Iron Pipe\|Pipe, iron]]                                | 5 gp   | 1d4     | 1d6     | x2       | —               | 2 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Shortspear\|Shortspear]]                               | 1 gp   | 1d4     | 1d6     | x2       | 20 ft.          | 3 lb.      | Piercing                 |
| _Two-Handed Melee Weapons_                                                              |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Bayonet\|Bayonet]]                                     | 5 gp   | 1d4     | 1d6     | x2       | —               | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Boar Spear\|Boar Spear]]                               | 5 gp   | 1d6     | 1d8     | x2       | —               | 8 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Golden Melon Hammer\|Hammer, golden melon]]            | 15 gp  | 1d6     | 1d8     | x3       | —               | 14 lb.     | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Longspear\|Longspear]] (4)                             | 5 gp   | 1d6     | 1d8     | x3       | —               | 9 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Two-Handed Mace\|Mace, two-handed]]                    | 20 gp  | 1d8     | 1d10    | 19-20/x2 | —               | 15 lb.     | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Quarterstaff\|Quarterstaff]] (5)                       | —      | 1d4/1d4 | 1d6/1d6 | x2       | —               | 4 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Rake\|Rake]]                                           | 10 gp  | 1d6     | 1d8     | x3       | —               | 7 lb.      | Bludgeoning or piercing  |
| [[rangoric-srd/equipment/weapons/Spear\|Spear]]                                         | 2 gp   | 1d6     | 1d8     | x3       | 20 ft.          | 6 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Lashing Staff\|Staff, lashing]]                        | 3 gp   | 1d6     | 1d8     | x2       | —               | 5 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Spike Staff\|Staff, spike]] (5)                        | 20 gp  | 1d4/1d4 | 1d6/1d6 | x2       | —               | 6 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Telescopic Staff\|Staff, telescopic]] (5)              | 85 gp  | 1d4/1d4 | 1d6/1d6 | x2       | —               | 5 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Staff-Spear\|Staff-Spear]] (5)                         | 45 gp  | 1d4/1d4 | 1d6/1d6 | x2       | —               | 5 lb.      | Bludgeoning or piercing  |
| _Ranged Weapons_                                                                        |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Angon\|Angon]]                                         | 2 gp   | 1d4     | 2d4     | 19-20/x2 | 20 ft.          | 3 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Blowgun\|Blowgun]]                                     | 2 gp   | 1       | 1d2     | x2       | 20 ft.          | 1 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Blowgun Darts\|Darts, blowgun (10)]]                   | 5 sp   | —       | —       | —        | —               | —          | —                        |
| [[rangoric-srd/equipment/weapons/Heavy Crossbow\|Crossbow, heavy]]                      | 50 gp  | 1d8     | 1d10    | 19–20/x2 | 120 ft.         | 8 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Crossbow Bolts\|Bolts, crossbow (10)]]                 | 1 gp   | —       | —       | —        | —               | 1 lb.      | —                        |
| [[rangoric-srd/equipment/weapons/Light Crossbow\|Crossbow, light]]                      | 35 gp  | 1d6     | 1d8     | 19–20/x2 | 80 ft.          | 4 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Crossbow Bolts\|Bolts, crossbow (10)]]                 | 1 gp   | —       | —       | —        | —               | 1 lb.      | —                        |
| [[rangoric-srd/equipment/weapons/Dart\|Dart]]                                           | 5 sp   | 1d3     | 1d4     | x2       | 20 ft.          | 1/2 lb.    | Piercing                 |
| [[rangoric-srd/equipment/weapons/Javelin\|Javelin]]                                     | 1 gp   | 1d4     | 1d6     | x2       | 30 ft.          | 2 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Star-Bite Javelin\|Javelin, star-bite]]                | 310 gp | 2d4     | 2d6     | 19-20/x3 | 20 ft.          | 3 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Throwing Knife\|Knife, throwing]]                      | 1 gp   | 1d2     | 1d3     | x2       | 10 ft.          | 1/2 lb.    | Piercing                 |
| [[rangoric-srd/equipment/weapons/Sandsling\|Sandsling]]                                 | 2 gp   | —       | —       | —        | 15 ft.          | 1 lb.      | —                        |
| [[rangoric-srd/equipment/weapons/Sling\|Sling]]                                         | —      | 1d3     | 1d4     | x2       | 50 ft.          | 0 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Sling Bullets\|Bullets, sling (10)]]                   | 1 sp   | —       | —       | —        | —               | 5 lb.      | —                        |
| [[rangoric-srd/equipment/weapons/Spiked Bullets\|Bullets, spiked (10)]]                 | 5 sp   | 1d3+1   | 1d4+1   | x2       | —               | 5 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Sling Shuriken\|Sling shuriken (20)]]                  | 5 gp   | 1d4     | 1d4     | x3       | —               | 6 lb.      | Slashing                 |
| [[rangoric-srd/equipment/weapons/Stun Stones\|Stones, stun (20)]]                       | 1 gp   | 1d4     | 1d4     | x2       | –10 ft.         | 5 lb.      | Bludgeoning              |
| [[rangoric-srd/equipment/weapons/Javelin Thrower\|Thrower, javelin]]                    | 2 gp   | —       | —       | —        | —               | 2 lb.      | —                        |
| [[rangoric-srd/equipment/weapons/Underwater Heavy Crossbow\|Underwater Heavy Crossbow]] | 100 gp | 1d8     | 1d10    | 19–20/x2 | 120 ft.         | 8 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Underwater Light Crossbow\|Underwater Light Crossbow]] | 70 gp  | 1d6     | 1d8     | 19–20/x2 | 80 ft.          | 4 lb.      | Piercing                 |
| _Ammunition_                                                                            |        |         |         |          |                 |            |                          |
| [[rangoric-srd/equipment/weapons/Hollow Crossbow Bolts\|Bolt, hollow crossbow (10)]]    | 25 gp  | 1d4     | 1d4     | x2       | —               | 1 lb.      | Piercing                 |

| Martial Weapons                                                                                   | Cost    | Dmg (S) | Dmg (M) | Critical | Range Increment | Weight (1) | Type (2)                           |
| ------------------------------------------------------------------------------------------------- | ------- | ------- | ------- | -------- | --------------- | ---------- | ---------------------------------- |
| _Light Melee Weapons_                                                                             |         |         |         |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Throwing Axe\|Axe, throwing]]                                    | 8 gp    | 1d4     | 1d6     | x2       | 10 ft.          | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bushknife\|Bushknife]]                                           | 10 gp   | 1d6     | 1d6     | 19-20/x2 | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Butterfly Sword\|Butterfly Sword]]                               | 20 gp   | 1d3     | 1d4     | 19–20/x2 | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Dogslicer\|Dogslicer]]                                           | 8 gp    | 1d4     | 1d6     | 19–20/x2 | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Gladius\|Gladius]]                                               | 15 gp   | 1d4     | 1d6     | 19–20/x2 | —               | 3 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Light Hammer\|Hammer, light]]                                    | 1 gp    | 1d3     | 1d4     | x2       | 20 ft.          | 2 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Handaxe\|Handaxe]]                                               | 6 gp    | 1d4     | 1d6     | x3       | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Iron Brush\|Iron Brush]]                                         | 2 gp    | 1d2     | 1d3     | x2       | 10 ft.          | —          | Piercing                           |
| [[rangoric-srd/equipment/weapons/Jutte\|Jutte]] (7)                                               | 8 gp    | 1d4     | 1d6     | x2       | —               | 1 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Kerambit\|Kerambit]]                                             | 2 gp    | 1d2     | 1d3     | x3       | —               | —          | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kukri\|Kukri]]                                                   | 8 gp    | 1d3     | 1d4     | 18–20/x2 | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Lungchuan Tamo\|Lungchuan Tamo]]                                 | 5 gp    | 1d3     | 1d4     | x2       | 10 ft.          | 1 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Light Pick\|Pick, light]]                                        | 4 gp    | 1d3     | 1d4     | x4       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Fencing Saber\|Saber, fencing]]                                  | 20 gp   | 1d4     | 1d6     | 18-20/x2 | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Sap\|Sap]]                                                       | 1 gp    | 1d4 (3) | 1d6 (3) | x2       | —               | 2 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Sea-Knife\|Sea-knife]]                                           | 8 gp    | 1d3     | 1d4     | 19-20/x2 | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Shang Gou\|Shang Gou]] (6, 7)                                    | 6 gp    | 1d3     | 1d4     | x2       | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Light Shield\|Shield, light]]                                    | special | 1d2     | 1d3     | x2       | —               | special    | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Duck Spade\|Spade, duck]]                                        | 15 gp   | 1d4     | 1d6     | 19-20/x2 | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Spiked Armor\|Spiked armor]]                                     | special | 1d4     | 1d6     | x2       | —               | special    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Light Spiked Shield\|Spiked shield, light]]                      | special | 1d3     | 1d4     | x2       | —               | special    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Starknife\|Starknife]]                                           | 24 gp   | 1d3     | 1d4     | x3       | 20 ft.          | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Cinqueda\|Sword, cinqueda]]                                      | 15 gp   | 1d4     | 2d3     | x3       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Short Sword\|Sword, short]]                                      | 10 gp   | 1d4     | 1d6     | 19–20/x2 | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Tailblade\|Tailblade]]                                           | 11 gp   | 1d2     | 1d3     | x2       | —               | 1/2 lb.    | Slashing                           |
| [[rangoric-srd/equipment/weapons/Tonfa\|Tonfa]]                                                   | 1 gp    | 1d4     | 1d6     | x2       | —               | 1 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Wushu Dart\|Wushu Dart (5)]]                                     | 1 gp    | 1d2     | 1d3     | x2       | 10 ft.          | —          | Piercing                           |
| _One-Handed Melee Weapons_                                                                        |         |         |         |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Basket-Hilted Backsword\|Backsword, basket-hilted]]              | 20 gp   | 1d4/1d3 | 1d6/1d4 | 18-20/x2 | —               | 6 lb.      | Slashing or bludgeoning            |
| [[rangoric-srd/equipment/weapons/Battleaxe\|Battleaxe]]                                           | 10 gp   | 1d6     | 1d8     | x3       | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Fanged Blade\|Blade, fanged]]                                    | 450 gp  | 1d6+1   | 1d8+1   | 19-20/x2 | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Nine-Ring Broadsword\|Broadsword, nine-ring]]                    | 15 gp   | 1d6     | 1d8     | x3       | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Double Chicken Saber\|Double Chicken Saber]] (7)                 | 12 gp   | 1d4     | 1d6     | 19–20/x2 | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Flail\|Flail]] (6, 7)                                            | 8 gp    | 1d6     | 1d8     | x2       | —               | 5 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Longsword\|Longsword]]                                           | 15 gp   | 1d6     | 1d8     | 19–20/x2 | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Heavy Pick\|Pick, heavy]]                                        | 8 gp    | 1d4     | 1d6     | x4       | —               | 6 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Rafter's Pick\|Pick, rafter’s-unextended]]                       | 250 gp  | 1d3     | 1d4     | x4       | —               | 8 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Rapier\|Rapier]]                                                 | 20 gp   | 1d4     | 1d6     | 18–20/x2 | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Scimitar\|Scimitar]]                                             | 15 gp   | 1d4     | 1d6     | 18–20/x2 | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Scizore\|Scizore]]                                               | 20 gp   | 1d8     | 1d10    | x2       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Heavy Shield\|Shield, heavy]]                                    | special | 1d3     | 1d4     | x2       | —               | special    | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Sibat\|Sibat]]                                                   | 2 gp    | 1d4     | 1d6     | x3       | 10 ft.          | 2 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Heavy Spiked Shield\|Spiked shield, heavy]]                      | special | 1d4     | 1d6     | x2       | —               | special    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Straightsword\|Straightsword]]                                   | 20 gp   | 1d4     | 1d6     | 19-20/x2 | —               | 2 lb.      | Slashing or piercing               |
| [[rangoric-srd/equipment/weapons/Sword Cane\|Sword Cane]]                                         | 45 gp   | 1d4     | 1d6     | x2       | —               | 4 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Dadao\|Sword, dadao]]                                            | 25 gp   | 1d4     | 1d6     | 19-20/x3 | —               | 5 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Schiavona\|Sword, schiavona]]                                    | 25 gp   | 1d6     | 1d8     | 18-20/x2 | —               | 3 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Terbutje\|Terbutje]]                                             | 5 gp    | 1d6     | 1d8     | 19–20/x2 | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Trident\|Trident]]                                               | 15 gp   | 1d6     | 1d8     | x2       | 10 ft.          | 4 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Warhammer\|Warhammer]]                                           | 12 gp   | 1d6     | 1d8     | x3       | —               | 5 lb.      | Bludgeoning                        |
| _Two-Handed Melee Weapons_                                                                        |         |         |         |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Widowmaker Axe\|Axe, widowmaker]]                                | 35 gp   | 1d10    | 1d12    | 19-20/x3 | —               | 25 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bardiche\|Bardiche]] (4)                                         | 13 gp   | 1d8     | 1d10    | 19–20/x2 | —               | 14 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bec de Corbin\|Bec de Corbin]] (4)                               | 15 gp   | 1d8     | 1d10    | x3       | —               | 12 lb.     | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Bill\|Bill]] (4, 7)                                              | 11 gp   | 1d6     | 1d8     | x3       | —               | 11 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Zhua Claw\|Claw, zhua]]                                          | 15 gp   | 1d6     | 1d8     | x2       | —               | 7 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Heavy Cleaver\|Cleaver, heavy]]                                  | 35 gp   | 1d8     | 1d10    | 18-20/x2 | —               | 20 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Wolf Teeth Club\|Club, wolf teeth]]                              | 8 gp    | 1d6     | 1d8     | x3       | —               | 5 lb.      | Bludgeoning and piercing           |
| [[rangoric-srd/equipment/weapons/Monk's Cudgel\|Cudgel, monk’s]]                                  | 12 gp   | 2d3     | 2d4     | x2       | —               | 13 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Dragon Whisker Fork\|Dragon whisker fork]] (6)                   | 20 gp   | 2d3     | 2d4     | x2       | 20 ft.          | 7 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Earth Breaker\|Earth Breaker]]                                   | 40 gp   | 1d10    | 2d6     | x3       | —               | 14 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Falchion\|Falchion]]                                             | 75 gp   | 1d6     | 2d4     | 18–20/x2 | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Heavy Flail\|Flail, heavy]] (6, 7)                               | 15 gp   | 1d8     | 1d10    | 19–20/x2 | —               | 10 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Tiger Fork\|Fork, tiger]]                                        | 15 gp   | 1d8     | 1d10    | x2       | 20 ft.          | 15 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/War Fork\|Fork, war]]                                            | 20 gp   | 1d10    | 1d12    | 19-20/x2 | —               | 15 lb.     | Piercing and slashing              |
| [[rangoric-srd/equipment/weapons/Gae Bolga\|Gae bolga]]                                           | 20 gp   | 1d6     | 1d8     | x3       | 15 ft.          | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Glaive\|Glaive]] (4)                                             | 8 gp    | 1d8     | 1d10    | x3       | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Glaive-Guisarme\|Glaive-Guisarme]] (4)                           | 12 gp   | 1d8     | 1d10    | x3       | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Greataxe\|Greataxe]]                                             | 20 gp   | 1d10    | 1d12    | x3       | —               | 12 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Greatclub\|Greatclub]]                                           | 5 gp    | 1d8     | 1d10    | x2       | —               | 8 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Greatsword\|Greatsword]]                                         | 50 gp   | 1d10    | 2d6     | 19–20/x2 | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Angel's Blade\|Greatsword, angel’s blade]]                       | 150 gp  | 1d10    | 2d6     | 19-20/x2 | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Adamantine Strip\|Adamantine strip]]                             | 500 gp  | —       | —       | —        | —               | —          | —                                  |
| [[rangoric-srd/equipment/weapons/Cold Iron Strip\|Cold iron strip]]                               | 75 gp   | —       | —       | —        | —               | —          | —                                  |
| [[rangoric-srd/equipment/weapons/Silver Strip\|Silver strip]]                                     | 200 gp  | —       | —       | —        | —               | —          | —                                  |
| [[rangoric-srd/equipment/weapons/Weighted Greatsword\|Greatsword, weighted]]                      | 80 gp   | 1d12    | 2d8     | 18-20/x2 | —               | 12 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Guisarme\|Guisarme]] (4, 6)                                      | 9 gp    | 1d6     | 2d4     | x3       | —               | 12 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Halberd\|Halberd]] (6)                                           | 10 gp   | 1d8     | 1d10    | x3       | —               | 12 lb.     | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Double Hammer\|Hammer, double]] (5)                              | 150 gp  | 1d6/1d6 | 1d8/1d8 | x3       | —               | 35 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Hooked Lance\|Hooked Lance]] (4, 6)                              | 3 gp    | 1d6     | 1d8     | x4       | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Horsechopper\|Horsechopper]] (4, 6)                              | 10 gp   | 1d8     | 1d10    | x3       | —               | 12 lb.     | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Lance\|Lance]] (4)                                               | 10 gp   | 1d6     | 1d8     | x3       | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Lucerne Hammer\|Lucerne Hammer]] (4)                             | 15 gp   | 1d10    | 1d12    | x2       | —               | 12 lb.     | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Mattock\|Mattock]]                                               | 12 gp   | 1d6     | 2d4     | x4       | —               | 12 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Bladed Maul\|Maul, bladed]]                                      | 9 gp    | 1d8     | 1d10    | x2       | —               | 10 lb.     | Bludgeoning or slashing            |
| [[rangoric-srd/equipment/weapons/Ogre Maul\|Maul, ogre]]                                          | 70 gp   | 1d10    | 2d8     | 19-20/x3 | —               | 50 lb.     | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Naginata\|Naginata]] (4)                                         | 35 gp   | 1d6     | 1d8     | x4       | —               | 9 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Nodachi\|Nodachi]]                                               | 60 gp   | 1d8     | 1d10    | 18–20/x2 | —               | 8 lb.      | Slashing or piercing               |
| [[rangoric-srd/equipment/weapons/Ogre Hook\|Ogre Hook]] (6)                                       | 24 gp   | 1d8     | 1d10    | x3       | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Extended Rafter's Pick\|Pick, rafter’s-extended]] (4)            | 250 gp  | 1d6     | 1d8     | x3       | —               | 8 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Pike\|Pike]]                                                     | 7 gp    | 1d6     | 1d8     | x3       | —               | 13 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Gold Coin Spade\|Polearm, gold coin spade]]                      | 20 gp   | 1d6     | 1d8     | x2       | —               | 7 lb.      | Bludgeoning or slashing            |
| [[rangoric-srd/equipment/weapons/Great Poleaxe\|Polearm, great pole axe]] (4)                     | 50 gp   | 1d6     | 1d8     | x3       | —               | 25 lb.     | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Poleaxe\|Polearm, poleaxe]]                                      | 20 gp   | 1d6     | 1d8     | x2       | —               | 12 lb.     | Bludgeoning, piercing, or slashing |
| [[rangoric-srd/equipment/weapons/Ranseur\|Ranseur]] (4, 7)                                        | 10 gp   | 1d6     | 2d4     | x3       | —               | 12 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Rhomphaia\|Rhomphaia]] (4)                                       | 15 gp   | 1d6     | 2d4     | x3       | —               | 10 lb.     | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Sansetsukon\|Sansetsukon]] (7)                                   | 8 gp    | 1d8     | 1d10    | 19–20/x2 | —               | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Scythe\|Scythe]] (6)                                             | 18 gp   | 1d6     | 2d4     | x4       | —               | 10 lb.     | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Hooked Spear\|Spear, hooked]] (6)                                | 4 gp    | 1d6     | 1d8     | x3       | 20 ft.          | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Wolf Spear\|Spear, wolf]] (4)                                    | 20 gp   | 1d6     | 1d8     | x3       | —               | 20 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Battle Staff\|Staff, battle]]                                    | 10 gp   | 1d6/1d6 | 1d8/1d8 | x2       | —               | 15 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Claymore\|Sword, claymore]]                                      | 60 gp   | 1d10    | 1d12    | 19-20/x2 | —               | 15 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Ghost Head Sword\|Sword, ghost head]]                            | 80 gp   | 1d8     | 1d10    | 18-20/x2 | —               | 17 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Tepoztopilli\|Tepoztopilli]] (4)                                 | 8 gp    | 1d8     | 1d10    | 19–20/x2 | —               | 8 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Tri-Point Double-Edged Sword\|Tri-Point Double-Edged Sword]] (4) | 12 gp   | 1d8     | 1d10    | x3       | —               | 14 lb.     | Piercing                           |
| _Ranged Weapons_                                                                                  |         |         |         |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Amentum\|Amentum]]                                               | —       | 1d4     | 1d6     | x2       | 50 ft.          | 1 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Atlatl\|Atlatl]]                                                 | 2 gp    | 1d4     | 1d6     | x2       | 50 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Atlatl Dart\|Darts, atlatl]]                                     | 1 gp    | —       | —       | —        | —               | 2 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Double Recurve Bow\|Bow, double recurve]]                        | 120 gp  | 1d6     | 1d8     | x3       | 100 ft.         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Light War Bow\|Bow, light war]]                                  | 45 gp   | 1d4     | 1d6     | x3       | 60 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Chakram\|Chakram]]                                               | 1 gp    | 1d6     | 1d8     | x2       | 30 ft.          | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Hunga Munga\|Hunga Munga]]                                       | 4 gp    | 1d4     | 1d6     | x2       | 15 ft.          | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Jolting Dart\|Jolting dart]]                                     | 100 gp  | 1d3     | 1d4     | x2       | 20 ft.          | 1/2 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Flask Launcher\|Launcher, flask]]                                | 50 gp   | —       | —       | 19-20/x2 | 60 ft.          | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Longbow\|Longbow]]                                               | 75 gp   | 1d6     | 1d8     | x3       | 100 ft.         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Composite Longbow\|Longbow, composite]]                          | 100 gp  | 1d6     | 1d8     | x3       | 110 ft.         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Pilum\|Pilum]]                                                   | 5 gp    | 1d6     | 1d8     | x2       | 20 ft.          | 4 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Poisoned Sand Tube\|Poisoned Sand Tube]]                         | 1 gp    | special | special | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Shortbow\|Shortbow]]                                             | 30 gp   | 1d4     | 1d6     | x3       | 60 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Composite Shortbow\|Shortbow, composite]]                        | 75 gp   | 1d4     | 1d6     | x3       | 70 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                            | 1 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Tube Arrow Shooter\|Tube Arrow Shooter]]                         | 3 gp    | 1d3     | 1d4     | x2       | 40 ft.          | 1/2 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Bamboo Shaft Arrows\|Arrows, bamboo shaft (10)]]                 | 1 gp    | —       | —       | —        | —               | 1/2 lb.    | —                                  |
| _Ammunition_                                                                                      |         |         |         |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Smoke Arrow\|Arrow, smoke]]                                      | 10 gp   | —       | —       | —        | —               | —          | —                                  |
| [[rangoric-srd/equipment/weapons/Alchemical Arrows\|Arrows, alchemical (5)]]                      | 50 gp   | 1       | 1       | x2       | ½ distance      | 1 lb.      | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Axehead Arrows\|Arrows, axehead (20)]]                           | 5 gp    | —       | —       | x2       | Per bow         | 7 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Barbed Arrows\|Arrows, barbed (20)]]                             | 2 gp    | 1d6     | 1d8     | 19-20/x2 | Per bow         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Blunt Arrows\|Arrows, blunt (20)]]                               | 2 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Flight Arrows\|Arrows, flight (20)]]                             | 2 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Grappling Arrows\|Arrows, grappling (5)]]                        | 50 gp   | —       | 1d4     | x2       | ½ distance      | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Hollow Arrows\|Arrows, hollow (20)]]                             | 25 gp   | 1d4     | 1d4     | x2       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Iron-Tipped Distance Arrows\|Arrows, iron-tipped distance (20)]] | 1 gp    | —       | —       | —        | —               | 4 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Ironshod Arrows\|Arrows, ironshod (20)]]                         | 10 gp   | 1d8     | 1d10    | 19-20/x3 | –60 ft.         | 20 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Lung Puncture Arrows\|Arrows, lung puncture (20)]]               | 4 gp    | -1      | -1      | x2       | –20 ft.         | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Penetrating Arrows\|Arrows, penetrating (20)]]                   | 3 gp    | —       | —       | 18-20/x3 | –30 ft.         | 9 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Piercing Arrows\|Arrows, piercing (20)]]                         | 2 gp    | 1d6     | 1d8     | x3       | Per bow         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Sonic Arrows\|Arrows, sonic (5)]]                                | 10 gp   | 1d2     | 1d3     | x2       | Per bow         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Whistling Arrows\|Arrows, whistling (20)]]                       | 2 gp    | —       | —       | —        | —               | 3 lb.      | —                                  |

| Exotic Weapons                                                                                                     | Cost               | Dmg (S)      | Dmg (M)      | Critical | Range Increment | Weight (1) | Type (2)                           |
| ------------------------------------------------------------------------------------------------------------------ | ------------------ | ------------ | ------------ | -------- | --------------- | ---------- | ---------------------------------- |
| _Light Melee Weapons_                                                                                              |                    |              |              |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Aklys\|Aklys]] (6)                                                                | 5 gp               | 1d6          | 1d8          | x2       | 20 ft.          | 2 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Judge's Brush\|Brush, judge’s]]                                                   | 2 gp               | 1d3          | 1d3          | x2       | 10 ft.          | 1/2 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Claw Blades\|Claw blades]]                                                        | 305 gp             | 1d3          | 1d4          | x2       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Ribbon Dagger\|Dagger, ribbon]]                                                   | 1 gp               | 1d2          | 1d3          | x2       | 20 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Triple-Bladed Dagger\|Dagger, triple-bladed]] (7)                                 | 45 gp              | 1d4          | 1d6          | 18-20/x2 | —               | 3 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Dan Bong\|Dan Bong]]                                                              | 1 sp               | 1d2          | 1d3          | 19–20/x2 | 10 ft.          | —          | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Deggar\|Degger]] (7)                                                              | 4 gp               | 1d4          | 1d6          | 19-20/x2 | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Fighting Fan\|Fighting Fan]]                                                      | 5 gp               | 1d3          | 1d4          | x3       | —               | —          | Slashing or piercing               |
| [[rangoric-srd/equipment/weapons/Cat Glove\|Glove, cat]]                                                           | 5 gp               | 1d3          | 1d4          | x2       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Poisoned Hairpin\|Hairpin, poisoned]]                                             | 15 gp              | 1d2          | 1d2          | x2       | —               | 1/10 lb.   | Piercing                           |
| [[rangoric-srd/equipment/weapons/Dwarven Boulder Helmet\|Helmet, dwarven boulder]]                                 | 20 gp              | 1d3          | 1d4          | x2       | —               | 10 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Serrated Horncaps\|Horncaps, serrated]]                                           | 75 gp              | 1d10         | 1d10         | 19-20/x2 | —               | 5 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kama\|Kama]] (6)                                                                  | 2 gp               | 1d4          | 1d6          | x2       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Elven Long Knife\|Knife, elven long]]                                             | 40 gp              | 1d3          | 1d4          | 18-20/x2 | 10 ft.          | 2 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Knuckle Axe\|Knuckle axe]]                                                        | 9 gp               | 1d4          | 1d6          | x3       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Long Lash\|Kobold tail attachment, long lash]] (4)        | 15 gp              | 1d4          | 1d6          | x2       | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Pounder\|Kobold tail attachment, pounder]]                | 1 gp               | 1d6          | 1d8          | x2       | —               | 4 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Razored\|Kobold tail attachment, razored]]                | 3 gp               | 1d6          | 1d8          | 19–20/x2 | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Spiked\|Kobold tail attachment, spiked]]                  | 3 gp               | 1d6          | 1d8          | x3       | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Sweeper\|Kobold tail attachment, sweeper]] (6)            | 7 gp               | 1d4          | 1d6          | x2       | —               | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Madu, Leather\|Madu, leather]]                                                    | 40 gp              | 1d3          | 1d4          | x2       | —               | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Madu, Steel\|Madu, steel]]                                                        | 50 gp              | 1d3          | 1d4          | x2       | —               | 6 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Nunchaku\|Nunchaku]] (7)                                                          | 2 gp               | 1d4          | 1d6          | x2       | —               | 2 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Pata\|Pata]]                                                                      | 14 gp              | 1d4          | 1d6          | x3       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Emei Piercer\|Piercer, emei]]                                                     | 2 gp               | 1d2          | 1d3          | x3       | —               | 1/2 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Quadrens\|Quadrens]]                                                              | 8 gp               | 1d4          | 1d6          | 19–20/x2 | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Sai\|Sai]] (7)                                                                    | 1 gp               | 1d3          | 1d4          | x2       | 10 ft.          | 1 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Scorpion Whip\|Scorpion whip]]                                                    | 5 gp               | 1d3          | 1d4          | x2       | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Siangham\|Siangham]]                                                              | 3 gp               | 1d4          | 1d6          | x2       | —               | 1 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Sica\|Sica]]                                                                      | 10 gp              | 1d4          | 1d6          | x2       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Swordbreaker Dagger\|Swordbreaker Dagger]] (7)                                    | 10 gp              | 1d3          | 1d4          | x2       | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Tekko-Kagi\|Tekko-Kagi]] (7)                                                      | 2 gp per iron claw | 1d2          | 1d3          | x2       | —               | —          | Piercing                           |
| [[rangoric-srd/equipment/weapons/Wakizashi\|Wakizashi]]                                                            | 35 gp              | 1d4          | 1d6          | 18–20/x2 | —               | 2 lb.      | Piercing or slashing               |
| _One-Handed Melee Weapons_                                                                                         |                    |              |              |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Hooked Axe (Gladiator)\|Axe, hooked (gladiator)]] (6, 7)                          | 20 gp              | 1d6          | 1d8          | x3       | —               | 7 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Duck Blade\|Blade, duck]]                                                         | 12 gp              | 1d4          | 1d6          | x3       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Rooster Blade\|Blade, rooster]]                                                   | 16 gp              | 1d4          | 1d6          | x3       | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Bracerblade\|Bracerblade]]                                                        | 20 gp              | 1d3          | 1d4          | x2       | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bladed Buckler\|Buckler, bladed]]                                                 | 20 gp              | 1d4          | 1d6          | x2       | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Buckler-Blade\|Buckler-blade]]                                                    | 30 gp              | 1d3          | 1d4          | x3       | —               | 6 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Scarf Chain\|Chain, scarf]] (6, 7)                                                | 10 gp              | 1d4/1d4      | 1d4/1d4      | x3       | —               | 1 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Chainblade\|Chainblade]] (4)                                                      | 300 gp             | 1d6          | 1d8          | 17-20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Double Flying Claw\|Claw, double flying]] (6, 7)                                  | 18 gp              | 1d8          | 1d10         | x2       | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Falcata\|Falcata]]                                                                | 18 gp              | 1d6          | 1d8          | 19–20/x3 | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Flindbar\|Flindbar]] (6, 7)                                                       | 9 gp               | 1d6          | 1d8          | x2       | —               | 6 lb.      | Bludgeoning and piercing           |
| [[rangoric-srd/equipment/weapons/Battle Gauntlet\|Gauntlet, battle]]                                               | 25 gp              | 1d4          | 1d6          | x2       | —               | 5 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Sword Gauntlet\|Gauntlet, sword]]                                                 | 55 gp              | 1d4          | 1d6          | 19-20/x2 | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Horse Halberd\|Halberd, horse]]                                                   | 5 gp               | 1d4          | 1d6          | x2       | —               | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Hokk\|Hokk]] (6, 7)                                                               | 10 gp              | 1d4          | 1d6          | x3       | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Combat Hook\|Hook, combat]] (6)                                                   | 10 gp              | 1d4          | 1d6          | x3       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Katana\|Katana]]                                                                  | 50 gp              | 1d8          | 1d10         | 19–20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Khopesh\|Khopesh]] (6)                                                            | 20 gp              | 1d6          | 1d8          | 19–20/x2 | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Ox Head Mace\|Mace, ox head]]                                                     | 15 gp              | 1d6          | 1d8          | x3       | —               | 12 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Nine-Section Whip\|Nine-Section Whip]] (6)                                        | 8 gp               | 1d6          | 1d8          | 19–20/x2 | —               | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Rhoka Sword\|Rhoka Sword]]                                                        | 25 gp              | 1d6          | 1d8          | 18–20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Ring Blade\|Ring blade]]                                                          | 25 gp              | 1d4          | 1d6          | x2       | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Snake Ring\|Ring, snake]]                                                         | 14 gp              | 1d4          | 1d4          | 19-20/x2 | —               | 2 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Sawtooth Sabre\|Sawtooth Sabre]]                                                  | 35 gp              | 1d6          | 1d8          | 19–20/x2 | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Shotel\|Shotel]]                                                                  | 30 gp              | 1d6          | 1d8          | x3       | —               | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Elven Light Spear\|Spear, elven light]]                                           | 15 gp              | 1d6          | 1d8          | x2       | 20 ft.          | 4 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Bastard Sword\|Sword, bastard]]                                                   | 35 gp              | 1d8          | 1d10         | 19–20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Rang Blade\|Sword, rang blade]]                                                   | 120 gp             | 1d6          | 1d8          | 19-20/x2 | 30 ft.          | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Tiger Hook Sword\|Sword, tiger hook]] (6, 7)                                      | 15 gp              | 1d4          | 1d6          | 19-20/x2 | —               | 3 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Unicorn Horn Sword\|Sword, unicorn horn]]                                         | 15 gp              | 1d4          | 1d6          | 19-20/x2 | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Taiaha\|Taiaha]] (5)                                                              | 10 gp              | 1d8/1d4      | 1d10/1d6     | x2/x3    | —               | 8 lb.      | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Temple Sword\|Temple Sword]] (6)                                                  | 30 gp              | 1d6          | 1d8          | 19–20/x2 | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Terbutje, Great\|Terbutje, great]]                                                | 12 gp              | 1d8          | 1d10         | 19–20/x2 | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Urumi\|Urumi]]                                                                    | 30 gp              | 1d6          | 1d8          | 18–20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Wahaika\|Wahaika]] (7)                                                            | 3 gp               | 1d4          | 1d6          | x2       | 10 ft.          | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Dwarven Waraxe\|Waraxe, dwarven]]                                                 | 30 gp              | 1d8          | 1d10         | x3       | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Dwarven Double Waraxe\|Waraxe, dwarven double]]                                   | 60 gp              | 1d8          | 1d10         | x3       | —               | 12 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Wind and Fire Wheel\|Wheel, wind and fire]]                                       | 16 gp              | 1d4          | 1d6          | x3       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Whip\|Whip]] (4, 6, 7)                                                            | 1 gp               | 1d2 (3)      | 1d3 (3)      | x2       | —               | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Manticore Tail Whip\|Whip, manticore tail]] (4, 6, 7)                             | 50 gp              | 1d3 + poison | 1d3 + poison | 19-20/x2 | 10 ft. (max)    | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Training Whip\|Whip, training]] (4, 6, 7)                                         | 5 gp               | 1d2 (3)      | 1d3 (3)      | x2       | —               | 2 lb.      | Slashing                           |
| _Two-Handed Melee Weapons_                                                                                         |                    |              |              |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Battering Axe\|Axe, battering]]                                                   | 200 gp             | —            | 3d6          | x3       | —               | 40 lb.     | Piercing and slashing              |
| [[rangoric-srd/equipment/weapons/Bloodaxe\|Axe, bloodaxe]]                                                         | 50 gp              | 1d12         | 2d8          | x3       | —               | 20 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Chained Axe\|Axe, chained]] (6, 7)                                                | 15 gp              | 1d6          | 1d8          | x3       | —               | 15 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Crushing Axe\|Axe, crushing]] (5)                                                 | 75 gp              | 1d6/1d6      | 1d8/1d8      | x3/x2    | —               | 25 lb.     | Bludgeoning and slashing           |
| [[rangoric-srd/equipment/weapons/Double-Chained Axe\|Axe, double-chained]] (6, 7)                                  | 30 gp              | 1d6/1d6      | 1d8/1d8      | x3       | —               | 20 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Double-Headed Axe\|Axe, double-headed]]                                           | 40 gp              | 1d8          | 1d10         | x3       | —               | 15 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Elephant Axe\|Axe, elephant]] (4)                                                 | 40 gp              | —            | 1d12         | x4       | —               | 25 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Hooked Axe\|Axe, hooked]] (6)                                                     | 35 gp              | 1d6          | 1d8          | x3       | —               | 15 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Orc Double Axe\|Axe, orc double]] (5)                                             | 60 gp              | 1d6/1d6      | 1d8/1d8      | x3       | —               | 15 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Axe-Hammer\|Axe-Hammer]]                                                          | 55 gp              | 1d6/1d6      | 1d8/1d8      | x3       | —               | 8 lb.      | Bludgeoning and slashing           |
| [[rangoric-srd/equipment/weapons/Dwarven Battlehammer\|Battlehammer, dwarven]]                                     | 40 gp              | 1d8          | 1d10         | x3       | —               | 20 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Water Parting Blade\|Blade, water parting]]                                       | 12 gp              | 1d4          | 1d6          | 19-20/x2 | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bladeharp\|Bladeharp]] (5)                                                        | 150 gp             | 1d6/1d6      | 1d8/1d8      | 19-20/x2 | —               | 20 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Bladestaff\|Bladestaff]]                                                          | 20 gp              | 1d4/1d6      | 1d6/2d4      | x2       | —               | 8 lb.      | Bludgeoning or slashing            |
| [[rangoric-srd/equipment/weapons/Bo Staff\|Bo Staff]] (5)                                                          | 1 gp               | 1d4/1d4      | 1d6/1d6      | x2       | —               | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Chain Spear\|Chain Spear]] (5, 6)                                                 | 15 gp              | 1d4/1d4      | 1d6/1d6      | x2       | —               | 13 lb.     | Piercing and slashing              |
| [[rangoric-srd/equipment/weapons/Balled Chain\|Chain, balled]] (5, 6, 7)                                           | 20 gp              | 1d6/1d6      | 1d8/1d8      | x2       | —               | 18 lb.     | Bludgeoning and piercing           |
| [[rangoric-srd/equipment/weapons/Dragon Head Chain\|Chain, dragon head]] (6, 7)                                    | 10 gp              | 1d4/1d4      | 1d4/1d4      | x2       | —               | 3 lb.      | Bludgeoning or piercing            |
| [[rangoric-srd/equipment/weapons/Spiked Chain\|Chain, spiked]] (4, 6, 7)                                           | 25 gp              | 1d6          | 2d4          | x2       | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Elven Curve Blade\|Curve blade, elven]]                                           | 80 gp              | 1d8          | 1d10         | 18–20/x2 | —               | 7 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Dire Flail\|Flail, dire]] (5, 6, 7)                                               | 90 gp              | 1d6/1d6      | 1d8/1d8      | x2       | —               | 10 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Hook Flail\|Flail, hook]] (6, 7)                                                  | 15 gp              | 1d6          | 1d8          | 19-20/x2 | —               | 20 lb.     | Bludgeoning or slashing            |
| [[rangoric-srd/equipment/weapons/Flying Blade\|Flying blade]] (4)                                                  | 40 gp              | 1d10         | 1d12         | x3       | —               | 12 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Flying Weight\|Flying weight]] (4, 6, 7)                                          | 5 gp               | 1d4          | 1d6          | 19-20/x2 | 10 ft.          | 1-1/2 lb.  | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Gnome Hooked Hammer\|Hammer, gnome hooked]] (5, 6)                                | 20 gp              | 1d6/1d4      | 1d8/1d6      | x3/x4    | —               | 6 lb.      | Bludgeoning and piercing           |
| [[rangoric-srd/equipment/weapons/Nine Teeth Hook\|Hook, nine teeth]] (6, 7)                                        | 18 gp              | 1d4          | 1d6          | x3       | —               | 3 lb.      | Piercing or slashing               |
| [[rangoric-srd/equipment/weapons/Double-Chained Kama\|Kama, double-chained]] (4, 5, 6, 7)                          | 8 gp               | 1d4/1d4      | 1d6/1d6      | x2       | —               | 4 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Double Walking Stick Katana\|Katana, double walking stick]] (5)                   | 50 gp              | 1d4/1d4      | 1d6/1d6      | 19–20/x2 | —               | 6 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Kusarigama\|Kusarigama]] (4, 5, 6)                                                | 12 gp              | 1d2/1d4      | 1d3/1d6      | x2       | —               | 3 lb.      | Slashing or bludgeoning            |
| [[rangoric-srd/equipment/weapons/Kyoketsu Shoge\|Kyoketsu Shoge]] (4, 7)                                           | 6 gp               | 1d3          | 1d4          | x2       | 20 ft.          | 1 lb.      | Bludgeoning, slashing, or piercing |
| [[rangoric-srd/equipment/weapons/Sky Lance\|Lance, sky]]                                                           | 1,060 gp           | 1d10         | 1d12         | x3       | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Dwarven Longaxe\|Longaxe, dwarven]] (4)                                           | 50 gp              | 1d10         | 1d12         | x3       | —               | 14 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Dwarven Longhammer\|Longhammer, dwarven]] (4)                                     | 70 gp              | 1d10         | 2d6          | x3       | —               | 20 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Double Mace\|Mace, double]] (5)                                                   | 70 gp              | 1d6/1d6      | 1d8/1d8      | x2       | —               | 22 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Mancatcher\|Mancatcher]] (4)                                                      | 15 gp              | 1            | 1d2          | —        | —               | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Dwarven Charge Breaker Pike\|Pike, dwarven charge breaker]] (4)                   | 70 gp              | 2d4          | 2d4          | x3       | —               | 1 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm\|Polearm, heaven lotus phoenix tail]] (4, 5)    | 150 gp             | 1d6/1d6      | 1d8/1d8      | x3       | 20 ft.          | 11 lb.     | Piercing and slashing              |
| [[rangoric-srd/equipment/weapons/Horse Hacking Polearm\|Polearm, horse hacking]] (5)                               | 30 gp              | 1d4/1d3      | 1d6/1d4      | x2       | —               | 8 lb.      | Bludgeoning and slashing           |
| [[rangoric-srd/equipment/weapons/Pen Polearm\|Polearm, pen]] (4)                                                   | 15 gp              | 1d4          | 1d6          | 18-20/x2 | —               | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Four-Section Sickle\|Sickle, four section]] (6, 7)                                | 12 gp              | 1d6          | 2d4          | x3       | —               | 11 lb.     | Bludgeoning or slashing            |
| [[rangoric-srd/equipment/weapons/Slave Catcher\|Slave catcher]] (5, 6, 7)                                          | 25 gp              | 1d3/1d3      | 1d4/1d4      | x2       | 15 ft.          | 8 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Monk's Spade\|Spade, monk’s]] (5, 6, 7)                                           | 30 gp              | 1d8/1d6      | 1d10/2d4     | x2       | —               | 11 lb.     | Bludgeoning, piercing, or slashing |
| [[rangoric-srd/equipment/weapons/Bane Spear\|Spear, bane]] (5)                                                     | 50 gp              | 1d6/1d6      | 1d8/1d8      | x3/x2    | 20 ft.          | 7 lb.      | Bludgeoning and piercing           |
| [[rangoric-srd/equipment/weapons/Double-Headed Spear\|Spear, double-headed]]                                       | 5 gp               | 1d6/1d6      | 1d8/1d8      | x3       | 20 ft.          | 6 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Jump Spear\|Spear, jump]]                                                         | 8 gp               | 1d6          | 1d8          | x3       | —               | 7 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Meteor Hammer\|Stone, meteor hammer]] (4, 5, 6)                                   | 10 gp              | 1d6          | 1d8          | x2       | —               | 10 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Mother and Son Hammer\|Stone, mother and son hammer]] (4, 5, 6, 7)                | 7 gp               | 1d6/1d6      | 1d8/1d8      | 19-20/x2 | —               | 7 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Cicada Wing Sword\|Sword, cicada wing]] (5)                                       | 120 gp             | 1d4/1d4      | 1d6/1d6      | 19-20/x2 | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Double Short Sword\|Sword, double short]] (5)                                     | 30 gp              | 1d4/1d4      | 1d6/1d6      | 19-20/x2 | —               | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Double-Bladed Sword\|Sword, double-bladed]]                                       | 60 gp              | 1d8          | 1d10         | 19-20/x2 | —               | 8 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Executioner's Sword\|Sword, executioner’s]]                                       | 75 gp              | 1d10         | 1d12         | x4       | —               | 18 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Heaven and Earth, Sun and Moon Sword\|Sword, heaven and earth, sun and moon]] (5) | 120 gp             | 1d4/1d4      | 1d6/1d6      | 19-20/x2 | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Pole Sword\|Sword, pole]] (6)                                                     | 10 gp              | 1d6          | 1d8          | 19-20/x2 | 5 ft.           | 5 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Ribbon Sword\|Sword, ribbon]] (6, 7)                                              | 15 gp              | 1d6          | 1d8          | x3       | —               | 3 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Seven-Branched Sword\|Sword, seven-branched]] (7)                                 | 50 gp              | 1d8          | 1d10         | x3       | —               | 7 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Two-Bladed Sword\|Sword, two-bladed]] (5)                                         | 100 gp             | 1d6/1d6      | 1d8/1d8      | 19–20/x2 | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/War Cleaver\|Sword, war cleaver]]                                                 | 50 gp              | 2d3          | 2d4          | 19-20/x2 | —               | 10 lb.     | Slashing                           |
| [[rangoric-srd/equipment/weapons/Tetsubo\|Tetsubo]]                                                                | 20 gp              | 1d8          | 1d10         | x4       | —               | 10 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Dwarven Urgrosh\|Urgrosh, dwarven]] (5)                                           | 50 gp              | 1d6/1d4      | 1d8/1d6      | x3       | —               | 12 lb.     | Slashing or piercing               |
| [[rangoric-srd/equipment/weapons/War Maul\|Warhammer, war maul]]                                                   | 75 gp              | 1d12         | 2d8          | x3       | —               | 30 lb.     | Bludgeoning                        |
| _Ranged Weapons_                                                                                                   |                    |              |              |          |                 |            |                                    |
| [[rangoric-srd/equipment/weapons/Mini Blowgun\|Blowgun, mini]]                                                     | 5 sp               | —            | —            | —        | 10 ft.          | 0.3 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Blowgun Darts\|Darts, blowgun (10)]]                                              | 5 sp               | —            | —            | —        | —               | —          | —                                  |
| [[rangoric-srd/equipment/weapons/Bolas\|Bolas]] (6)                                                                | 5 gp               | 1d3 (3)      | 1d4 (3)      | x2       | 10 ft.          | 2 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Boomerang\|Boomerang]]                                                            | 3 gp               | 1d4          | 1d6          | x2       | 30 ft.          | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Dueling Cloak\|Cloak, dueling]]                                                   | 15 gp              | —            | —            | —        | 10 ft.          | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Dual Crossbow\|Crossbow, dual]]                                                   | 150 gp             | 1d6          | 1d8          | 19-20/x2 | 80 ft.          | 9 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Crossbow Bolts\|Bolts, crossbow (10)]]                                            | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Hand Crossbow\|Crossbow, hand]]                                                   | 100 gp             | 1d3          | 1d4          | 19–20/x2 | 30 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Hand Crossbow Bolts\|Bolts (10)]]                                                 | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Heavy Slaver's Crossbow\|Crossbow, heavy slaver's]]                               | 400 gp             | 1d6          | 1d8          | 19–20/x2 | 80 ft.          | 12 lb.     | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Bolas Bolts\|Bolas bolt]]                                                         | 20 gp              | —            | —            | —        | —               | 4 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Light Slaver's Crossbow\|Crossbow, light slaver's]]                               | 250 gp             | 1d3          | 1d4          | 19–20/x2 | 40 ft.          | 6 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Bolas Bolts\|Bolas bolt]]                                                         | 20 gp              | —            | —            | —        | —               | 4 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Repeating Hand Crossbow\|Crossbow, repeating hand]]                               | 350 gp             | 1d3          | 1d4          | 19-20/x2 | 30 ft.          | 4 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/3-Bolt Clip\|3-bolt clip (3 bolts)]]                                              | 5 sp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/5-Bolt Clip\|5-bolt clip (5 bolts)]]                                              | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/10-Bolt Clip\|10-bolt clip (10 bolts)]]                                           | 2 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Heavy Repeating Crossbow\|Crossbow, repeating heavy]]                             | 400 gp             | 1d8          | 1d10         | 19–20/x2 | 120 ft.         | 12 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Repeating Crossbow Bolts\|Bolts (5)]]                                             | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Light Repeating Crossbow\|Crossbow, repeating light]]                             | 250 gp             | 1d6          | 1d8          | 19–20/x2 | 80 ft.          | 6 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Repeating Crossbow Bolts\|Bolts (5)]]                                             | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Triple-Threat Crossbow\|Crossbow, triple-threat]]                                 | 80 gp              | 1d8          | 1d10         | 19-20/x2 | 100 ft.         | 15 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Triple-Threat Crossbow Bolts\|Bolts (12)]]                                        | 3 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Double Crossbow\|Double Crossbow]]                                                | 300 gp             | 1d6          | 1d8          | 19–20/x2 | 80 ft.          | 18 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Crossbow Bolts\|Bolts, crossbow (10)]]                                            | 1 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Flutegun\|Flutegun]]                                                              | 15 gp              | —            | —            | —        | 30 ft.          | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Greatbow\|Greatbow]]                                                              | 250 gp             | 1d8          | 1d10         | x3       | 90 ft.          | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Composite Greatbow\|Greatbow, composite]]                                         | 325 gp             | 1d8          | 1d10         | x3       | 100 ft.         | 5 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Harpoon\|Harpoon]]                                                                | 100 gp             | 1d10         | 1d12         | 19-20/x2 | 60 ft.          | 15 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Harpoon Spear\|Harpoon spear]]                                                    | 5 gp               | —            | —            | —        | —               | 5 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Kestros\|Kestros]]                                                                | 1 gp               | 1d6          | 1d8          | x3       | 50 ft.          | 1 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Kestros Dart\|Darts, kestros (10)]]                                               | 5 gp               | —            | —            | —        | —               | 5 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Lasso\|Lasso]]                                                                    | 1 sp               | —            | —            | —        | —               | 5 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Razor Disk Launcher\|Launcher, razor disk]]                                       | 1 gp               | 1d8          | 1d10         | 19-20/x2 | 30 ft.          | 2 lb.      | Slashing                           |
| [[rangoric-srd/equipment/weapons/Razor Disks\|Razor disk (5)]]                                                     | 5 gp               | —            | —            | —        | —               | 1 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Horse Archer's Longbow\|Longbow, horse archer’s]]                                 | 135 gp             | 1d6          | 1d8          | x3       | 120 ft.         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Horse Archer's Composite Longbow\|Longbow, horse archer’s composite]]             | 160 gp             | 1d6          | 1d8          | x3       | 130 ft.         | 3 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Net\|Net]]                                                                        | 20 gp              | —            | —            | —        | 10 ft.          | 6 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Rope Dart\|Rope Dart]]                                                            | 1 gp               | 1d3          | 1d4          | x2       | 20 ft.          | —          | Piercing                           |
| [[rangoric-srd/equipment/weapons/Horse Archer's Shortbow\|Shortbow, horse archer’s]]                               | 90 gp              | 1d4          | 1d6          | x3       | 80 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Horse Archer's Composite Shortbow\|Shortbow, horse archer’s composite]]           | 135 gp             | 1d4          | 1d6          | x3       | 90 ft.          | 2 lb.      | Piercing                           |
| [[rangoric-srd/equipment/weapons/Arrows\|Arrows (20)]]                                                             | 1 gp               | —            | —            | —        | —               | 3 lb.      | —                                  |
| [[rangoric-srd/equipment/weapons/Shuriken\|Shuriken (5)]]                                                          | 1 gp               | 1            | 1d2          | x2       | 10 ft.          | 1/2 lb.    | Piercing                           |
| [[rangoric-srd/equipment/weapons/Halfling Sling Staff\|Sling Staff, halfling]]                                     | 20 gp              | 1d6          | 1d8          | x3       | 80 ft.          | 3 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Halfling Slingstick\|Slingstick, halfling]]                                       | 10 gp              | 1d4          | 1d4          | x2       | 50 ft.          | 1 lb.      | Bludgeoning                        |
| [[rangoric-srd/equipment/weapons/Snag Net\|Snag net]] (6)                                                          | 30 gp              | —            | —            | —        | 10 ft.          | 10 lb.     | Piercing                           |
| [[rangoric-srd/equipment/weapons/Throwing Shield\|Throwing shield]] (6)                                            | +50 gp             | 1d4          | 1d6          | x2       | 20 ft.          | —          | Bludgeoning                        |

1 _Weight figures are for Medium weapons. A Small weapon weighs half as much, and a Large weapon weighs twice as much._

2 _When two types are given, the weapon is both types if the entry specifies “and,” or either type (player’s choice at time of attack) if the entry specifies “or.”_

3 _The weapon deals nonlethal damage rather than lethal damage._

4 _Reach weapon._

5 _Double weapon._

6 _Can be used to make trip attacks._

7 _Disarm weapon._

%% end generated %%

Weapons found on Table: Weapons that have special options for the wielder (“you”) are described below. Splash weapons are described under Special Substances and Items.

%% generated: weapon descriptions %%

![[rangoric-srd/equipment/weapons/Aklys]]

![[rangoric-srd/equipment/weapons/Amentum]]

![[rangoric-srd/equipment/weapons/Angon]]

![[rangoric-srd/equipment/weapons/Smoke Arrow]]

![[rangoric-srd/equipment/weapons/Arrows]]

![[rangoric-srd/equipment/weapons/Alchemical Arrows]]

![[rangoric-srd/equipment/weapons/Axehead Arrows]]

![[rangoric-srd/equipment/weapons/Bamboo Shaft Arrows]]

![[rangoric-srd/equipment/weapons/Barbed Arrows]]

![[rangoric-srd/equipment/weapons/Blunt Arrows]]

![[rangoric-srd/equipment/weapons/Flight Arrows]]

![[rangoric-srd/equipment/weapons/Grappling Arrows]]

![[rangoric-srd/equipment/weapons/Hollow Arrows]]

![[rangoric-srd/equipment/weapons/Iron-Tipped Distance Arrows]]

![[rangoric-srd/equipment/weapons/Ironshod Arrows]]

![[rangoric-srd/equipment/weapons/Lung Puncture Arrows]]

![[rangoric-srd/equipment/weapons/Penetrating Arrows]]

![[rangoric-srd/equipment/weapons/Piercing Arrows]]

![[rangoric-srd/equipment/weapons/Sonic Arrows]]

![[rangoric-srd/equipment/weapons/Whistling Arrows]]

![[rangoric-srd/equipment/weapons/Atlatl]]

![[rangoric-srd/equipment/weapons/Bloodaxe]]

![[rangoric-srd/equipment/weapons/Chained Axe]]

![[rangoric-srd/equipment/weapons/Crushing Axe]]

![[rangoric-srd/equipment/weapons/Double-Chained Axe]]

![[rangoric-srd/equipment/weapons/Double-Headed Axe]]

![[rangoric-srd/equipment/weapons/Elephant Axe]]

![[rangoric-srd/equipment/weapons/Hooked Axe]]

![[rangoric-srd/equipment/weapons/Hooked Axe (Gladiator)]]

![[rangoric-srd/equipment/weapons/Orc Double Axe]]

![[rangoric-srd/equipment/weapons/Throwing Axe]]

![[rangoric-srd/equipment/weapons/Widowmaker Axe]]

![[rangoric-srd/equipment/weapons/Axe-Hammer]]

![[rangoric-srd/equipment/weapons/Basket-Hilted Backsword]]

![[rangoric-srd/equipment/weapons/Bardiche]]

![[rangoric-srd/equipment/weapons/Battle Aspergillum]]

![[rangoric-srd/equipment/weapons/Battleaxe]]

![[rangoric-srd/equipment/weapons/Dwarven Battlehammer]]

![[rangoric-srd/equipment/weapons/Bayonet]]

![[rangoric-srd/equipment/weapons/Bec de Corbin]]

![[rangoric-srd/equipment/weapons/Bill]]

![[rangoric-srd/equipment/weapons/Duck Blade]]

![[rangoric-srd/equipment/weapons/Fanged Blade]]

![[rangoric-srd/equipment/weapons/Rooster Blade]]

![[rangoric-srd/equipment/weapons/Water Parting Blade]]

![[rangoric-srd/equipment/weapons/Bladeharp]]

![[rangoric-srd/equipment/weapons/Bladestaff]]

![[rangoric-srd/equipment/weapons/Blowgun]]

![[rangoric-srd/equipment/weapons/Mini Blowgun]]

![[rangoric-srd/equipment/weapons/Bo Staff]]

![[rangoric-srd/equipment/weapons/Boar Spear]]

![[rangoric-srd/equipment/weapons/Bolas]]

![[rangoric-srd/equipment/weapons/Bolas Bolts]]

![[rangoric-srd/equipment/weapons/Hollow Crossbow Bolts]]

![[rangoric-srd/equipment/weapons/Hand Crossbow Bolts]]

![[rangoric-srd/equipment/weapons/Repeating Crossbow Bolts]]

![[rangoric-srd/equipment/weapons/Crossbow Bolts]]

![[rangoric-srd/equipment/weapons/Heartstake Bolts]]

![[rangoric-srd/equipment/weapons/Boomerang]]

![[rangoric-srd/equipment/weapons/Double Recurve Bow]]

![[rangoric-srd/equipment/weapons/Light War Bow]]

![[rangoric-srd/equipment/weapons/Bracerblade]]

![[rangoric-srd/equipment/weapons/Brass Knuckles]]

![[rangoric-srd/equipment/weapons/Nine-Ring Broadsword]]

![[rangoric-srd/equipment/weapons/Judge's Brush]]

![[rangoric-srd/equipment/weapons/Bladed Buckler]]

![[rangoric-srd/equipment/weapons/Buckler-Blade]]

![[rangoric-srd/equipment/weapons/Sling Bullets]]

![[rangoric-srd/equipment/weapons/Spiked Bullets]]

![[rangoric-srd/equipment/weapons/Bushknife]]

![[rangoric-srd/equipment/weapons/Butterfly Sword]]

![[rangoric-srd/equipment/weapons/Cestus]]

![[rangoric-srd/equipment/weapons/Chain Spear]]

![[rangoric-srd/equipment/weapons/Balled Chain]]

![[rangoric-srd/equipment/weapons/Dragon Head Chain]]

![[rangoric-srd/equipment/weapons/Ladies' Chain]]

![[rangoric-srd/equipment/weapons/Scarf Chain]]

![[rangoric-srd/equipment/weapons/Spiked Chain]]

![[rangoric-srd/equipment/weapons/Chainblade]]

![[rangoric-srd/equipment/weapons/Chakram]]

![[rangoric-srd/equipment/weapons/Claw Blades]]

![[rangoric-srd/equipment/weapons/Double Flying Claw]]

![[rangoric-srd/equipment/weapons/Fighting Claw]]

![[rangoric-srd/equipment/weapons/Zhua Claw]]

![[rangoric-srd/equipment/weapons/Claws of the Weasel]]

![[rangoric-srd/equipment/weapons/Heavy Cleaver]]

![[rangoric-srd/equipment/weapons/Dueling Cloak]]

![[rangoric-srd/equipment/weapons/Club]]

![[rangoric-srd/equipment/weapons/Wolf Teeth Club]]

![[rangoric-srd/equipment/weapons/Iron Comb]]

![[rangoric-srd/equipment/weapons/Dual Crossbow]]

![[rangoric-srd/equipment/weapons/Hand Crossbow]]

![[rangoric-srd/equipment/weapons/Heavy Crossbow]]

![[rangoric-srd/equipment/weapons/Heavy Slaver's Crossbow]]

![[rangoric-srd/equipment/weapons/Light Crossbow]]

![[rangoric-srd/equipment/weapons/Light Slaver's Crossbow]]

![[rangoric-srd/equipment/weapons/Repeating Hand Crossbow]]

![[rangoric-srd/equipment/weapons/Heavy Repeating Crossbow]]

![[rangoric-srd/equipment/weapons/Light Repeating Crossbow]]

![[rangoric-srd/equipment/weapons/Triple-Threat Crossbow]]

![[rangoric-srd/equipment/weapons/Monk's Cudgel]]

![[rangoric-srd/equipment/weapons/Elven Curve Blade]]

![[rangoric-srd/equipment/weapons/Dagger]]

![[rangoric-srd/equipment/weapons/Beak Dagger]]

![[rangoric-srd/equipment/weapons/Leeching Dagger]]

![[rangoric-srd/equipment/weapons/Punching Dagger]]

![[rangoric-srd/equipment/weapons/Ribbon Dagger]]

![[rangoric-srd/equipment/weapons/Ta Mo Dagger]]

![[rangoric-srd/equipment/weapons/Triple-Bladed Dagger]]

![[rangoric-srd/equipment/weapons/Dan Bong]]

![[rangoric-srd/equipment/weapons/Dart]]

![[rangoric-srd/equipment/weapons/Atlatl Dart]]

![[rangoric-srd/equipment/weapons/Blowgun Darts]]

![[rangoric-srd/equipment/weapons/Kestros Dart]]

![[rangoric-srd/equipment/weapons/Deggar]]

![[rangoric-srd/equipment/weapons/Dirk]]

![[rangoric-srd/equipment/weapons/Dogslicer]]

![[rangoric-srd/equipment/weapons/Double Chicken Saber]]

![[rangoric-srd/equipment/weapons/Double Crossbow]]

![[rangoric-srd/equipment/weapons/Dragon Whisker Fork]]

![[rangoric-srd/equipment/weapons/Earth Breaker]]

![[rangoric-srd/equipment/weapons/Falcata]]

![[rangoric-srd/equipment/weapons/Falchion]]

![[rangoric-srd/equipment/weapons/Fighting Fan]]

![[rangoric-srd/equipment/weapons/Flail]]

![[rangoric-srd/equipment/weapons/Dire Flail]]

![[rangoric-srd/equipment/weapons/Heavy Flail]]

![[rangoric-srd/equipment/weapons/Hook Flail]]

![[rangoric-srd/equipment/weapons/Flindbar]]

![[rangoric-srd/equipment/weapons/Iron Flute]]

![[rangoric-srd/equipment/weapons/Flutegun]]

![[rangoric-srd/equipment/weapons/Flying Blade]]

![[rangoric-srd/equipment/weapons/Flying Weight]]

![[rangoric-srd/equipment/weapons/Tiger Fork]]

![[rangoric-srd/equipment/weapons/War Fork]]

![[rangoric-srd/equipment/weapons/Gae Bolga]]

![[rangoric-srd/equipment/weapons/Gaff]]

![[rangoric-srd/equipment/weapons/Wire Garrote]]

![[rangoric-srd/equipment/weapons/Gauntlet]]

![[rangoric-srd/equipment/weapons/Battle Gauntlet]]

![[rangoric-srd/equipment/weapons/Spiked Gauntlet]]

![[rangoric-srd/equipment/weapons/Sword Gauntlet]]

![[rangoric-srd/equipment/weapons/Gladius]]

![[rangoric-srd/equipment/weapons/Glaive]]

![[rangoric-srd/equipment/weapons/Glaive-Guisarme]]

![[rangoric-srd/equipment/weapons/Cat Glove]]

![[rangoric-srd/equipment/weapons/Greataxe]]

![[rangoric-srd/equipment/weapons/Greatbow]]

![[rangoric-srd/equipment/weapons/Composite Greatbow]]

![[rangoric-srd/equipment/weapons/Greatclub]]

![[rangoric-srd/equipment/weapons/Greatsword]]

![[rangoric-srd/equipment/weapons/Angel's Blade]]

![[rangoric-srd/equipment/weapons/Weighted Greatsword]]

![[rangoric-srd/equipment/weapons/Guisarme]]

![[rangoric-srd/equipment/weapons/Gutblade]]

![[rangoric-srd/equipment/weapons/Poisoned Hairpin]]

![[rangoric-srd/equipment/weapons/Halberd]]

![[rangoric-srd/equipment/weapons/Horse Halberd]]

![[rangoric-srd/equipment/weapons/Double Hammer]]

![[rangoric-srd/equipment/weapons/Gnome Hooked Hammer]]

![[rangoric-srd/equipment/weapons/Golden Melon Hammer]]

![[rangoric-srd/equipment/weapons/Light Hammer]]

![[rangoric-srd/equipment/weapons/Handaxe]]

![[rangoric-srd/equipment/weapons/Harpoon]]

![[rangoric-srd/equipment/weapons/Dwarven Boulder Helmet]]

![[rangoric-srd/equipment/weapons/Hokk]]

![[rangoric-srd/equipment/weapons/Combat Hook]]

![[rangoric-srd/equipment/weapons/Nine Teeth Hook]]

![[rangoric-srd/equipment/weapons/Hooked Lance]]

![[rangoric-srd/equipment/weapons/Serrated Horncaps]]

![[rangoric-srd/equipment/weapons/Horsechopper]]

![[rangoric-srd/equipment/weapons/Hunga Munga]]

![[rangoric-srd/equipment/weapons/Iron Brush]]

![[rangoric-srd/equipment/weapons/Javelin]]

![[rangoric-srd/equipment/weapons/Star-Bite Javelin]]

![[rangoric-srd/equipment/weapons/Jolting Dart]]

![[rangoric-srd/equipment/weapons/Jutte]]

![[rangoric-srd/equipment/weapons/Kama]]

![[rangoric-srd/equipment/weapons/Double-Chained Kama]]

![[rangoric-srd/equipment/weapons/Katana]]

![[rangoric-srd/equipment/weapons/Double Walking Stick Katana]]

![[rangoric-srd/equipment/weapons/Kerambit]]

![[rangoric-srd/equipment/weapons/Kestros]]

![[rangoric-srd/equipment/weapons/Khopesh]]

![[rangoric-srd/equipment/weapons/Black Knife]]

![[rangoric-srd/equipment/weapons/Elven Long Knife]]

![[rangoric-srd/equipment/weapons/Push Knife]]

![[rangoric-srd/equipment/weapons/Throwing Knife]]

![[rangoric-srd/equipment/weapons/Knuckle Axe]]

![[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Long Lash]]

![[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Pounder]]

![[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Razored]]

![[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Spiked]]

![[rangoric-srd/equipment/weapons/Kobold Tail Attachment, Sweeper]]

![[rangoric-srd/equipment/weapons/Kukri]]

![[rangoric-srd/equipment/weapons/Kusarigama]]

![[rangoric-srd/equipment/weapons/Kyoketsu Shoge]]

![[rangoric-srd/equipment/weapons/Lance]]

![[rangoric-srd/equipment/weapons/Sky Lance]]

![[rangoric-srd/equipment/weapons/Lasso]]

![[rangoric-srd/equipment/weapons/Flask Launcher]]

![[rangoric-srd/equipment/weapons/Razor Disk Launcher]]

![[rangoric-srd/equipment/weapons/Dwarven Longaxe]]

![[rangoric-srd/equipment/weapons/Longbow]]

![[rangoric-srd/equipment/weapons/Composite Longbow]]

![[rangoric-srd/equipment/weapons/Horse Archer's Longbow]]

![[rangoric-srd/equipment/weapons/Horse Archer's Composite Longbow]]

![[rangoric-srd/equipment/weapons/Dwarven Longhammer]]

![[rangoric-srd/equipment/weapons/Longspear]]

![[rangoric-srd/equipment/weapons/Longsword]]

![[rangoric-srd/equipment/weapons/Lucerne Hammer]]

![[rangoric-srd/equipment/weapons/Lungchuan Tamo]]

![[rangoric-srd/equipment/weapons/Chained Mace]]

![[rangoric-srd/equipment/weapons/Double Mace]]

![[rangoric-srd/equipment/weapons/Heavy Mace]]

![[rangoric-srd/equipment/weapons/Light Mace]]

![[rangoric-srd/equipment/weapons/Ox Head Mace]]

![[rangoric-srd/equipment/weapons/Two-Handed Mace]]

![[rangoric-srd/equipment/weapons/Machete]]

![[rangoric-srd/equipment/weapons/Madu, Leather]]

![[rangoric-srd/equipment/weapons/Madu, Steel]]

![[rangoric-srd/equipment/weapons/Mancatcher]]

![[rangoric-srd/equipment/weapons/Mattock]]

![[rangoric-srd/equipment/weapons/Bladed Maul]]

![[rangoric-srd/equipment/weapons/Ogre Maul]]

![[rangoric-srd/equipment/weapons/Mere Club]]

![[rangoric-srd/equipment/weapons/Morningstar]]

![[rangoric-srd/equipment/weapons/Naginata]]

![[rangoric-srd/equipment/weapons/Net]]

![[rangoric-srd/equipment/weapons/Nine-Section Whip]]

![[rangoric-srd/equipment/weapons/Nodachi]]

![[rangoric-srd/equipment/weapons/Nunchaku]]

![[rangoric-srd/equipment/weapons/Ogre Hook]]

![[rangoric-srd/equipment/weapons/Pata]]

![[rangoric-srd/equipment/weapons/Heavy Pick]]

![[rangoric-srd/equipment/weapons/Light Pick]]

![[rangoric-srd/equipment/weapons/Extended Rafter's Pick]]

![[rangoric-srd/equipment/weapons/Rafter's Pick]]

![[rangoric-srd/equipment/weapons/Emei Piercer]]

![[rangoric-srd/equipment/weapons/Pike]]

![[rangoric-srd/equipment/weapons/Dwarven Charge Breaker Pike]]

![[rangoric-srd/equipment/weapons/Pilam]]

![[rangoric-srd/equipment/weapons/Pilum]]

![[rangoric-srd/equipment/weapons/Iron Pipe]]

![[rangoric-srd/equipment/weapons/Poisoned Sand Tube]]

![[rangoric-srd/equipment/weapons/Gold Coin Spade]]

![[rangoric-srd/equipment/weapons/Great Poleaxe]]

![[rangoric-srd/equipment/weapons/Heaven Lotus Phoenix Tail Polearm]]

![[rangoric-srd/equipment/weapons/Horse Hacking Polearm]]

![[rangoric-srd/equipment/weapons/Pen Polearm]]

![[rangoric-srd/equipment/weapons/Poleaxe]]

![[rangoric-srd/equipment/weapons/Quadrens]]

![[rangoric-srd/equipment/weapons/Quarterstaff]]

![[rangoric-srd/equipment/weapons/Rake]]

![[rangoric-srd/equipment/weapons/Ranseur]]

![[rangoric-srd/equipment/weapons/Rapier]]

![[rangoric-srd/equipment/weapons/Fixed Razor]]

![[rangoric-srd/equipment/weapons/Rhoka Sword]]

![[rangoric-srd/equipment/weapons/Rhomphaia]]

![[rangoric-srd/equipment/weapons/Ring Blade]]

![[rangoric-srd/equipment/weapons/Snake Ring]]

![[rangoric-srd/equipment/weapons/Rope Dart]]

![[rangoric-srd/equipment/weapons/Fencing Saber]]

![[rangoric-srd/equipment/weapons/Sai]]

![[rangoric-srd/equipment/weapons/Sandsling]]

![[rangoric-srd/equipment/weapons/Sansetsukon]]

![[rangoric-srd/equipment/weapons/Sap]]

![[rangoric-srd/equipment/weapons/Sawtooth Sabre]]

![[rangoric-srd/equipment/weapons/Scimitar]]

![[rangoric-srd/equipment/weapons/Scizore]]

![[rangoric-srd/equipment/weapons/Scorpion Whip]]

![[rangoric-srd/equipment/weapons/Scythe]]

![[rangoric-srd/equipment/weapons/Sea-Knife]]

![[rangoric-srd/equipment/weapons/Shang Gou]]

![[rangoric-srd/equipment/weapons/Heavy Shield]]

![[rangoric-srd/equipment/weapons/Light Shield]]

![[rangoric-srd/equipment/weapons/Shortbow]]

![[rangoric-srd/equipment/weapons/Composite Shortbow]]

![[rangoric-srd/equipment/weapons/Horse Archer's Shortbow]]

![[rangoric-srd/equipment/weapons/Horse Archer's Composite Shortbow]]

![[rangoric-srd/equipment/weapons/Shortspear]]

![[rangoric-srd/equipment/weapons/Shotel]]

![[rangoric-srd/equipment/weapons/Shuriken]]

![[rangoric-srd/equipment/weapons/Siangham]]

![[rangoric-srd/equipment/weapons/Sibat]]

![[rangoric-srd/equipment/weapons/Sica]]

![[rangoric-srd/equipment/weapons/Sickle]]

![[rangoric-srd/equipment/weapons/Four-Section Sickle]]

![[rangoric-srd/equipment/weapons/Slave Catcher]]

![[rangoric-srd/equipment/weapons/Sling]]

![[rangoric-srd/equipment/weapons/Sling Shuriken]]

![[rangoric-srd/equipment/weapons/Halfling Sling Staff]]

![[rangoric-srd/equipment/weapons/Halfling Slingstick]]

![[rangoric-srd/equipment/weapons/Snag Net]]

![[rangoric-srd/equipment/weapons/Duck Spade]]

![[rangoric-srd/equipment/weapons/Monk's Spade]]

![[rangoric-srd/equipment/weapons/Spear]]

![[rangoric-srd/equipment/weapons/Bane Spear]]

![[rangoric-srd/equipment/weapons/Double-Headed Spear]]

![[rangoric-srd/equipment/weapons/Elven Light Spear]]

![[rangoric-srd/equipment/weapons/Hooked Spear]]

![[rangoric-srd/equipment/weapons/Jump Spear]]

![[rangoric-srd/equipment/weapons/Wolf Spear]]

![[rangoric-srd/equipment/weapons/Spiked Armor]]

![[rangoric-srd/equipment/weapons/Heavy Spiked Shield]]

![[rangoric-srd/equipment/weapons/Light Spiked Shield]]

![[rangoric-srd/equipment/weapons/Battle Staff]]

![[rangoric-srd/equipment/weapons/Lashing Staff]]

![[rangoric-srd/equipment/weapons/Spike Staff]]

![[rangoric-srd/equipment/weapons/Telescopic Staff]]

![[rangoric-srd/equipment/weapons/Staff-Spear]]

![[rangoric-srd/equipment/weapons/Starknife]]

![[rangoric-srd/equipment/weapons/Stiletto]]

![[rangoric-srd/equipment/weapons/Meteor Hammer]]

![[rangoric-srd/equipment/weapons/Mother and Son Hammer]]

![[rangoric-srd/equipment/weapons/Stun Stones]]

![[rangoric-srd/equipment/weapons/Straightsword]]

![[rangoric-srd/equipment/weapons/Sword Cane]]

![[rangoric-srd/equipment/weapons/Bastard Sword]]

![[rangoric-srd/equipment/weapons/Cicada Wing Sword]]

![[rangoric-srd/equipment/weapons/Cinqueda]]

![[rangoric-srd/equipment/weapons/Claymore]]

![[rangoric-srd/equipment/weapons/Dadao]]

![[rangoric-srd/equipment/weapons/Double Short Sword]]

![[rangoric-srd/equipment/weapons/Double-Bladed Sword]]

![[rangoric-srd/equipment/weapons/Executioner's Sword]]

![[rangoric-srd/equipment/weapons/Ghost Head Sword]]

![[rangoric-srd/equipment/weapons/Heaven and Earth, Sun and Moon Sword]]

![[rangoric-srd/equipment/weapons/Pole Sword]]

![[rangoric-srd/equipment/weapons/Rang Blade]]

![[rangoric-srd/equipment/weapons/Ribbon Sword]]

![[rangoric-srd/equipment/weapons/Schiavona]]

![[rangoric-srd/equipment/weapons/Seven-Branched Sword]]

![[rangoric-srd/equipment/weapons/Tiger Hook Sword]]

![[rangoric-srd/equipment/weapons/Two-Bladed Sword]]

![[rangoric-srd/equipment/weapons/Unicorn Horn Sword]]

![[rangoric-srd/equipment/weapons/War Cleaver]]

![[rangoric-srd/equipment/weapons/Swordbreaker Dagger]]

![[rangoric-srd/equipment/weapons/Taiaha]]

![[rangoric-srd/equipment/weapons/Tailblade]]

![[rangoric-srd/equipment/weapons/Tekko-Kagi]]

![[rangoric-srd/equipment/weapons/Temple Sword]]

![[rangoric-srd/equipment/weapons/Tepoztopilli]]

![[rangoric-srd/equipment/weapons/Terbutje]]

![[rangoric-srd/equipment/weapons/Terbutje, Great]]

![[rangoric-srd/equipment/weapons/Tetsubo]]

![[rangoric-srd/equipment/weapons/Javelin Thrower]]

![[rangoric-srd/equipment/weapons/Throwing Shield]]

![[rangoric-srd/equipment/weapons/Tonfa]]

![[rangoric-srd/equipment/weapons/Tri-Point Double-Edged Sword]]

![[rangoric-srd/equipment/weapons/Trident]]

![[rangoric-srd/equipment/weapons/Tube Arrow Shooter]]

![[rangoric-srd/equipment/weapons/Unarmed Strike]]

![[rangoric-srd/equipment/weapons/Underwater Heavy Crossbow]]

![[rangoric-srd/equipment/weapons/Underwater Light Crossbow]]

![[rangoric-srd/equipment/weapons/Dwarven Urgrosh]]

![[rangoric-srd/equipment/weapons/Urumi]]

![[rangoric-srd/equipment/weapons/Wahaika]]

![[rangoric-srd/equipment/weapons/Wakizashi]]

![[rangoric-srd/equipment/weapons/Dwarven Waraxe]]

![[rangoric-srd/equipment/weapons/Dwarven Double Waraxe]]

![[rangoric-srd/equipment/weapons/Warhammer]]

![[rangoric-srd/equipment/weapons/War Maul]]

![[rangoric-srd/equipment/weapons/Wind and Fire Wheel]]

![[rangoric-srd/equipment/weapons/Whip]]

![[rangoric-srd/equipment/weapons/Manticore Tail Whip]]

![[rangoric-srd/equipment/weapons/Training Whip]]

![[rangoric-srd/equipment/weapons/Wooden Stake]]

![[rangoric-srd/equipment/weapons/Wushu Dart]]

%% end generated %%

##### Firearms

Firearms are exotic ranged weapons, and they follow rules of their own (proficiency, touch AC within the first range increment, loading, misfires and scatter shots): see [[rangoric-srd/equipment/Firearms|Firearms]]. Whether they exist in a game at all, and how common and costly they are, is that game’s choice ([[rangoric-srd/equipment/Firearms#Firearms in Your Campaign|firearms in your campaign]]); the prices below are for emerging guns. ^firearms

Each firearm and each kind of firearm ammunition and gear has its own note in the `weapons` folder, linked from the tables. The tables and the descriptions below are built from those notes.

**Table: Firearms**

%% generated: firearms table %%

| Firearms                                                                                 | Cost     | Dmg (S) | Dmg (M) | Critical | Range Increment | Misfire      | Capacity | Weight (1) | Type (2)                 |
| ---------------------------------------------------------------------------------------- | -------- | ------- | ------- | -------- | --------------- | ------------ | -------- | ---------- | ------------------------ |
| _One-Handed Early Firearms_                                                              |          |         |         |          |                 |              |          |            |                          |
| [[rangoric-srd/equipment/weapons/Buckler Gun\|Buckler gun]]                              | 750 gp   | 1d4     | 1d6     | x4       | 10 ft.          | 1 (5 ft.)    | 2        | 6 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Pepperbox\|Pepperbox]]                                  | 3,000 gp | 1d6     | 1d8     | x4       | 20 ft.          | 1–2 (5 ft.)  | 6        | 5 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Pistol\|Pistol]]                                        | 1,000 gp | 1d6     | 1d8     | x4       | 20 ft.          | 1 (5 ft.)    | 1        | 4 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Coat Pistol\|Pistol, coat]]                             | 750 gp   | 1d3     | 1d4     | x3       | 10 ft.          | 1 (5 ft.)    | 1        | 1 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Dagger Pistol\|Pistol, dagger]]                         | 740 gp   | 1d3     | 1d4     | x3       | 10 ft.          | 1 (5 ft.)    | 1        | 1 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Double-Barreled Pistol\|Pistol, double-barreled]]       | 1,750 gp | 1d6     | 1d8     | x4       | 20 ft.          | 1–2 (5 ft.)  | 2        | 5 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Dragon Pistol\|Pistol, dragon]] (3)                     | 1,000 gp | 1d4     | 1d6     | x4       | 20 ft.          | 1–2 (5 ft.)  | 1        | 3 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Sword Cane Pistol\|Pistol, sword cane]]                 | 775 gp   | 1d3     | 1d4     | x3       | 10 ft.          | 1 (5 ft.)    | 1        | 1 lb.      | Bludgeoning and piercing |
| _Two-Handed Early Firearms_                                                              |          |         |         |          |                 |              |          |            |                          |
| [[rangoric-srd/equipment/weapons/Blunderbuss\|Blunderbuss]] (3)                          | 2,000 gp | 1d6     | 1d8     | x2       | special         | 1–2 (10 ft.) | 1        | 8 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Culverin\|Culverin]] (3)                                | 4,000 gp | 2d6     | 2d8     | x4       | 30 ft.          | 1 (10 ft.)   | 1        | 40 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Double Hackbut\|Double hackbut]]                        | 4,000 gp | 2d10    | 2d12    | x4       | 50 ft.          | 1–2 (5 ft.)  | 2        | 18 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Fire Lance\|Fire lance]]                                | 25 gp    | 1d4     | 1d6     | x4       | 10 ft.          | 1–4 (5 ft.)  | 1        | 4 lb.      | Piercing                 |
| [[rangoric-srd/equipment/weapons/Musket\|Musket]]                                        | 1,500 gp | 1d10    | 1d12    | x4       | 40 ft.          | 1–2 (5 ft.)  | 1        | 9 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Axe Musket\|Musket, axe]]                               | 1,600 gp | 1d6     | 1d8     | x4       | 30 ft.          | 1–2 (5 ft.)  | 1        | 6 lb.      | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Double-Barreled Musket\|Musket, double-barreled]]       | 2,500 gp | 1d10    | 1d12    | x4       | 40 ft.          | 1–3 (5 ft.)  | 2        | 11 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Warhammer Musket\|Musket, warhammer]]                   | 1,600 gp | 1d6     | 1d8     | x4       | 30 ft.          | 1–2 (5 ft.)  | 1        | 6 lb.      | Bludgeoning and piercing |
| _One-Handed Advanced Firearms_                                                           |          |         |         |          |                 |              |          |            |                          |
| [[rangoric-srd/equipment/weapons/Revolver\|Revolver]]                                    | 4,000 gp | 1d6     | 1d8     | x4       | 20 ft.          | 1            | 6        | 4 lb.      | Bludgeoning and piercing |
| _Two-Handed Advanced Firearms_                                                           |          |         |         |          |                 |              |          |            |                          |
| [[rangoric-srd/equipment/weapons/Rifle\|Rifle]]                                          | 5,000 gp | 1d8     | 1d10    | x4       | 80 ft.          | 1            | 1        | 12 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Pepperbox Rifle\|Rifle, pepperbox]]                     | 7,000 gp | 1d8     | 1d10    | x4       | 80 ft.          | 1–2          | 4        | 15 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Shotgun\|Shotgun]] (3)                                  | 5,000 gp | 1d6     | 1d8     | x2       | 20 ft.          | 1–2          | 1        | 12 lb.     | Bludgeoning and piercing |
| [[rangoric-srd/equipment/weapons/Double-Barreled Shotgun\|Shotgun, double-barreled]] (3) | 7,000 gp | 1d6     | 1d8     | x2       | 20 ft.          | 1–2          | 2        | 15 lb.     | Bludgeoning and piercing |

1 _Weight figures are for Medium weapons. A Small weapon weighs half as much, and a Large weapon weighs twice as much._

2 _When two types are given, the weapon is both types if the entry specifies “and,” or either type (player’s choice at time of attack) if the entry specifies “or.”_

3 _Scatter weapon; see the [[rangoric-srd/equipment/Firearms#Firearm Descriptions|scatter weapon quality]]._

%% end generated %%

**Table: Firearm Ammunition and Gear**

%% generated: firearm gear table %%

| Firearm Ammunition and Gear                                                                         | Cost     | Weight  |
| --------------------------------------------------------------------------------------------------- | -------- | ------- |
| [[rangoric-srd/equipment/weapons/Dragon's Breath Cartridge\|Alchemical cartridge, dragon's breath]] | 40 gp    | —       |
| [[rangoric-srd/equipment/weapons/Entangling Shot Cartridge\|Alchemical cartridge, entangling shot]] | 40 gp    | —       |
| [[rangoric-srd/equipment/weapons/Flare Cartridge\|Alchemical cartridge, flare]]                     | 10 gp    | —       |
| [[rangoric-srd/equipment/weapons/Paper Cartridge\|Alchemical cartridge, paper, bullet or pellet]]   | 12 gp    | —       |
| [[rangoric-srd/equipment/weapons/Salt Shot Cartridge\|Alchemical cartridge, salt shot]]             | 12 gp    | —       |
| [[rangoric-srd/equipment/weapons/Black Powder\|Black powder, dose]]                                 | 10 gp    | —       |
| [[rangoric-srd/equipment/weapons/Black Powder\|Black powder, keg]]                                  | 1,000 gp | 5 lb.   |
| [[rangoric-srd/equipment/weapons/Firearm Bullet\|Firearm bullet, 1]]                                | 1 gp     | —       |
| [[rangoric-srd/equipment/weapons/Firearm Bullet\|Firearm bullet, 30]]                               | 30 gp    | 1/2 lb. |
| [[rangoric-srd/equipment/weapons/Adamantine Firearm Bullet\|Firearm bullet, adamantine]]            | 61 gp    | —       |
| [[rangoric-srd/equipment/weapons/Pitted Firearm Bullet\|Firearm bullet, pitted]]                    | 5 gp (1) | —       |
| [[rangoric-srd/equipment/weapons/Silver Firearm Bullet\|Firearm bullet, silver]]                    | 25 gp    | —       |
| [[rangoric-srd/equipment/weapons/Gunsmith's Kit\|Gunsmith's kit]]                                   | 15 gp    | 2 lb.   |
| [[rangoric-srd/equipment/weapons/Metal Cartridge\|Metal cartridge]]                                 | 15 gp    | —       |
| [[rangoric-srd/equipment/weapons/Pellets\|Pellets, handful]]                                        | 1 gp     | —       |
| [[rangoric-srd/equipment/weapons/Pellets\|Pellets, 30 handfuls]]                                    | 30 gp    | 1/2 lb. |
| [[rangoric-srd/equipment/weapons/Powder Horn\|Powder horn]]                                         | 3 gp     | 1 lb.   |

1 _Does not include the cost of poison compound._

%% end generated %%

**Alchemical Cartridges**: An alchemical cartridge is a prepared bundle of black powder with a bullet or pellets, sometimes with more exotic material added, which is then wrapped in paper or cloth and sealed with beeswax, lard, or tallow. There are many types of alchemical cartridges, the simplest being the paper cartridge—a simple mix of black powder and either pellets or a bullet. Alchemical cartridges make loading a firearm easier, reducing the time to load a firearm by one step (a full action becomes a standard action, a standard action becomes a move action, and a move action becomes a free action), but they tend to be unstable. The misfire value of a weapon firing an alchemical cartridge increases as listed in each entry. ^alchemical-cartridges

The firearms, their ammunition and gear are described below.

%% generated: firearm descriptions %%

![[rangoric-srd/equipment/weapons/Blunderbuss]]

![[rangoric-srd/equipment/weapons/Buckler Gun]]

![[rangoric-srd/equipment/weapons/Culverin]]

![[rangoric-srd/equipment/weapons/Double Hackbut]]

![[rangoric-srd/equipment/weapons/Fire Lance]]

![[rangoric-srd/equipment/weapons/Musket]]

![[rangoric-srd/equipment/weapons/Axe Musket]]

![[rangoric-srd/equipment/weapons/Double-Barreled Musket]]

![[rangoric-srd/equipment/weapons/Warhammer Musket]]

![[rangoric-srd/equipment/weapons/Pepperbox]]

![[rangoric-srd/equipment/weapons/Pistol]]

![[rangoric-srd/equipment/weapons/Coat Pistol]]

![[rangoric-srd/equipment/weapons/Dagger Pistol]]

![[rangoric-srd/equipment/weapons/Double-Barreled Pistol]]

![[rangoric-srd/equipment/weapons/Dragon Pistol]]

![[rangoric-srd/equipment/weapons/Sword Cane Pistol]]

![[rangoric-srd/equipment/weapons/Revolver]]

![[rangoric-srd/equipment/weapons/Rifle]]

![[rangoric-srd/equipment/weapons/Pepperbox Rifle]]

![[rangoric-srd/equipment/weapons/Shotgun]]

![[rangoric-srd/equipment/weapons/Double-Barreled Shotgun]]

![[rangoric-srd/equipment/weapons/Dragon's Breath Cartridge]]

![[rangoric-srd/equipment/weapons/Entangling Shot Cartridge]]

![[rangoric-srd/equipment/weapons/Flare Cartridge]]

![[rangoric-srd/equipment/weapons/Paper Cartridge]]

![[rangoric-srd/equipment/weapons/Salt Shot Cartridge]]

![[rangoric-srd/equipment/weapons/Black Powder]]

![[rangoric-srd/equipment/weapons/Firearm Bullet]]

![[rangoric-srd/equipment/weapons/Adamantine Firearm Bullet]]

![[rangoric-srd/equipment/weapons/Pitted Firearm Bullet]]

![[rangoric-srd/equipment/weapons/Silver Firearm Bullet]]

![[rangoric-srd/equipment/weapons/Gunsmith's Kit]]

![[rangoric-srd/equipment/weapons/Metal Cartridge]]

![[rangoric-srd/equipment/weapons/Pellets]]

![[rangoric-srd/equipment/weapons/Powder Horn]]

%% end generated %%

##### Masterwork Weapons

A masterwork weapon is a finely crafted version of a normal weapon. Wielding it provides a +1 enhancement bonus on attack rolls.

You can’t add the masterwork quality to a weapon after it is created; it must be crafted as a masterwork weapon (see [[rangoric-srd/skills/Background#Making Things|Background]]). The masterwork quality adds 300 gp to the cost of a normal weapon (or 6 gp to the cost of a single unit of ammunition). Adding the masterwork quality to a double weapon costs twice the normal increase (+600 gp).

Masterwork ammunition is damaged (effectively destroyed) when used. The enhancement bonus of masterwork ammunition does not stack with any enhancement bonus of the projectile weapon firing it.

All magic weapons are automatically considered to be of masterwork quality. The enhancement bonus granted by the masterwork quality doesn’t stack with the enhancement bonus provided by the weapon’s magic.

Even though some types of armor and shields can be used as weapons, you can’t create a masterwork version of such an item that confers an enhancement bonus on attack rolls. Instead, masterwork armor and shields have lessened armor check penalties.

Weapons can also be built for durability; see [[rangoric-srd/equipment/Equipment Armor#Durability|Durability]].

##### Separating Double Weapons

A separating double weapon functions like a normal weapon of its type, but it is designed to be able to separate into two weapons. A quick twist of the haft can divide a separating dire flail into two light flails, one for each hand. Separating or connecting such a weapon is a move action unless the wielder has the [[rangoric-srd/feats/Quick Draw|Quick Draw]] feat. Combined with this feat, the weapon can be separated or connected as a free action once per round.

Dwarven craftsmen who found that double weapons could become a hindrance in confined areas originally designed separating double weapons. By making the weapons separate, they became more versatile. The idea soon spread to other ancestries and the weapons are becoming more common. Swordsmen find that carrying a two-bladed sword is easier when it can become two longswords to carry in scabbards.

A separating double weapon costs an additional 100 gold over the cost of a normal double weapon of its type. To acquire a masterwork separating double weapon, the extra cost of masterwork weapons must be added as well. ^separating-double-weapons
