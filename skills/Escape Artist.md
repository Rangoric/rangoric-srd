---
srd-type: "skill"
section: "Skills"
key-ability: "Dex"
armor-check-penalty: true
status: draft
pi-review: scanned 2026-10-15
tags: [core]
cards:
  - id: escape-artist-rank
    name: "Escape Artist Rank"
    tags: [skill-rank, trait-skill/vagabond-child, trait-skill/wisdom-in-the-flesh]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: escape-artist-rank
        minimum: 1
    on: Escape Artist
    type: ranks
    magnitude: 1
  - id: query-skill-escape-artist-trained
    name: "Escape Artist Trained"
    tags: [query]
    steps:
      - add-value: Escape Artist
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-escape-artist-class-bonus
    name: "Escape Artist Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-escape-artist-trained
      - multiply-value: Escape Artist
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-escape-artist-ability
    name: "Escape Artist Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-dexterity-modifier
      - multiply-query: query-skill-own-ability
        query-params:
          skill: Escape Artist
      - add-query: query-skill-wisdom-ability
        query-params:
          skill: Escape Artist
  - id: query-skill-escape-artist
    name: "Escape Artist"
    tags: [query]
    steps:
      - add-value: Escape Artist
        best-of: [competence, insight, skill-focus, trait, blinded]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-escape-artist-ability
      - add-query: query-skill-escape-artist-class-bonus
      - add-query: query-skill-armor-check-penalty
        query-params:
          ignored: Escape Artist Armor Check Penalty Ignored
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-escape-artist
    name: "Class Skill: Escape Artist"
    short-name: "Escape Artist"
    tags: [class-skill]
    on: Escape Artist
    type: class-skill
    magnitude: 1
---

# Escape Artist

**Check**: The table below gives the DCs to escape various forms of restraints.

_Ropes_: Your Escape Artist check is opposed by the binder’s Fieldcraft check. Since it’s easier to tie someone up than to escape from being tied up, the binder gets a +10 bonus on his or her check.

_Manacles and Masterwork Manacles_: The DC for manacles is set by their construction.

_Tight Space_: The DC noted on the table is for getting through a space where your head fits but your shoulders don’t. If the space is long you may need to make multiple checks. You can’t get through a space that your head does not fit through.

_Grappler_: You can make an Escape Artist check against your enemy’s [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|CMD]] to get out of a [[rangoric-srd/combat/Combat Maneuvers#Grapple|grapple]] or out of the [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]] condition (so that you’re only [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]]).

| Restraint                                                                              | Escape Artist DC                 |
| -------------------------------------------------------------------------------------- | -------------------------------- |
| Ropes                                                                                  | Binder’s Fieldcraft check at +10 |
| Net, animate rope spell, command plants spell, control plants spell, or entangle spell | 20                               |
| Snare spell                                                                            | 23                               |
| Manacles                                                                               | 30                               |
| Tight space                                                                            | 30                               |
| Masterwork manacles                                                                    | 35                               |
| Grappler                                                                               | Grappler’s CMD                   |
| Extremely tight space                                                                  | 80                               |
| Pass through a wall of force                                                           | 120                              |

**Action**: Making an Escape Artist check to escape from rope bindings, manacles, or other restraints (except a grappler) requires 1 minute of work. Escaping from a net or an animate rope, command plants, control plants, or entangle spell is a full action. Escaping from a grapple or pin is a standard action. Squeezing through a tight space takes at least 1 minute, maybe longer, depending on how long the space is.

**Try Again**: Varies. You can make another check after a failed check if you’re squeezing your way through a tight space, making multiple checks. If the situation permits, you can make additional checks, or even take 20, as long as you’re not being actively opposed.

## Advanced Uses

The character can pass through spaces smaller than his or her head, or even through a wall of force.

_Extremely Tight Space_: This is the DC for getting through a space when one’s head shouldn’t even be able to fit; this can be as small as 2 inches square for Medium-size creatures. Halve this limit for each size category less than Medium-size; double it for each size category greater than Medium-size. If the space is long, such as in a chimney, multiple checks may be called for.

_Pass through Wall of Force_: This allows a character to find a gap of weakness in a wall of force (or similar force effect) and squeeze through it.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: If you take a –10 penalty, the time required to use this skill is halved; escaping a grapple or pin is a move action, and escaping a net, animate rope, _command plants,_ or control plants spell is a standard action.

**10 Ranks**: You can attempt to escape from any entangling effect as a standard action with an Escape Artist check (DC = 20 + the effect's attack bonus). You can attempt an Escape Artist check as a move action to set the DC for a creature to escape from ropes or bindings; you gain a +10 bonus on the check if you instead attempt it as a full action.

**15 Ranks**: You can escape any entangling effect (as above) as a move action. As a standard action, you can attempt an Escape Artist check (DC = 30 + the effect's attack bonus) to suppress a _slow_ or paralysis effect for 1 round, plus 1 round for every 5 by which you exceed the DC. This action counts as purely mental for the purpose of being able to take it while paralyzed.

**20 Ranks**: You can escape being entangled, grappled, or pinned as an immediate action with an Escape Artist check (DC = the effect's DC + 10 or the attacker's CMB + 10). You can attempt to suppress a _slow_ or paralysis effect as a standard action (increasing the DC by 10), a move action (increasing the DC by 15), or an immediate action (increasing the DC by 20).
