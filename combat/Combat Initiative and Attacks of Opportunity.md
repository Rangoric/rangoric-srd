---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-initiative
    name: "Initiative"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - add-value: Initiative
        best-of: [trait]
        sum-of: [ancestry, untyped, penalty]
      - add-query: query-nonproficiency-penalty
      - add-query: query-sprightly-armor-initiative
      - add-query: query-wisdom-to-initiative
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-initiative-natural-20
    name: "Initiative Natural 20"
    tags: [query]
    steps:
      - add-value: Initiative Natural 20
        best-of: [base]
      - at-most: 1
  - id: query-flat-footed-no-attacks-of-opportunity # 1 while flat-footed without Combat Reflexes: no attacks of opportunity
    name: "Flat-Footed: No Attacks of Opportunity"
    tags: [query]
    steps:
      - add-value: Attacks Of Opportunity While Flat-Footed
        best-of: [base]
      - at-most: 1
      - multiply: -1
      - add-query: query-flat-footed
      - at-least: 0
  - id: query-no-attacks-of-opportunity # 1 while something bars attacks of opportunity: total defense, Litany of Sloth
    name: "No Attacks of Opportunity"
    tags: [query]
    steps:
      - add-value: No Attacks Of Opportunity
        best-of: [base]
      - at-most: 1
  - id: query-no-defensive-casting # 1 while something bars casting on the defensive: Litany of Sloth; asked of the caster
    name: "No Defensive Casting"
    tags: [query]
    steps:
      - add-value: No Defensive Casting
        best-of: [base]
      - at-most: 1
  - id: action-attack-of-opportunity # made by the game once it has decided one is provoked; never offered on a turn
    base: action-attack-steps
    name: "Attack of Opportunity"
    tags: [attack-of-opportunity]
    on: Attack Barred # a single melee attack, with a weapon that threatens
    type: base
    magnitude: 1
    for: self
    for-query: query-weapon-no-attack-of-opportunity
    actor-prerequisites:
      - query: query-flat-footed-no-attacks-of-opportunity
        maximum: 0
      - query: query-no-attacks-of-opportunity # "You can't make attacks of opportunity while using total defense"
        maximum: 0
      - query: query-nauseated # "unable to attack"
        maximum: 0
      - query: query-panicked # can take no action but to flee, and doesn't attack even when cornered
        maximum: 0
  - id: query-weapon-no-attack-of-opportunity # 1 for an attack that can't be an attack of opportunity
    name: "No Attack of Opportunity"
    tags: [query]
    steps:
      - count-subject-tags: unarmed # unarmed, and not considered armed: no threat
      - subtract-query: query-weapon-considered-armed
      - at-least: 0
      - count-subject-tags: ranged # a single melee attack
      - add-query: query-weapon-threatens-nothing
      - at-most: 1
  - id: query-weapon-threatens-nothing # 1 or more for an attack whose weapon threatens no area (the whip, the pike), unless it threatens past its wielder's natural reach (Improved Whip Mastery); asked about an attack
    name: "Threatens Nothing"
    tags: [query]
    steps:
      - count-subject-tags: no-attacks-of-opportunity
      - subtract-query: query-weapon-threatens-past-natural-reach
      - at-least: 0
  - id: query-weapon-threatens-past-natural-reach # how far past its wielder's natural reach an attack threatens, in feet (Improved Whip Mastery's 5), never farther than it reaches; 0 for one that threatens as far as it reaches; asked about an attack
    name: "Threatens Past Natural Reach"
    tags: [query]
    steps:
      - add-value: Threatens Past Natural Reach
        best-of: [base]
      - at-least: 0
  - id: query-attacks-of-opportunity # how many attacks of opportunity a character makes in a round; the game counts them
    name: "Attacks of Opportunity"
    tags: [query]
    steps:
      - add: 1
      - add-query: query-combat-reflexes-attacks-of-opportunity
      - add-value: Attacks Of Opportunity # Quick Reflexes while raging, Battle Master
        sum-of: [untyped]
  - id: query-defensive-casting-dc-increase # asked of a foe who threatens the caster: how much harder he makes casting on the defensive (Disruptive); the most any one foe adds counts
    name: "Defensive Casting DC Increase"
    tags: [query]
    steps:
      - add-value: Defensive Casting DC
        best-of: [base]
        sum-of: [untyped]
  - id: query-failed-defensive-casting-provokes # 1 for a foe whom a spell lost by casting it on the defensive gives an attack of opportunity (Spellbreaker)
    name: "Failed Defensive Casting Provokes"
    tags: [query]
    steps:
      - add-value: Failed Defensive Casting Provokes
        best-of: [base]
      - at-most: 1
  - id: query-defensive-casting-provokes # 1 for a foe whom a spell cast on the defensive gives an attack of opportunity once it is complete (Counterstrike)
    name: "Defensive Casting Provokes"
    tags: [query]
    steps:
      - add-value: Defensive Casting Provokes
        best-of: [base]
      - at-most: 1
  - id: halted # Stand Still: no more move actions this round; until the turn of the one halted ends, whoever made it
    name: "Halted"
    tags: [penalty, unique]
    counts-by: holder
    scalars:
      - id: duration-remaining
    each-round:
      - count-down: duration-remaining
    ends-at: turn-end
  - id: query-halted # 1 while halted; the game asks it after each attack of opportunity a move provoked
    name: "Halted"
    tags: [query]
    steps:
      - add-query: query-card-by-id
        query-params:
          id: halted
