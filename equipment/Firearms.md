---
srd-type: "rule"
section: "Equipment"
status: draft
pi-review: 2026-11-10
cards:
  - id: weapon-proficiency-firearms
    name: "Weapon Proficiency (Firearms)"
    tags: [proficiency, weapon-proficiency/exotic]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: [weapon-group/firearms]
  - id: nonproficient-load # inside a round a nonproficient character loaded: +4 on the misfire value of the shot that fires it
    name: "Loaded Nonproficiently"
    tags: [nonproficient-load]
    on: Misfire
    type: untyped
    magnitude: 4
    for: self
  - id: firearm # what every firearm shares: a deck of the rounds loaded in it, up to its capacity (each card writes its own), a Conditions deck, and a broken firearm's higher misfire value
    name: "Firearm"
    tags: [abstract]
    decks:
      - id: loaded
        name: "Loaded"
        capacity:
          - tag: ammunition
            value: 1
      - item-conditions # where its Broken (Misfire) card goes (rules/conditions/Broken)
    effects:
      - on: Misfire # +4 while the firearm is broken; Gun Training takes 2 off it for the type it picked (classes/Gunslinger)
        type: untyped
        magnitude: 4
        for: self
        for-query: query-weapon-broken
  - id: firearm-early-one-handed # an early firearm's rounds and its Load action
    base: firearm
    tags: [abstract]
    takes-ammunition: ammunition-kind/early-firearm
    decks:
      - id: actions
        name: "Actions"
        cards: [action-load-early-one-handed-firearm]
  - id: firearm-early-two-handed
    base: firearm
    tags: [abstract]
    takes-ammunition: ammunition-kind/early-firearm
    decks:
      - id: actions
        name: "Actions"
        cards: [action-load-early-two-handed-firearm]
  - id: firearm-advanced-one-handed
    base: firearm
    tags: [abstract]
    takes-ammunition: ammunition-kind/advanced-firearm
    decks:
      - id: actions
        name: "Actions"
        cards: [action-load-advanced-one-handed-firearm]
  - id: firearm-advanced-two-handed
    base: firearm
    tags: [abstract]
    takes-ammunition: ammunition-kind/advanced-firearm
    decks:
      - id: actions
        name: "Actions"
        cards: [action-load-advanced-two-handed-firearm]
  - id: action-load-early-one-handed-firearm # a standard action for each barrel, and it provokes (the type is carded; provoking is not yet)
    name: "Load One Barrel"
    tags: [action]
    action-type: standard
    quicker-query: query-load-quicker # a move action with a paper cartridge or Rapid Reload, a free action with both
    recoil:
      - load-rounds: 1 # one round of the picked ammunition, from its stack into this firearm's loaded deck
        round-card: nonproficient-load # inside each round loaded, when the loader isn't proficient with this firearm
        round-deck: round-loading
        round-query: query-weapon-not-proficient
        prerequisites:
          - query: query-hands-full-for-loading # the pistol in one hand, nothing that fills the other
            maximum: 1
  - id: action-load-early-two-handed-firearm # a full action for each barrel, and it provokes (provoking isn't carded yet)
    name: "Load One Barrel"
    tags: [action]
    action-type: full
    quicker-query: query-load-quicker # a standard action with a paper cartridge or Rapid Reload, a move action with both
    recoil:
      - load-rounds: 1
        round-card: nonproficient-load
        round-deck: round-loading
        round-query: query-weapon-not-proficient
        prerequisites:
          - query: query-hands-full-for-loading # held in one hand, loaded with the other: the gun's two hands and nothing else
            maximum: 2
  - id: action-load-advanced-one-handed-firearm # a move action to load it to its full capacity, and it provokes (the type is carded; provoking is not yet); no `quicker-query`: Rapid Reload gives a one-handed firearm no more than this move action, and alchemical cartridges are early-firearm rounds
    name: "Load"
    tags: [action]
    action-type: move
    recoil:
      - load-rounds: full # as many rounds of the picked ammunition as the gun has room for
        round-card: nonproficient-load
        round-deck: round-loading
        round-query: query-weapon-not-proficient
        prerequisites:
          - query: query-hands-full-for-loading
            maximum: 1
  - id: action-load-advanced-two-handed-firearm # a move action to load it to its full capacity, and it provokes (the type is carded; provoking is not yet); no `quicker-query`: Rapid Reload's standard action for a two-handed firearm is slower than this move action, and alchemical cartridges are early-firearm rounds
    name: "Load"
    tags: [action]
    action-type: move
    recoil:
      - load-rounds: full
        round-card: nonproficient-load
        round-deck: round-loading
        round-query: query-weapon-not-proficient
        prerequisites:
          - query: query-hands-full-for-loading
            maximum: 2
  - id: broken-misfire # what a misfire gives the firearm: the broken condition, a card Quick Clear and Field Repair can tell from the damage that breaks an item
    name: "Broken (Misfire)"
    base: broken
  - id: query-weapon-can-misfire # 1 for a shot whose card (or gun) has a misfire value, else 0 (a melee attack writes none)
    name: "Can Misfire"
    tags: [query]
    steps:
      - add-subject: misfire
      - at-most: 1
  - id: query-weapon-misfire # the highest natural d20 that misfires: the firearm's value, plus its broken condition, Gun Training and the round fired
    name: "Misfire"
    tags: [query]
    steps:
      - add-subject: misfire
      - add-value: Misfire
        sum-of: [untyped]
      - multiply-query: query-weapon-can-misfire # nothing is added to an attack with no misfire value
      - at-least: 0
  - id: query-load-quicker # how many steps quicker a Load is: Rapid Reload's step for the firearm picked and an alchemical cartridge's step, each counted once, so the two add
    name: "Load Quicker"
    tags: [query]
    steps:
      - add-value: Load Quicker
        best-of: [rapid-reload, alchemical-cartridge]
  - id: query-shield-hand-holds-firearm # 1 while a buckler or contoured shield is on the arm: its hand can hold the gun to load
    name: "Shield Hand Holds a Firearm"
    tags: [query]
    steps:
      - count-cards-by-tags: [buckler, arms]
      - at-most: 1
      - count-cards-by-template: contoured-shield
      - at-most: 1
  - id: query-hands-full-for-loading # hands that can't load: held items, plus a shield on the arm whose hand can't hold the gun
    name: "Hands Full for Loading"
    tags: [query]
    steps:
      - count-uses-by-tags: held
      - count-cards-by-tags: [shield, arms]
      - subtract-query: query-shield-hand-holds-firearm
