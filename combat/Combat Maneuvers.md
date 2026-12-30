---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: 2026-11-01
cards:
  - id: query-special-size-modifier
    name: "Special Size Modifier"
    tags: [query]
    steps:
      - subtract-query: query-size-modifier
  - id: query-size-tiny-or-smaller
    name: "Tiny or Smaller"
    tags: [query]
    steps:
      - add-query: query-size-steps-smaller
        query-params:
          past: 1
      - at-most: 1
  - id: query-cmb-tiny-dexterity
    name: "Dexterity for Strength (Tiny or Smaller)"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - subtract-query: query-strength-modifier
      - multiply-query: query-size-tiny-or-smaller
  - id: query-cmb-without-bonuses # everything in CMB but its typed bonuses and penalties, which CMB and a melee maneuver's check each add
    name: "CMB without Bonuses"
    tags: [query]
    steps:
      - add-query: query-base-attack-bonus
      - add-query: query-strength-modifier
      - add-query: query-cmb-tiny-dexterity
      - add-query: query-special-size-modifier
      - subtract-query: query-power-attack-number # feats/Power Attack
      - add-query: query-nonproficiency-penalty
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-cmb
    name: "CMB"
    tags: [query]
    steps:
      - add-query: query-cmb-without-bonuses
      - add-value: CMB
        best-of: [enhancement, luck, morale]
        sum-of: [untyped, penalty]
  - id: query-melee-maneuver # a melee combat maneuver check made without a weapon: CMB, with what melee attack rolls (Melee) and all attack rolls (Attack) gain and lose
    name: "Combat Maneuver Check (Melee)"
    tags: [query]
    steps:
      - add-query: query-cmb-without-bonuses
      - add-value: [CMB, Melee, Attack]
        best-of: [enhancement, luck, morale, entangled, dazzled, ancestry]
        sum-of: [untyped, penalty]
      - add-query: query-weapon-attack-against-opponent
  - id: query-maneuver-without-weapon # 1 for a combat maneuver made without a weapon, whose attack is its own action card; asked about an attack. A query that answers 1 for an attack that isn't something (not a bow) takes it off, if a bonus on Attack, Melee or CMB names it in `for-query`
    name: "Maneuver without a Weapon"
    tags: [query]
    steps:
      - count-subject-tags: combat-maneuver
  - id: query-maneuver-provokes # 1 for a combat maneuver that provokes from its target: every one, unless something lifts it for this one (Improved Overrun); asked about an attack
    name: "Maneuver Provokes from Target"
    tags: [query]
    steps:
      - count-subject-tags: combat-maneuver
      - subtract-value: Maneuver Without Provoking
        best-of: [base]
      - at-least: 0
  - id: query-maneuver-largest-size # the largest size a maneuver can be made against, in steps from Medium: one larger than the character
    name: "Largest Maneuver Target"
    tags: [query]
    steps:
      - add-query: query-size-steps
      - add: 1
  - id: query-maneuver-stunned # 4 for a maneuver made against a stunned character, its +4 taken off his CMD, else 0; asked about an attack
    name: "Stunned against a Maneuver"
    tags: [query]
    steps:
      - count-subject-tags: combat-maneuver
      - multiply-query: query-stunned
      - multiply: 4
  - id: query-cmd-bonuses # CMD's typed bonuses and penalties, with AC's that CMD adds: one "to AC and CMD" goes on AC only
    name: "CMD Bonuses"
    tags: [query]
    steps:
      - add-value: [CMD, AC]
        best-of: [deflection, insight, luck, morale, profane, sacred, stumbling-bash, blinded, stunned, cowering]
        sum-of: [circumstance, dodge, penalty]
  - id: query-cmd-dodge # the dodge bonuses CMD adds, its own and AC's
    name: "CMD Dodge Bonuses"
    tags: [query]
    steps:
      - add-value: [CMD, AC]
        sum-of: [dodge]
  - id: query-cmd-lost-dexterity-and-dodge # what losing the Dexterity bonus takes off CMD: the whole bonus (CMD's is never capped) and every dodge bonus
    name: "Lost Dexterity Bonus and Dodge (CMD)"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - subtract-query: query-dexterity-penalty
      - add-query: query-cmd-dodge
      - add-query: query-dodge-in-light-or-no-armor
      - multiply-query: query-loses-dexterity-bonus
  - id: query-cmd-for-fighter-levels
    name: "CMD from Fighter Levels"
    tags: [query]
    steps:
      - add-value: CMD Per Fighter Level
        sum-of: [untyped]
      - multiply-query: query-class-levels
        query-params:
          class: class-level/fighter
  - id: query-cmd
    name: "CMD"
    tags: [query]
    steps:
      - add: 10
      - add-query: query-base-attack-bonus
      - add-query: query-strength-modifier
      - add-query: query-dexterity-modifier
      - add-query: query-special-size-modifier
      - add-value: CMD
        sum-of: [untyped]
      - add-query: query-cmd-for-fighter-levels
      - add-query: query-cmd-bonuses
      - add-query: query-dodge-in-light-or-no-armor
      - add-query: query-monk-ac-bonus
      - add-query: query-defensive-instinct
      - subtract-query: query-cmd-lost-dexterity-and-dodge
      - add-query: query-negative-level-penalty
      - subtract-query: query-maneuver-stunned
      - subtract-query: query-helpless-against-melee
  - id: action-combat-maneuver # what every combat maneuver made without a weapon does: its check against the target's CMD; each one adds its own tag, target and results
    name: "Combat Maneuver"
    tags: [action, abstract, combat-maneuver]
    action-type: standard
    target: other # an opponent, never himself
    do:
      - id: maneuver
        attack-defense: query-cmd
        attack-query: query-melee-maneuver
        attack-roll: melee
        natural-20-query: query-is-helpless # "your maneuver automatically succeeds (treat it as if you rolled a natural 20)"
  - id: action-overrun
    base: action-combat-maneuver
    name: "Overrun"
    tags: [combat-maneuver/overrun, through-target]
    # Taken during a move, against a foe in its path: the move, the path, asking the foe whether it avoids him and
    # where a failed overrun stops are the game's (Card Frontmatter, Actions).
    avoidable-query: query-overrun-avoidable
    actor-prerequisites:
      - query: query-overrun-crawl-too-short # prone, he moves only by crawling
        maximum: 0
      - query: query-overloaded # moves only by a full action (Move 5 Feet)
        maximum: 0
    target-prerequisites:
      - query: query-size-steps
        maximum-query: query-maneuver-largest-size
    apply:
      - add-card: prone
        deck: penalties
        on-hit: maneuver
        exceeds-by: 5
  - id: grapple # what a feat that lets a character choose grapple as his weapon picks (`pick-also`); the maneuver itself isn't carded yet, and no one holds this card
    name: "Grapple"
    tags: [combat-maneuver, combat-maneuver/grapple]
  - id: query-overrun-crawl-too-short # 1 while prone, unless he crawls at least 10 feet as a move action (Rogue Crawl): into the foe's square and out the other side
    name: "Crawl Too Short to Overrun"
    tags: [query]
    steps:
      - add: 10
      - subtract-query: query-crawling-distance
      - at-least: 0
      - at-most: 1
      - multiply-query: query-card-by-id
        query-params:
          id: prone
      - at-most: 1
  - id: query-overrun-avoidable # 1 while the target of this character's overrun may choose to avoid him, 0 with Improved Overrun; asked about the overrun, before it is taken
    name: "Overrun Can Be Avoided"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: Overrun Not Avoidable
        best-of: [base]
      - at-least: 0