---

## Combat

### Initiative

**Initiative Checks**: At the start of a battle, each combatant makes an initiative check. A combatant who joins the battle later makes an initiative check on joining. An initiative check is a Dexterity check. Each character applies his or her Dexterity modifier to the roll. Characters act in order, counting down from highest result to lowest. In every round that follows, the characters act in the same order (unless a character takes an action that results in his or her initiative changing; see Special Initiative Actions). If two or more combatants have the same initiative check result, the combatants who are tied act in order of total initiative modifier (highest first). If there is still a tie, the tied characters should roll again to determine which one of them goes before the other.

**Flat-Footed**: At the start of a battle, before you have had a chance to act (specifically, before your first regular turn in the initiative order), you are flat-footed. You can’t use your Dexterity bonus to AC (if any) while flat-footed. Barbarians and rogues have the uncanny dodge extraordinary ability, which allows them to avoid losing their Dexterity bonus to AC due to being flat-footed. A flat-footed character can’t make attacks of opportunity.

**Inaction**: Even if you can’t take actions, you retain your initiative score for the duration of the encounter.

##### Surprise

When a combat starts, if you are not aware of your opponents and they are aware of you, you’re surprised.

###### Determining Awareness

Sometimes all the combatants on a side are aware of their opponents, sometimes none are, and sometimes only some of them are. Sometimes a few combatants on each side are aware and the other combatants on each side are unaware.

Determining awareness may call for Perception checks, or other checks.

**The Surprise Round**: If some but not all of the combatants are aware of their opponents, a surprise round happens before regular rounds begin. Any combatants aware of the opponents can act in the surprise round. In initiative order (highest to lowest), combatants who started the battle aware of their opponents each take a standard or move action during the surprise round. You can also take free and swift actions during the surprise round. If no one or everyone is surprised, no surprise round occurs.

**Unaware Combatants**: Combatants who are unaware at the start of battle don’t get to act in the surprise round. Unaware combatants are flat-footed because they have not acted yet, so they lose any Dexterity bonus to AC.

### Attacks of Opportunity

Sometimes a combatant in a melee lets her guard down. In this case, combatants near her can take advantage of her lapse in defense to attack her for free. These free attacks are called attacks of opportunity.

**Threatened Squares**: You threaten all squares into which you can make a melee attack, even when it is not your action. Generally, that means everything in all squares adjacent to your space (including diagonally). An enemy that takes certain actions while in a threatened square provokes an attack of opportunity from you. If you’re unarmed, you don’t normally threaten any squares and thus can’t make attacks of opportunity.

_Reach Weapons_: Most creatures of Medium or smaller size have a reach of only 5 feet. This means that they can make melee attacks only against creatures up to 5 feet (1 square) away. However, Small and Medium creatures wielding reach weapons threaten more squares than a typical creature. In addition, most creatures larger than Medium have a natural reach of 10 feet or more.

**Provoking an Attack of Opportunity**: Two kinds of actions can provoke attacks of opportunity: moving out of a threatened square and performing an action within a threatened square.

_Moving_: Moving out of a threatened square usually provokes an attack of opportunity from the threatening opponent. There are two common methods of avoiding such an attack—the [[rangoric-srd/combat/Combat Actions#Take 5-Foot Step|5-foot-step]] and the [[rangoric-srd/combat/Combat Actions#Withdraw|withdraw]] action.

_Performing a Distracting Act_: Some actions, when performed in a threatened square, provoke attacks of opportunity as you divert your attention from the battle. Table: Actions in Combat notes many of the actions that provoke attacks of opportunity.

Remember that even actions that normally provoke attacks of opportunity may have exceptions to this rule.

**Making an Attack of Opportunity**: An attack of opportunity is a single melee attack, and you can only make one per round. You don’t have to make an attack of opportunity if you don’t want to.

An experienced character gets additional regular melee attacks (by using the full attack action), but at a lower attack bonus. You make your attack of opportunity, however, at your normal attack bonus—even if you’ve already attacked in the round.

An attack of opportunity “interrupts” the normal flow of actions in the round. If an attack of opportunity is provoked, immediately resolve the attack of opportunity, then continue with the next character’s turn (or complete the current turn, if the attack of opportunity was provoked in the midst of a character’s turn).

_Combat Reflexes and Additional Attacks of Opportunity_: If you have the Combat Reflexes feat you can add your Dexterity modifier to the number of attacks of opportunity you can make in a round. This feat does not let you make more than one attack for a given opportunity, but if the same opponent provokes two attacks of opportunity from you, you could make two separate attacks of opportunity (since each one represents a different opportunity). Moving out of more than one square threatened by the same opponent in the same round doesn’t count as more than one opportunity for that opponent. All these attacks are at your full normal attack bonus.