decks:
  - id: round-loading # how a round in a gun was loaded: a nonproficient loader's mark
    name: "Loading"
    capacity:
      - tag: nonproficient-load
        value: 1
---

# Firearms

This note presents an anachronistic collection of hand-held black powder weapons. Most of them are single-shot muzzle-loaders with highly inefficient triggering mechanisms—traditional sword and sorcery firearms. More advanced firearms are also presented for those brave enough to mix their fantasy with a technology much closer to that of the Old West than the slow and unstable weapons that gave musketeers their name. If you are interested in letting such weapons in your game, do so with the following warning: Advanced guns can substantially change the assumptions of your game world, in the same way that they changed the face of warfare in the real world. If you like your fantasy to be of the more traditional variety, stand clear. Or, better yet, run for cover.

The firearms, their ammunition and gear are listed with the other weapons in [[rangoric-srd/equipment/Equipment Weapons|Equipment Weapons]] ([[rangoric-srd/equipment/Equipment Weapons#^firearms|Firearms]]); firearm magic items are at the end of this note.

## Firearms in Your Campaign

Firearms and gunslingers are not for every campaign, and even if you are excited about introducing firearms into your campaign, you should still make a decision about how commonplace they are. The following are broad categories of firearm rarity and the rules that govern them. Rangoric sets no default: each game picks one. The prices and the gunslinger as written are for emerging guns.

**No Guns**: If you do not want guns in your campaign, simply don't allow the rules that follow. The game plays perfectly well without them.

**Very Rare Guns**: Early firearms are rare; advanced firearms, the [[rangoric-srd/classes/Gunslinger|gunslinger]] class, the [[rangoric-srd/feats/Amateur Gunslinger|Amateur Gunslinger]] feat, and archetypes that use the firearm rules do not exist in this type of campaign. Firearms are treated more like magic items—things of wonder and mystery—rather than like things that are mass-produced. Few know the strange secrets of firearm creation. Only NPCs can take the [[rangoric-srd/feats/Gunsmithing|Gunsmithing]] feat.

**Emerging Guns**: Firearms become more common. They are mass-produced by small guilds, lone gunsmiths, dwarven clans, or maybe even a nation or two—the secret is slipping out, and the occasional rare adventurer uses guns. The baseline gunslinger rules and the prices for ammunition given in [[rangoric-srd/equipment/Equipment Weapons|Equipment Weapons]] are for this type of campaign. Early firearms are available, but are relatively rare. Adventurers who want to use guns must take the Gunsmithing feat just to make them feasible weapons. Advanced firearms may exist, but only as rare and wondrous items—the stuff of high-level treasure troves.

**Commonplace Guns**: While still expensive and tricky to wield, early firearms are readily available. Instead of requiring the [[rangoric-srd/feats/Exotic Weapon Proficiency|Exotic Weapon Proficiency]] feat, all firearms are martial weapons. Early firearms and their ammunition cost 25% of the amounts listed in Equipment Weapons, but advanced firearms and their ammunition are still rare and cost the full price to purchase or craft.

**Guns Everywhere**: Guns are commonplace. Early firearms are seen as antiques, and advanced firearms are widespread. Firearms are simple weapons, and early firearms, advanced guns, and their ammunition are bought or crafted for 10% of the cost listed in Equipment Weapons. The gunslinger loses the [[rangoric-srd/classes/Gunslinger#^gunslinger-gunsmith|gunsmith]] class feature and instead gains the [[rangoric-srd/classes/Gunslinger#^gunslinger-gun-training|gun training]] class feature at 1st level.

## Firearm Rules

Firearms work differently from other ranged projectile weapons—they instead use the following rules.

### Firearm Proficiency

The [[rangoric-srd/feats/Exotic Weapon Proficiency|Exotic Weapon Proficiency]] (firearms) feat allows you to use all firearms without penalty. A nonproficient character takes the standard –4 penalty on attack rolls with firearms, and a nonproficient character who loads a firearm increases all misfire values by 4 for the shots he loads.

Even though the Exotic Weapon Proficiency (firearms) feat grants you proficiency with all firearms, anytime you take a feat that modifies a single type of weapon (such as [[rangoric-srd/feats/Weapon Focus|Weapon Focus]] or [[rangoric-srd/feats/Rapid Reload|Rapid Reload]]), you must still pick one specific type of firearm (such as musket, axe musket, blunderbuss, pistol, or double pistol) for that feat to affect.

All firearms are part of the same weapon group for the purposes of the [[rangoric-srd/classes/Fighter#^fighter-weapon-training|fighter’s weapon training]] class feature: the [[rangoric-srd/equipment/Equipment Weapons#^weapon-groups|firearms group]].

**Capacity**: A firearm's capacity is the number of shots it can hold at one time. When making a full-attack action, you may fire a firearm as many times in a round as you have attacks, up to this limit, unless you can reload the weapon as a swift or free action while making a full-attack action. In the case of early firearms, capacity often indicates the number of barrels a firearm has. In the case of advanced firearms, it typically indicates the number of chambers the weapon has.

### Range and Penetration

Armor, whether manufactured or natural, provides little protection against the force of a bullet at short range.

**Early Firearms**: When firing an early firearm, the attack resolves against the target's touch AC when the target is within the first range increment of the weapon, but this type of attack is not considered a touch attack for the purposes of feats and abilities such as [[rangoric-srd/feats/Deadly Aim|Deadly Aim]]. At higher range increments, the attack resolves normally, including taking the normal cumulative –2 penalty for each full range increment. Unlike other projectile weapons, early firearms have a maximum range of five range increments.

**Advanced Firearms**: Advanced firearms resolve their attacks against touch AC when the target is within the first five range increments, but this type of attack is not considered a touch attack for the purposes of feats such as Deadly Aim. At higher range increments, the attack resolves normally, including taking the normal cumulative –2 penalty for each full-range increment. Advanced firearms have a maximum range of 10 range increments.

### Loading a Firearm

You need at least one hand free to load one-handed and two-handed firearms. In the case of two-handed firearms, you hold the weapon in one hand and load it with the other—you only need to hold it in two hands to aim and shoot the firearm. Loading [[rangoric-srd/rules/Siege Engines|siege firearms]] requires both hands, and one hand usually manipulates a large ramrod (which can be wielded as a club in combat).

The Rapid Reload feat reduces the time required to load one-handed and two-handed firearms, but this feat does not reduce the time it takes to load siege firearms.

Loading any firearm provokes attacks of opportunity.

Other rules for loading a firearm depend on whether the firearm is an early firearm or an advanced firearm.

**Early Firearms**: Early firearms are muzzle-loaded, requiring bullets or pellets and black powder to be rammed down the muzzle. If an early firearm has multiple barrels, each barrel must be loaded separately. It is a standard action to load each barrel of a one-handed early firearm and a full action to load each barrel of a two-handed early firearm. It takes three full actions by one person to load a siege firearm. This can be reduced to two full actions if more than one person is loading the cannon.

**Advanced Firearms**: Advanced firearms are chamber-loaded. It is a move action to load a one-handed or two-handed advanced firearm to its full capacity.

### Misfires

If the natural result of your attack roll falls within a firearm's misfire value, that shot misses, even if you would have otherwise hit the target. When a firearm misfires, it gains the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition. While it has the broken condition, it suffers the normal disadvantages that broken weapons do, and its misfire value increases by 4 unless the wielder has [[rangoric-srd/classes/Gunslinger#^gunslinger-gun-training|gun training]] in the particular type of firearm. In that case, the misfire value increases by 2 instead of 4.

**Early Firearms**: If an early firearm with the broken condition misfires again, it explodes. When a nonmagical firearm explodes, the weapon is destroyed. Magical firearms are wrecked, which means they can't fire until they are fully restored (which requires either the _[[rangoric-srd/spells/Make Whole|make whole]]_ spell or the [[rangoric-srd/feats/Gunsmithing|Gunsmithing]] feat). When a gun explodes, pick one corner of your square—the explosion creates a burst from that point of origin. Each firearm has a burst size noted in parentheses after its misfire value. Any creature within this burst (including the firearm's wielder) takes damage as if it had been hit by the weapon—the burst attacks its Reflex at +2, and a miss halves this damage.

**Advanced Firearms**: Advanced firearms can misfire, but when they do, they only gain the broken condition. A further misfire does not cause advanced firearms to explode.

**Ammunition**: Firearm ammunition takes two forms: either black powder and shot (either bullets or pellets) or cartridges. Unlike other types of ammunition, firearm ammunition is destroyed when it is used, and has no chance of being retrieved on a miss. No part of a cartridge can be reused to create new cartridges. Firearm ammunition cannot be treated with poison, unless you are using a [[rangoric-srd/equipment/weapons/Pitted Firearm Bullet|pitted bullet]].

**Concealing Firearms**: Like light weapons and hand crossbows, one-handed firearms are easy to conceal on your person. Some smaller firearms (like the [[rangoric-srd/equipment/weapons/Coat Pistol|coat pistol]]) can grant bonuses to conceal a weapon on your person.

**Inappropriately Sized Firearms**: You cannot make optimum use of a firearm that is not properly sized for you. A cumulative –2 penalty applies on attack rolls for each size category of difference between your size and the size of the firearm. If you are not proficient with the firearm, a –4 nonproficiency penalty also applies. The size of a firearm never affects how many hands you need to use to shoot it, the exception being siege firearms and Large or larger creatures. In most cases, a Large or larger creature can use a siege firearm as a two-handed firearm, but the creature takes a –4 penalty for using it this way because of its awkwardness.

**Bucklers**: You can use a one-handed or two-handed firearm without penalty while carrying a buckler.

**Fire while Prone**: Firearms, like crossbows, can be fired while their wielders are prone.

**Firearms, Black Powder, and Water**: Black powder becomes useless when exposed to water, but powder horns and cartridges protect black powder from exposure. You cannot normally load an early firearm underwater or fire any firearm underwater without magical aid.

**Deflecting and Snatching Bullets**: The [[rangoric-srd/feats/Deflect Arrows|Deflect Arrows]] feat and the [[rangoric-srd/feats/Snatch Arrows|Snatch Arrows]] feat can be used to deflect bullets, but not pellets shot from a scatter weapon. Neither of these feats can be used to deflect siege firearm attacks.

## Firearm Descriptions

There are two general categories of firearms: early and advanced.

Firearms are further divided into one-handed, two-handed, and siege firearms. As the category's name implies, one-handed firearms need only one hand to wield and shoot. Two-handed firearms work best when you use two-hands while shooting them. Two-handed firearms can be shot with one hand at a –4 penalty on the attack roll. Siege weapons are typically mounted on some sort of platform, movable or otherwise, and have greater power but a much slower rate of fire—they’re [[rangoric-srd/rules/Siege Engines|siege engines]]: the [[rangoric-srd/equipment/siege-engines/Cannon (Siege Engine)|cannon]], [[rangoric-srd/equipment/siege-engines/Fiend's Mouth Cannon|fiend's mouth cannon]], [[rangoric-srd/equipment/siege-engines/Bombard, Light|bombard, light]], [[rangoric-srd/equipment/siege-engines/Bombard, Standard|bombard, standard]], [[rangoric-srd/equipment/siege-engines/Bombard, Heavy|bombard, heavy]], [[rangoric-srd/equipment/siege-engines/Springal, Rocket|springal, rocket]].

**Scatter Weapon Quality**: A weapon with the scatter weapon quality can shoot two different types of ammunition. It can fire normal bullets that target one creature, or it can make a scattering shot, attacking all creatures within a cone. Cannons with the scatter weapon quality only fire grapeshot, unless their descriptions state otherwise. When a scatter weapon attacks all creatures within a cone, it makes a separate attack roll against each creature within the cone. Each attack roll takes a –2 penalty, and its attack damage cannot be modified by precision damage or damage-increasing feats such as [[rangoric-srd/feats/Vital Strike|Vital Strike]]. Effects that grant concealment, such as fog or smoke, or the _[[rangoric-srd/spells/Blur|blur]]_, _[[rangoric-srd/spells/Invisibility|invisibility]]_, or _[[rangoric-srd/spells/Mirror Image|mirror image]]_ spells, do not foil a scatter attack. If any of the attack rolls threaten a critical, confirm the critical for that attack roll alone. A firearm that makes a scatter shot misfires only if all of the attack rolls made misfire. If a scatter weapon explodes on a misfire, it deals triple its damage to all creatures within the misfire radius.

**Early Firearms**: Early firearms are typically matchlock, wheellock, or flintlock weapons, and require more finesse and care to use than advanced firearms. Early firearms are muzzle-loaded, requiring a bullet and powder (or other special alchemical substances) to be shoved down the barrel before the weapon is fired. Early firearm ammunition can be loaded from a cartridge, but that cartridge is made of soft material (like paper or cloth) that is torn open so that the contents may be shoved down the barrel.

**Advanced Firearms**: Advanced firearms are more reliable and accurate than early firearms. The ammunition of an advanced firearm takes the form of metal (usually brass) cartridges that are loaded into a chamber rather than shoved down the muzzle.

## Firearm Magic Items

These magic items and magic qualities all pertain to firearms. Most grant extra abilities or protections to the firearm user, but others protect creatures from some of the effects of firearms.

- **Ammunition special ability**: [[rangoric-srd/magic-items/weapon-abilities/Dry Load|dry load]].
- **Specific firearm ammunition**: [[rangoric-srd/magic-items/weapons/Burrowing Bullet|burrowing bullet]], [[rangoric-srd/magic-items/weapons/Tracer Bullet|tracer bullet]].
- **Firearm special abilities**: [[rangoric-srd/magic-items/weapon-abilities/Lucky (Firearm Special Ability)|lucky]], [[rangoric-srd/magic-items/weapon-abilities/Lucky, Greater|greater lucky]], [[rangoric-srd/magic-items/weapon-abilities/Reliable|reliable]], [[rangoric-srd/magic-items/weapon-abilities/Reliable, Greater|greater reliable]].
- **Wondrous items**: [[rangoric-srd/magic-items/wondrous-items/Amulet of Bullet Protection +1|amulet of bullet protection]], [[rangoric-srd/magic-items/wondrous-items/Dry Load Powder Horn|dry load powder horn]], [[rangoric-srd/magic-items/wondrous-items/Far-Reaching Sight|far-reaching sight]], [[rangoric-srd/magic-items/wondrous-items/Figurine of Wondrous Power, Slate Spider|slate spider]] (a figurine of wondrous power), [[rangoric-srd/magic-items/wondrous-items/Oil of Silence|oil of silence]], [[rangoric-srd/magic-items/wondrous-items/See Invisibility Sight|see invisibility sight]].