---

# Combat Maneuvers

During combat, you can attempt maneuvers that hinder or even cripple a foe instead of simply damaging it: bull rush, dirty trick, disarm, drag, grapple, overrun, reposition, steal, sunder and trip. Although these maneuvers have very different results, they all use the same mechanic to determine success.

| Maneuver         | Action                                                | Brief description                                                          |
| ---------------- | ----------------------------------------------------- | -------------------------------------------------------------------------- |
| [[#Bull Rush]]   | Standard action, or part of a charge                  | Push a foe back 5 feet or more                                             |
| [[#Dirty Trick]] | Standard action                                       | Blind, dazzle, deafen, entangle, shake or sicken a foe for a round or more |
| [[#Disarm]]      | In place of a melee attack                            | Make a foe drop what it's holding                                          |
| [[#Drag]]        | Standard action                                       | Pull a foe along behind you                                                |
| [[#Grapple]]     | Standard action                                       | Hold a foe, then move, damage, pin or tie it up                            |
| [[#Overrun]]     | Standard action during your move, or part of a charge | Move through a foe's space, perhaps knocking it prone                      |
| [[#Reposition]]  | Standard action                                       | Move a foe to another space within your reach                              |
| [[#Steal]]       | Standard action                                       | Take an item a foe isn't holding                                           |
| [[#Sunder]]      | In place of a melee attack                            | Damage an item a foe holds or wears                                        |
| [[#Trip]]        | In place of a melee attack                            | Knock a foe prone                                                          |

## Combat Maneuver Bonus

Each character and creature has a Combat Maneuver Bonus (or CMB) that represents its skill at performing combat maneuvers. A creature's CMB is:

**CMB = Base attack bonus + Strength modifier + special size modifier**

Creatures that are size Tiny or smaller use their Dexterity modifier in place of their Strength modifier to determine their CMB. Some feats and abilities grant a bonus to your CMB when performing specific maneuvers.

**Table: Special Size Modifier** ^special-size-modifier

| Size     | Fine | Diminutive | Tiny | Small | Medium | Large | Huge | Gargantuan | Colossal |
| -------- | ---- | ---------- | ---- | ----- | ------ | ----- | ---- | ---------- | -------- |
| Modifier | –8   | –4         | –2   | –1    | +0     | +1    | +2   | +4         | +8       |

The same special size modifier applies to both CMB and CMD.

## Performing a Combat Maneuver

When performing a combat maneuver, you must use an action appropriate to the maneuver you are attempting. While many combat maneuvers can be performed as part of an attack action, full attack action, or attack of opportunity (in place of a melee attack), others require a specific action. Unless otherwise noted, performing a combat maneuver provokes an attack of opportunity from the target of the maneuver. If you are hit by the target, you take the damage normally and apply that amount as a penalty to the attack roll to perform the maneuver. If your target is immobilized, [[rangoric-srd/rules/Special Abilities and Conditions#^unconscious|unconscious]], or otherwise incapacitated, your maneuver automatically succeeds (treat it as if you rolled a natural 20 on the attack roll). If your target is [[rangoric-srd/rules/Special Abilities and Conditions#^stunned|stunned]], you receive a +4 bonus on your attack roll to perform a combat maneuver against it.

When you attempt to perform a combat maneuver, make an attack roll and add your CMB in place of your normal attack bonus. Add any bonuses you currently have on attack rolls due to spells, feats, and other effects. These bonuses must be applicable to the weapon or attack used to perform the maneuver. The DC of this maneuver is your target's Combat Maneuver Defense. Combat maneuvers are attack rolls, so you must roll for concealment and take any other penalties that would normally apply to an attack roll.

## Combat Maneuver Defense

Each character and creature has a Combat Maneuver Defense (or CMD) that represents its ability to resist combat maneuvers. A creature's CMD is:

**CMD = 10 + Base attack bonus + Strength modifier + Dexterity modifier + special size modifier**

The special size modifier is the one in [[#^special-size-modifier|Table: Special Size Modifier]]. Some feats and abilities grant a bonus to your CMD when resisting specific maneuvers. A creature can also add any circumstance, deflection, dodge, insight, luck, morale, profane, and sacred bonuses to AC to its CMD. Any penalties to a creature's AC also apply to its CMD. A [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]] creature does not add its Dexterity bonus to its CMD. A creature’s CMD also sets the DC of [[rangoric-srd/skills/Acrobatics#Tumbling|Acrobatics]] checks to move through squares it threatens, or through its space, without provoking attacks of opportunity.

**Determine Success**: If your attack roll equals or exceeds the CMD of the target, your maneuver is a success and has the listed effect. Some maneuvers, such as bull rush, have varying levels of success depending on how much your attack roll exceeds the target's CMD. Rolling a natural 20 while attempting a combat maneuver is always a success (except when attempting to escape from bonds), while rolling a natural 1 is always a failure.

**Stability**: Some characters and creatures are particularly sure-footed, making them harder to knock down and move around the battlefield. A bonus to CMD against bull rush also applies against drag.

## Bull Rush

You can make a bull rush as a standard action or as part of a [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]], in place of the melee attack. You can only bull rush an opponent who is no more than one size category larger than you. A bull rush attempts to push an opponent straight back without doing any harm. If you do not have the [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]] feat, or a similar ability, initiating a bull rush provokes an attack of opportunity from the target of your maneuver.

If your attack is successful, your target is pushed back 5 feet. For every 5 by which your attack exceeds your opponent's CMD you can push the target back an additional 5 feet. You can move with the target if you wish, but you must have the available movement to do so. If your attack fails, your movement ends in front of the target.

An enemy being moved by a bull rush does not provoke an attack of opportunity because of the movement unless you possess the [[rangoric-srd/feats/Greater Bull Rush|Greater Bull Rush]] feat. You cannot bull rush a creature into a square that is occupied by a solid object or obstacle. If there is another creature in the way of your bull rush, you must immediately make a combat maneuver check to bull rush that creature. You take a –4 penalty on this check for each creature being pushed beyond the first. If you are successful, you can continue to push the creatures a distance equal to the lesser result. For example, if you bull rush a goblin for a total of 15 feet, but there is another goblin 5 feet behind the first, you must make another combat maneuver check against the second goblin after having pushed the first 5 feet. If that check shows you can push the second goblin a total of 20 feet, you can continue to push both goblins another 10 feet (since the first goblin will have moved a total of 15 feet).

## Dirty Trick

You can attempt to hinder a foe in melee as a standard action. This maneuver covers any sort of situational attack that imposes a penalty on a foe for a short period of time. Examples include kicking sand into an opponent's face to blind him for 1 round, pulling down an enemy's pants to halve his speed, or hitting a foe in a sensitive spot to make him sickened for a round. The GM is the arbiter of what can be accomplished with this maneuver, but it cannot be used to impose a permanent penalty, and the results can be undone if the target spends a move action. If you do not have the [[rangoric-srd/feats/Improved Dirty Trick|Improved Dirty Trick]] feat or a similar ability, attempting a dirty trick provokes an attack of opportunity from the target of your maneuver.

If your attack is successful, the target takes a penalty. The penalty is limited to one of the following conditions: [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]], [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]], [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]], [[rangoric-srd/rules/Special Abilities and Conditions#^entangled|entangled]], [[rangoric-srd/rules/Special Abilities and Conditions#^shaken|shaken]], or [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]]. This condition lasts for 1 round. For every 5 by which your attack exceeds your opponent's CMD, the penalty lasts 1 additional round. This penalty can usually be removed if the target spends a move action. If you possess the [[rangoric-srd/feats/Greater Dirty Trick|Greater Dirty Trick]] feat, the penalty lasts for 1d4 rounds, plus 1 round for every 5 by which your attack exceeds your opponent's CMD. In addition, removing the condition requires the target to spend a standard action.

## Disarm

You can attempt to disarm your opponent in place of a melee attack. If you do not have the [[rangoric-srd/feats/Improved Disarm|Improved Disarm]] feat, or a similar ability, attempting to disarm a foe provokes an attack of opportunity from the target of your maneuver. Attempting to disarm a foe while unarmed imposes a –4 penalty on the attack.

If your attack is successful, your target drops one item it is carrying of your choice (even if the item is wielded with two hands). If your attack exceeds the CMD of the target by 10 or more, the target drops the items it is carrying in both hands (maximum two items if the target has more than two hands). If your attack fails by 10 or more, you drop the weapon that you were using to attempt the disarm. If you successfully disarm your opponent without using a weapon, you may automatically pick up the item dropped.

Some gear makes a wielder harder to disarm, such as [[rangoric-srd/equipment/weapons/Spiked Gauntlet|spiked gauntlets]] or a weapon held in a [[rangoric-srd/equipment/armor/Locked Gauntlet|locked gauntlet]].

With the [[rangoric-srd/feats/Ranged Disarm|Ranged Disarm]] feat, you can attempt a disarm with a ranged weapon.

To take an item a foe is wearing or carrying but not holding, use [[#Steal|steal]].

## Drag

You can attempt to drag a foe as a standard action. You can only drag an opponent who is no more than one size category larger than you. The aim of this maneuver is to drag a foe in a straight line behind you without doing any harm. If you do not have the [[rangoric-srd/feats/Improved Drag|Improved Drag]] feat or a similar ability, initiating a drag provokes an attack of opportunity from the target of your maneuver.

If your attack is successful, both you and your target are moved 5 feet back, with your opponent occupying your original space and you in the space behind that in a straight line. For every 5 by which your attack exceeds your opponent's CMD, you can drag the target back an additional 5 feet. You must be able to move with the target to perform this maneuver. If you do not have enough movement, the drag goes to the maximum amount of movement available to you and ends.

An enemy being moved by a drag does not provoke an attack of opportunity because of the movement unless you possess the [[rangoric-srd/feats/Greater Drag|Greater Drag]] feat. You cannot move a creature into a square that is occupied by a solid object or obstacle. If there is another creature in the way of your movement, the drag ends adjacent to that creature.

## Grapple

As a standard action, you can attempt to grapple a foe, hindering his combat options. If you do not have [[rangoric-srd/feats/Improved Grapple|Improved Grapple]], [[rangoric-srd/monsters/abilities/Grab|improved grab]], or a similar ability, attempting to grapple a foe provokes an attack of opportunity from the target of your maneuver. Humanoid creatures without two free hands attempting to grapple a foe take a –4 penalty on the combat maneuver roll. If successful, both you and the target gain the [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]] condition. If you successfully grapple a creature that is not adjacent to you, move that creature to an adjacent open space (if no space is available, your grapple fails). Although both creatures have the grappled condition, you can, as the creature that initiated the grapple, release the grapple as a free action, removing the condition from both you and the target. If you do not release the grapple, you must continue to make a check each round, as a standard action, to maintain the hold. If your target does not break the grapple, you get a +5 circumstance bonus on grapple checks made against the same target in subsequent rounds. Once you are grappling an opponent, a successful check allows you to continue grappling the foe, and also allows you to perform one of the following actions (as part of the standard action spent to maintain the grapple).

**Move**: You can move both yourself and your target up to half your speed. At the end of your movement, you can place your target in any square adjacent to you. If you attempt to place your foe in a hazardous location, such as in a _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_ or over a pit, the target receives a free attempt to break your grapple with a +4 bonus.

**Damage**: You can inflict damage to your target equal to your unarmed strike, a natural attack, or an attack made with armor spikes or a light or one-handed weapon. This damage can be either lethal or nonlethal.

**Pin**: You can give your opponent the [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]] condition. Despite pinning your opponent, you still only have the grappled condition, but you lose your Dexterity bonus to AC.

**Tie Up**: If you have your target pinned, otherwise restrained, or unconscious, you can use rope to tie him up. This works like a pin effect, but the DC to escape the bonds is equal to 20 + your Combat Maneuver Bonus (instead of your CMD). The ropes do not need to make a check every round to maintain the pin. If you are grappling the target, you can attempt to tie him up in ropes, but doing so requires a combat maneuver check at a –10 penalty. If the DC to escape from these bindings is higher than 20 + the target's CMB, the target cannot escape from the bonds, even with a natural 20 on the check.

**If You Are Grappled**: If you are grappled, you can attempt to break the grapple as a standard action by making a combat maneuver check (DC equal to your opponent's CMD; this does not provoke an attack of opportunity) or an [[rangoric-srd/skills/Escape Artist|Escape Artist]] check (with a DC equal to your opponent's CMD). If you succeed, you break the grapple and can act normally. Alternatively, if you succeed, you can become the grappler, grappling the other creature (meaning that the other creature cannot freely release the grapple without making a combat maneuver check, while you can). Instead of attempting to break or reverse the grapple, you can take any action that doesn't require two hands to perform, such as cast a spell or make an attack or full attack with a light or one-handed weapon against any creature within your reach, including the creature that is grappling you. See the [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]] condition for additional details. If you are pinned, your actions are very limited; see the [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]] condition.

**Multiple Creatures**: Multiple creatures can attempt to grapple one target. The creature that first initiates the grapple is the only one that makes a check, with a +2 bonus for each creature that assists in the grapple (using the [[rangoric-srd/combat/Combat Special Attacks#Aid Another|aid another]] action). Multiple creatures can also assist another creature in breaking free from a grapple, with each creature that assists (using the aid another action) granting a +2 bonus on the grappled creature's combat maneuver check.

## Overrun

As a standard action, taken during your move or as part of a [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]], you can attempt to overrun your target, moving through its square. You can only overrun an opponent who is no more than one size category larger than you. If you do not have the [[rangoric-srd/feats/Improved Overrun|Improved Overrun]] feat, or a similar ability, initiating an overrun provokes an attack of opportunity from the target of your maneuver. If your overrun attempt fails, you stop in the space directly in front of the opponent, or the nearest open space in front of the creature if there are other creatures occupying that space.

When you attempt to overrun a target, it can choose to avoid you, allowing you to pass through its square without requiring an attack. If your target does not avoid you, make a combat maneuver check as normal. If your maneuver is successful, you move through the target's space. If your attack exceeds your opponent's CMD by 5 or more, you move through the target's space and the target is knocked [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]]. If the target has more than two legs, add +2 to the DC of the combat maneuver attack roll for each additional leg it has.

**Mounted Overrun (Trample)**: If you attempt an overrun while mounted, your mount makes the combat maneuver check, using its own CMB. If you have the [[rangoric-srd/feats/Trample|Trample]] feat and attempt an overrun while mounted, your target may not choose to avoid you, and if you knock your opponent prone with the overrun, your mount may make one hoof attack against your opponent.

## Reposition

You can attempt to reposition a foe to a different location as a standard action. You can only reposition an opponent that is no more than one size category larger than you. A reposition attempts to force a foe to move to a different position in relation to your location without doing any harm. If you do not have the [[rangoric-srd/feats/Improved Reposition|Improved Reposition]] feat or a similar ability, attempting to reposition a foe provokes an attack of opportunity from the target of your maneuver. You cannot use this maneuver to move a foe into a space that is intrinsically dangerous, such as a pit or _[[rangoric-srd/spells/Wall of Fire|wall of fire]]_.

If your attack is successful, you may move your target 5 feet to a new location. For every 5 by which your attack exceeds your opponent's CMD, you can move the target an additional 5 feet. The target must remain within your reach at all times during this movement, except for the final 5 feet of movement, which can be to a space adjacent to your reach.

An enemy being moved by a reposition does not provoke an attack of opportunity because of the movement unless you possess the [[rangoric-srd/feats/Greater Reposition|Greater Reposition]] feat. You cannot move a creature into a square that is occupied by a solid object or obstacle.

## Steal

You can attempt to take an item from a foe as a standard action. This maneuver can be used in melee to take any item that is neither held nor hidden in a bag or pack. You must have at least one hand free (holding nothing) to attempt this maneuver. You must select the item to be taken before the check is made. Items that are simply tucked into a belt or loosely attached (such as brooches or necklaces) are the easiest to take. Items fastened to a foe (such as cloaks, sheathed weapons, or pouches) are more difficult to take, and give the opponent a +5 bonus (or greater) to his CMD. Items that are closely worn (such as armor, backpacks, boots, clothing, or rings) cannot be taken with this maneuver. Items held in the hands (such as wielded weapons or wands) also cannot be taken with the steal maneuver; you must use the [[#Disarm|disarm]] maneuver instead. The GM is the final arbiter of what items can be taken. If you do not have the [[rangoric-srd/feats/Improved Steal|Improved Steal]] feat or a similar ability, attempting to steal an object provokes an attack of opportunity from the target of your maneuver.

Although this maneuver can only be performed if the target is within your reach, you can use a whip to steal an object from a target within range with a –4 penalty on the attack roll.

If your attack is successful, you may take one item from your opponent. You must be able to reach the item to be taken (subject to GM discretion). Your enemy is immediately aware of this theft unless you possess the [[rangoric-srd/feats/Greater Steal|Greater Steal]] feat.

## Sunder

You can attempt to sunder an item held or worn by your opponent as part of an attack action in place of a melee attack. If you do not have the [[rangoric-srd/feats/Improved Sunder|Improved Sunder]] feat, or a similar ability, attempting to sunder an item provokes an attack of opportunity from the target of your maneuver.

If your attack is successful, you deal damage to the item normally. Damage that exceeds the item's hardness is subtracted from its hit points. If an item has equal to or less than half its total hit points remaining, it gains the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition. If the damage you deal would reduce the item to less than 0 hit points, you can choose to destroy it. If you do not choose to destroy it, the item is left with only 1 hit point and the broken condition. See Table: Common Armor, Weapon, and Shield Hardness and Hit Points.

**Table: Common Armor, Weapon, and Shield Hardness and Hit Points** ^table-hardness-and-hit-points

| Weapon or Shield               | Hardness    | HP (1)          |
| ------------------------------ | ----------- | --------------- |
| Light blade                    | 10          | 2               |
| One-handed blade               | 10          | 5               |
| Two-handed blade               | 10          | 10              |
| Light metal-hafted weapon      | 10          | 10              |
| One-handed metal-hafted weapon | 10          | 20              |
| Two-handed metal-hafted weapon | 10          | 40              |
| Light hafted weapon            | 5           | 2               |
| One-handed hafted weapon       | 5           | 5               |
| Two-handed hafted weapon       | 5           | 10              |
| Projectile weapon              | 5           | 5               |
| Armor                          | special (2) | armor bonus x 5 |
| Buckler                        | 10          | 5               |
| Light wooden shield            | 5           | 7               |
| Heavy wooden shield            | 5           | 15              |
| Light steel shield             | 10          | 10              |
| Heavy steel shield             | 10          | 20              |
| Tower shield                   | 5           | 20              |

1 _The hp value given is for Medium armor, weapons, and shields. Divide by 2 for each size category of the item smaller than Medium, or multiply it by 2 for each size category larger than Medium._

2 _Varies by material._

Which row an item uses, and the hardness of armor, are in [[rangoric-srd/rules/Carrying, Movement, and Exploration#Breaking Items|Breaking Items]].

## Trip

You can attempt to trip your opponent in place of a melee attack. You can only trip an opponent who is no more than one size category larger than you. If you do not have the [[rangoric-srd/feats/Improved Trip|Improved Trip]] feat, or a similar ability, initiating a trip provokes an attack of opportunity from the target of your maneuver.

If your attack exceeds the target's CMD, the target is knocked [[rangoric-srd/rules/Special Abilities and Conditions#^prone|prone]]. If your attack fails by 10 or more, you are knocked prone instead. If the target has more than two legs, add +2 to the DC of the combat maneuver attack roll for each additional leg it has. Some creatures—such as oozes, creatures without legs, and flying creatures—cannot be tripped.

**Tripping a Mounted Opponent**: If you trip a mounted opponent, you pull the rider from his mount.

**Tripping with a Weapon**: Some weapons can be used to make trip attacks. If you fail by 10 or more while tripping with one, you can drop the weapon instead of being knocked prone.

**Tripping at Range**: With the [[rangoric-srd/feats/Ranged Trip|Ranged Trip]] feat, you can attempt a trip with a ranged weapon. Some ranged weapons, such as [[rangoric-srd/equipment/weapons/Bolas|bolas]], can make trip attacks without it.
