---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: channel-positive-energy
    name: "Channel Positive Energy"
    tags: [channel-energy-kind, channel-energy-kind/positive, abstract]
    scalars:
      - id: uses-spent
  - id: channel-negative-energy
    name: "Channel Negative Energy"
    tags: [channel-energy-kind, channel-energy-kind/negative, abstract]
    scalars:
      - id: uses-spent
  - id: query-channel-energy
    name: "Channel Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind
  - id: query-channel-positive-energy
    name: "Channel Positive Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind/positive
  - id: query-channel-negative-energy
    name: "Channel Negative Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: channel-energy-kind/negative
  - id: query-channel-undead
    name: "Undead to Channeled Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-template: negative-energy-affinity
  - id: query-channel-living
    name: "Living to Channeled Energy"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/undead
      - count-cards-by-template: negative-energy-affinity
      - count-cards-by-tags: creature-type/construct
      - multiply: -1
      - add: 1
      - at-least: 0
---

## Combat

### Special Attacks

**Table: Special Attacks**

| Special Attack                                                    | Brief Description                                                                      |
| ----------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
| [[#Aid Another\|Aid another]]                                     | Grant an ally a +2 bonus on attacks or AC                                              |
| [[rangoric-srd/combat/Combat Maneuvers#Bull Rush\|Bull rush]]     | Push an opponent back 5 feet or more (combat maneuver)                                 |
| [[#Charge\|Charge]]                                               | Move up to twice your speed and attack with +2 bonus                                   |
| [[rangoric-srd/combat/Combat Maneuvers#Disarm\|Disarm]]           | Make an opponent drop what it’s holding (combat maneuver)                              |
| [[rangoric-srd/combat/Combat Maneuvers#Dirty Trick\|Dirty trick]] | Blind, dazzle, deafen, entangle, shake or sicken an opponent briefly (combat maneuver) |
| [[rangoric-srd/combat/Combat Maneuvers#Drag\|Drag]]               | Pull an opponent along behind you (combat maneuver)                                    |
| [[#Feint\|Feint]]                                                 | Negate your opponent’s Dex bonus to AC                                                 |
| [[rangoric-srd/combat/Combat Maneuvers#Grapple\|Grapple]]         | Hold an opponent (combat maneuver)                                                     |
| [[#Mounted Combat\|Mounted Combat]]                               | Fight while riding a mount.                                                            |
| [[rangoric-srd/combat/Combat Maneuvers#Overrun\|Overrun]]         | Move through an opponent’s space (combat maneuver)                                     |
| [[rangoric-srd/combat/Combat Maneuvers#Reposition\|Reposition]]   | Move an opponent within your reach (combat maneuver)                                   |
| [[rangoric-srd/combat/Combat Maneuvers#Steal\|Steal]]             | Take an item an opponent isn’t holding (combat maneuver)                               |
| [[rangoric-srd/combat/Combat Maneuvers#Sunder\|Sunder]]           | Damage an item an opponent holds or wears (combat maneuver)                            |
| [[#Throw Splash Weapon\|Throw splash weapon]]                     | Throw container of dangerous liquid at target                                          |
| [[rangoric-srd/combat/Combat Maneuvers#Trip\|Trip]]               | Knock an opponent prone (combat maneuver)                                              |
| [[#Channel Energy\|Channel energy]]                               | Release positive (or negative) energy in a burst that heals or harms                   |
| [[#Two-Weapon Fighting\|Two-weapon fighting]]                     | Fight with a weapon in each hand                                                       |

##### Aid Another

In melee combat, you can help a friend attack or defend by distracting or interfering with an opponent. If you’re in position to make a melee attack on an opponent that is engaging a friend in melee combat, you can attempt to aid your friend as a standard action. You make an attack roll against AC 10. If you succeed, your friend gains either a +2 bonus on his next attack roll against that opponent or a +2 bonus to AC against that opponent’s next attack (your choice), as long as that attack comes before the beginning of your next turn. Multiple characters can aid the same friend, and similar bonuses stack.

You can also use this standard action to help a friend in other ways, such as when he is affected by a spell, or to assist another character’s skill check.

##### Bull Rush

A bull rush is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|Bull Rush]].

##### Charge

Charging is a special full action that allows you to move up to twice your speed and attack during the action. However, it carries tight restrictions on how you can move.

**Movement During a Charge**: You must move before your attack, not after. You must move at least 10 feet (2 squares) and may move up to double your speed directly toward the designated opponent. You must have a clear path toward the opponent, and nothing can hinder your movement (such as difficult terrain or obstacles). Here’s what it means to have a clear path. First, you must move to the closest space from which you can attack the opponent. (If this space is occupied or otherwise blocked, you can’t charge.) Second, if any line from your starting space to the ending space passes through a square that blocks movement, slows movement, or contains a creature (even an ally), you can’t charge. (Helpless creatures don’t stop a charge.)

If you don’t have line of sight to the opponent at the start of your turn, you can’t charge that opponent.

You can’t take a 5-foot step in the same round as a charge.

If you move a distance equal to your speed or less, you can also draw a weapon during a charge attack if your base attack bonus is at least +1.

If you are able to take only a standard action on your turn, you can still charge, but you are only allowed to move up to your speed (instead of up to double your speed) and you cannot draw a weapon unless you possess the [[rangoric-srd/feats/Quick Draw|Quick Draw]] feat. You can’t use this option unless you are restricted to taking only a standard action on your turn.

**Attacking on a Charge**: After moving, you may make a single melee attack. You get a +2 bonus on the attack roll. and take a –2 penalty to your AC until the start of your next turn.

You can make a [[rangoric-srd/combat/Combat Maneuvers#Bull Rush|bull rush]] in place of the attack, or an [[rangoric-srd/combat/Combat Maneuvers#Overrun|overrun]] as part of the charge.

Even if you have extra attacks, such as from having a high enough base attack bonus or from using multiple weapons, you only get to make one attack during a charge.

**Lances and Charge Attacks**: A lance deals double damage if employed by a mounted character in a charge.

Weapons Readied against a Charge: Spears, tridents, and certain other piercing weapons deal double damage when readied (set) and used against a charging character.

##### Disarm

A disarm is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Disarm|Disarm]].

##### Feint

Feinting is a standard action. To feint, make a [[rangoric-srd/skills/Deception|Deception]] check. The DC of this check is equal to 10 + your opponent’s base attack bonus + your opponent’s Wisdom modifier. If your opponent is trained in [[rangoric-srd/skills/Sense Motive|Sense Motive]], the DC is instead equal to 10 + your opponent’s Sense Motive bonus, if higher. If your check succeeds, the next melee attack you make against the target does not allow him to use his Dexterity bonus to AC (if any). This attack must be made on or before your next turn.

When feinting in this way against a nonhumanoid you take a –4 penalty. Against a creature of animal Intelligence (1 or 2), you take a –8 penalty. Against a nonintelligent creature, it’s impossible.

Feinting in combat does not provoke attacks of opportunity.

**Feinting as a Move Action**: With the [[rangoric-srd/feats/Improved Feint|Improved Feint]] feat, you can attempt a feint as a move action instead of as a standard action.

##### Grapple

A grapple is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Grapple|Grapple]].

##### Mounted Combat

**Horses in Combat**: Warhorses and warponies can serve readily as combat steeds. Mounts that do not possess combat training, however, are frightened by combat. If you don’t dismount, you must make a DC 20 Animal Handling check each round as a move action to control such a mount. If you succeed, you can perform a standard action after the move action. If you fail, the move action becomes a full action and you can’t do anything else until your next turn.

Your mount acts on your initiative count as you direct it. You move at its speed, but the mount uses its action to move.

A horse (not a pony) is a Large creature and thus takes up a space 10 feet (2 squares) across. For simplicity, assume that you share your mount’s space during combat.

**Combat while Mounted**: With a DC 5 Animal Handling check, you can guide your mount with your knees so as to use both hands to attack or defend yourself. This is a free action.

When you attack a creature smaller than your mount that is on foot, you get the +1 bonus on melee attacks for being on higher ground. If your mount moves more than 5 feet, you can only make a single melee attack. Essentially, you have to wait until the mount gets to your enemy before attacking, so you can’t make a full attack. Even at your mount’s full speed, you don’t take any penalty on melee attacks while mounted.

If your mount charges, you also take the AC penalty associated with a charge. If you make an attack at the end of the charge, you receive the bonus gained from the charge. When charging on horseback, you deal double damage with a lance (see [[#Charge|Charge]]).

You can use ranged weapons while your mount is taking a double move, but at a –4 penalty on the attack roll. You can use ranged weapons while your mount is running (quadruple speed), at a –8 penalty. In either case, you make the attack roll when your mount has completed half its movement. You can make a full attack with a ranged weapon while your mount is moving. Likewise, you can take move actions normally

**Casting Spells while Mounted**: You can cast a spell normally if your mount moves up to a normal move (its speed) either before or after you cast. If you have your mount move both before and after you cast a spell, then you’re casting the spell while the mount is moving, and you have to make a Concentration check due to the vigorous motion (DC 10 + spell level) or lose the spell. If the mount is running (quadruple speed), you can cast a spell when your mount has moved up to twice its speed, but your Concentration check is more difficult due to the violent motion (DC 15 + spell level).

**If Your Mount Falls in Battle**: If your mount falls, you have to succeed on a DC 15 Animal Handling check to make a soft fall and take no damage. If the check fails, you take 1d6 points of damage.

**If You Are Dropped**: If you are knocked unconscious, you have a 50% chance to stay in the saddle (or 75% if you’re in a military saddle). Otherwise you fall and take 1d6 points of damage. Without you to guide it, your mount avoids combat.

##### Overrun

An overrun is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Overrun|Overrun]].

##### Sunder

A sunder is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Sunder|Sunder]].

##### Throw Splash Weapon

A splash weapon is a ranged weapon that breaks on impact, splashing or scattering its contents over its target and nearby creatures or objects. To attack with a splash weapon, make a ranged touch attack against the target. Thrown weapons require no weapon proficiency, so you don’t take the –4 nonproficiency penalty. A hit deals direct hit damage to the target, and splash damage to all creatures within 5 feet of the target. If the target is Large or larger, you choose one of its squares and the splash damage affects creatures within 5 feet of that square. Only the target (or a creature in the targeted square) can take precision-based damage (such as sneak attack) from a splash weapon; if you don’t target a creature, or no one is in the targeted square, the splash weapon deals no precision-based damage.

You can instead target a specific grid intersection. Treat this as a ranged attack against AC 5. However, if you target a grid intersection, creatures in all adjacent squares are dealt the splash damage, and the direct hit damage is not dealt to any creature. (You can’t target a grid intersection occupied by a creature, such as a Large or larger creature; in this case, you’re aiming at the creature.)

If you miss the target (whether aiming at a creature or a grid intersection), roll 1d8. This determines the misdirection of the throw, with 1 falling short (off-target in a straight line toward the thrower) and 2 through 8 counting clockwise around the grid intersection or target creature. Then, count a number of squares in the indicated direction equal to the range increment of the throw.

After you determine where the weapon landed, it deals splash damage to all creatures in that square and in all adjacent squares.

##### Trip

A trip is a [[rangoric-srd/combat/Combat Maneuvers|combat maneuver]]; see [[rangoric-srd/combat/Combat Maneuvers#Trip|Trip]].

##### Channel Energy

Some characters can release a wave of energy by channeling the power of their faith through a holy (or unholy) symbol. This energy can be used to cause or heal damage, depending on the type of energy channeled and the creatures targeted. Each class that grants channel energy says how many times per day it can be used and the character’s level for channeling (an effective cleric level).

**Positive and Negative Energy**: Positive energy can deal damage to undead creatures or heal living creatures. Negative energy can deal damage to living creatures or heal undead creatures. A class that grants channel energy says which kind a character channels.

**Effect**: Channeling energy causes a burst that affects all creatures of one type (either undead or living) in a 30-foot radius centered on the channeler. The amount of damage dealt or healed is equal to 1d6 points of damage plus 1d6 points of damage for every two effective cleric levels beyond 1st (2d6 at 3rd, 3d6 at 5th, and so on). Channeled energy attacks the Will of each creature it damages, and a miss halves the damage. Its attack bonus is equal to 1/2 the channeler’s effective cleric level + the channeler’s Charisma modifier. Creatures healed by channeled energy cannot exceed their maximum hit point total—all excess healing is lost. Channeling energy is a standard action that does not provoke an attack of opportunity. The channeler can choose whether or not to include herself in this effect, and must be able to present her holy symbol to use this ability.

**Turning and Commanding Undead**: Channel energy alone doesn't turn or command undead. Instead of a burst, the [[rangoric-srd/feats/Turn Undead|Turn Undead]] and [[rangoric-srd/feats/Command Undead (Feat)|Command Undead]] feats each spend one use of channel energy to turn or command undead, and so does any other power to turn or command creatures (such as a domain's). Anything that grants extra turning attempts (such as the [[rangoric-srd/feats/Extra Channel|Extra Channel]] feat) grants that many extra uses of channel energy, and anything that spends turning attempts (such as the Divine Might feat) spends uses of channel energy. ^channel-energy

##### Two-Weapon Fighting

If you wield a second weapon in your off hand, you can get one extra attack per round with that weapon. You suffer a –6 penalty with your regular attack or attacks with your primary hand and a –10 penalty to the attack with your off hand when you fight this way. You can reduce these penalties in two ways:

- If your off-hand weapon is light, the penalties are reduced by 2 each. (An unarmed strike is always considered light.)

- The Two-Weapon Fighting feat lessens the primary hand penalty by 2, and the off-hand penalty by 6.

  Table: Two-Weapon Fighting Penalties summarizes the interaction of all these factors.

**Table: Two-Weapon Fighting Penalties**

| Circumstances                                         | Primary Hand | Off Hand |
| ----------------------------------------------------- | ------------ | -------- |
| Normal penalties                                      | –6           | –10      |
| Off-hand weapon is light                              | –4           | –8       |
| Two-Weapon Fighting feat                              | –4           | –4       |
| Off-hand weapon is light and Two-Weapon Fighting feat | –2           | –2       |

**Double Weapons**: You can use a double weapon to make an extra attack with the off-hand end of the weapon as if you were fighting with two weapons. The penalties apply as if the off-hand end of the weapon were a light weapon.

**Thrown Weapons**: The same rules apply when you throw a weapon from each hand. Treat a dart or shuriken as a light weapon when used in this manner, and treat a bolas, javelin, net, or sling as a one-handed weapon.
