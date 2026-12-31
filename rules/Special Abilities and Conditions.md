---
srd-type: "overview"
section: "Rules"
status: draft
pi-review: scanned 2026-10-15
decks: # top-level
  - id: becoming-even-more-fearful # the stronger condition a fear effect made, held inside that effect's card
    name: "Becoming Even More Fearful"
    capacity:
      - tag: [frightened, panicked]
        value: 1
cards:
  - id: darkvision
    name: "Darkvision"
    tags: [ancestry-slot/darkvision]
  - id: query-evasion # 1 while the character has evasion (Evasion and Improved Evasion); none while helpless
    name: "Evasion"
    tags: [query]
    steps:
      - add-value: Evasion
        best-of: [base]
      - at-least: 0
      - at-most: 1
      - multiply-query: query-not-helpless
  - id: query-improved-evasion # 1 while the character has improved evasion; none while helpless
    name: "Improved Evasion"
    tags: [query]
    steps:
      - add-value: Improved Evasion
        best-of: [base]
      - at-least: 0
      - at-most: 1
      - multiply-query: query-not-helpless
  - id: query-fortitude-evasion # 1 while the character has evasion on Fortitude (stalwart); none while helpless
    name: "Evasion on Fortitude"
    tags: [query]
    steps:
      - add-value: Fortitude Evasion
        best-of: [base]
      - at-least: 0
      - at-most: 1
      - multiply-query: query-not-helpless
  - id: query-will-evasion # 1 while the character has evasion on Will (stalwart); none while helpless
    name: "Evasion on Will"
    tags: [query]
    steps:
      - add-value: Will Evasion
        best-of: [base]
      - at-least: 0
      - at-most: 1
      - multiply-query: query-not-helpless
  - id: query-damage-type-resistance # how much damage of one type is ignored per attack (Resistance to Energy)
    name: "Damage Type Resistance"
    tags: [query]
    params: [damage-type]
    steps:
      - add-value: $damage-type
        best-of: [resistance]
      - at-least: 0
  - id: query-damage-type-immunity # 1 while damage of one type is never taken (Fire Immunity, Cold Immunity)
    name: "Damage Type Immunity"
    tags: [query]
    params: [damage-type]
    steps:
      - add-value: $damage-type
        best-of: [immunity]
      - at-least: 0
      - at-most: 1
  - id: exhausted
    name: "Exhausted"
    tags: [penalty, exhausted, cannot-run, half-speed] # moves at half speed, can't run or charge
    effects:
      - on: Strength
        type: penalty
        magnitude: -6
      - on: Dexterity
        type: penalty
        magnitude: -6
  - id: query-exhausted
    name: "Exhausted Cards"
    tags: [query]
    steps:
      - count-cards-by-tags: exhausted
  - id: fatigued
    name: "Fatigued"
    tags: [penalty, fatigued, cannot-run] # can neither run nor charge
    effects:
      - on: Strength
        type: penalty
        magnitude: -2
      - on: Dexterity
        type: penalty
        magnitude: -2
  - id: query-fatigued
    name: "Fatigued Cards"
    tags: [query]
    steps:
      - count-cards-by-tags: fatigued
  - id: light-blindness
    name: "Light Blindness"
    tags: [ancestry-slot/light-blindness]
  - id: light-sensitivity
    name: "Light Sensitivity"
    tags: [ancestry-slot/light-sensitivity]
  - id: low-light-vision
    name: "Low-Light Vision"
    tags: [ancestry-slot/low-light-vision]
  - id: prone
    name: "Prone"
    tags: [penalty, unique, cannot-run] # moves only by crawling: Crawl and Crawl 5 Feet, below
    effects:
      - on: Melee # –4 on melee attack rolls
        type: penalty
        magnitude: -4
      - on: Attack Barred # no ranged weapon but a crossbow (or a firearm, equipment/Firearms)
        type: base
        magnitude: 1
        for-query: query-weapon-barred-prone
      - on: AC # +4 against ranged attacks
        type: untyped
        magnitude: 4
        for-tags: ranged
      - on: AC # –4 against melee attacks
        type: penalty
        magnitude: -4
        for-tags: melee
    decks:
      - id: actions
        name: "Actions"
        cards: [action-stand-up, action-crawl, action-crawl-5-feet]
  - id: query-weapon-barred-prone # 1 for a ranged attack a prone wielder can't make
    name: "Barred While Prone"
    tags: [query]
    steps:
      - count-subject-tags: weapon-group/crossbows
      - add-query: query-weapon-is-firearm
      - add-value: Usable While Prone # Prone Slinger's sling
        best-of: [base]
      - multiply: -1
      - count-subject-tags: ranged
      - at-least: 0
  - id: entangled # ensnared: -2 on attack rolls and -4 Dexterity, half speed, no running; its own type, so two count once
    name: "Entangled"
    tags: [penalty, half-speed, cannot-run]
    scalars: # what it takes to get free, from the item that entangles (equipment/weapons/Net); 0 where none is written
      - id: escape-dc # the Escape Artist DC to slip free (a full action)
      - id: burst-dc # the Strength DC to burst or break it (a full action)
      - id: hit-points # the item's hit points
    effects:
      - on: Melee # -2 on all attack rolls (and melee combat maneuver checks: query-melee-maneuver)
        type: entangled
        magnitude: -2
      - on: Ranged
        type: entangled
        magnitude: -2
      - on: Dexterity
        type: entangled
        magnitude: -4
  - id: shaken # -2 on attack rolls, defenses, skill checks and ability checks (query-condition-penalty); two count once
    name: "Shaken"
    tags: [penalty, shaken]
    decks: [becoming-even-more-fearful]
    when-added: # made shaken while shaken: frightened; while frightened or panicked: panicked (Becoming Even More Fearful)
      - add-card: frightened
        deck: becoming-even-more-fearful
        prerequisites:
          - query: query-shaken
            minimum: 1
          - query: query-frightened
            maximum: 0
          - query: query-panicked
            maximum: 0
      - add-card: panicked
        deck: becoming-even-more-fearful
        prerequisites:
          - query: query-frightened
            minimum: 1
      - add-card: panicked # a panicked creature counts as at least frightened (rules call)
        deck: becoming-even-more-fearful
        prerequisites:
          - query: query-panicked
            minimum: 1
          - query: query-frightened
            maximum: 0
  - id: sickened # -2 on attack rolls, defenses, skill checks and ability checks (query-condition-penalty), and on weapon damage rolls
    name: "Sickened"
    tags: [penalty, sickened]
    on: Damage # weapon damage rolls; its own type, so two count once
    type: sickened
    magnitude: -2
  - id: staggered # a single move or standard action a round; query-is-staggered (combat/Injury and Death) reads it
    name: "Staggered"
    tags: [penalty, staggered]
  - id: stable # no longer dying, still unconscious; the Stabilize action and spell add it to a dying target, a heal adds it to one it leaves dying and ends it at 0 or more, his own check at the start of his turn adds it (combat/Injury and Death), and a game adds it when he becomes stable any other way
    name: "Stable"
    tags: [penalty, stable, unique]
  - id: stable-conscious # stable, and conscious again: disabled at negative hit points; a game puts it in Stable's place
    name: "Stable and Conscious"
    tags: [penalty, stable, conscious, unique]
  - id: paralyzed # helpless (query-is-helpless), with Strength and Dexterity 0 (query-is-paralyzed takes Strength), and barred from every action that isn't purely mental (the tag purely-mental, or query-cast-is-purely-mental)
    name: "Paralyzed"
    tags: [penalty, helpless, paralyzed]
  - id: query-is-helpless # 1 while the character is helpless: unconscious (dying and stable too, but for one ferocity keeps conscious), paralyzed (a card, or Strength or Dexterity lost to 0), or holding a helpless card; a dead one isn't
    name: "Helpless"
    tags: [query]
    steps:
      - count-cards-by-tags: helpless
      - add-query: query-is-paralyzed
      - add-query: query-is-unconscious
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-not-helpless # 1 less helpless: what a helpless character loses is multiplied by it
    name: "Not Helpless"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-is-helpless
  - id: query-helpless-against-melee # 4 for a melee attack or maneuver made against a helpless character, its -4 to AC (and CMD), else 0; asked about an attack
    name: "Helpless against Melee"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - multiply-query: query-is-helpless
      - multiply: 4
  - id: query-is-paralyzed # 1 while the character is paralyzed, however many cards say so, or has lost his Strength or Dexterity to 0 ("cannot move at all"); a dead one isn't
    name: "Paralyzed"
    tags: [query]
    steps:
      - count-cards-by-tags: paralyzed
      - add-query: query-strength-gone # rules/Ability Scores
      - add-query: query-dexterity-gone
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-not-paralyzed # 1 less paralyzed
    name: "Not Paralyzed"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-is-paralyzed
  - id: query-shaken # 1 while the character is shaken, however many cards say so
    name: "Shaken"
    tags: [query]
    steps:
      - count-cards-by-tags: shaken
      - at-most: 1
  - id: query-sickened # 1 while the character is sickened, however many cards say so
    name: "Sickened"
    tags: [query]
    steps:
      - count-cards-by-tags: sickened
      - at-most: 1
  - id: query-condition-penalty # -2 while shaken and -2 while sickened, on attack rolls, defenses, skill checks and ability checks
    name: "Condition Penalty"
    tags: [query]
    steps:
      - add-query: query-shaken
      - add-query: query-sickened
      - multiply: -2
  - id: blinded # can't run, withdraw or charge; -2 AC (and CMD), loses the Dexterity bonus to AC, -4 on Investigation, every Strength- and Dexterity-based skill and opposed Perception, half speed; its own type, so two count once. Sight-based checks fail: the game reads query-blinded (the miss chance isn't read yet)
    name: "Blinded"
    tags: [penalty, blinded, half-speed, cannot-run, loses-dexterity-bonus]
    effects:
      - on: AC
        type: blinded
        magnitude: -2
      - on: Investigation
        type: blinded
        magnitude: -4
      - on: Acrobatics
        type: blinded
        magnitude: -4
      - on: Athletics
        type: blinded
        magnitude: -4
      - on: Escape Artist
        type: blinded
        magnitude: -4
      - on: Piloting
        type: blinded
        magnitude: -4
      - on: Sleight of Hand
        type: blinded
        magnitude: -4
      - on: Stealth
        type: blinded
        magnitude: -4
      - on: Opposed Perception
        type: blinded
        magnitude: -4
  - id: stunned # drops everything held (not read yet) and can't take actions (query-takes-no-actions); -2 AC (and CMD), loses the Dexterity bonus to AC; its own type, so two count once
    name: "Stunned"
    tags: [penalty, stunned, loses-dexterity-bonus]
    on: AC
    type: stunned
    magnitude: -2
  - id: cowering # can take no actions (query-takes-no-actions); -2 AC (and CMD), loses the Dexterity bonus to AC; its own type, so two count once
    name: "Cowering"
    tags: [penalty, cowering, loses-dexterity-bonus]
    on: AC
    type: cowering
    magnitude: -2
  - id: flat-footed # not yet acted in this battle: loses the Dexterity bonus to AC unless uncanny dodge (query-flat-footed-loses-dexterity-bonus), and no attacks of opportunity unless Combat Reflexes; added by the game at the start of a battle, ended by the start of the holder's first turn
    name: "Flat-Footed"
    tags: [penalty, flat-footed]
    scalars:
      - id: duration-remaining
        start: 1
    each-round:
      - count-down: duration-remaining
  - id: query-flat-footed # 1 while the character is flat-footed, however many cards say so
    name: "Flat-Footed"
    tags: [query]
    steps:
      - count-cards-by-tags: flat-footed
      - at-most: 1
  - id: query-uncanny-dodge # 1 while the character has uncanny dodge (from any class)
    name: "Uncanny Dodge"
    tags: [query]
    steps:
      - add-value: Uncanny Dodge
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-flat-footed-loses-dexterity-bonus # 1 while flat-footed without uncanny dodge
    name: "Flat-Footed Loses Dexterity Bonus"
    tags: [query]
    steps:
      - add-query: query-flat-footed
      - subtract-query: query-uncanny-dodge
      - at-least: 0
  - id: dazed # can take no actions (query-takes-no-actions); query-dazed reads it too
    name: "Dazed"
    tags: [penalty, dazed]
  - id: nauseated # the only action is a single move action a turn (query-nauseated reads it; the game keeps the budget)
    name: "Nauseated"
    tags: [penalty, nauseated]
  - id: dazzled # -1 on attack rolls, Investigation and Perception; its own type, so two count once
    name: "Dazzled"
    tags: [penalty, dazzled]
    effects:
      - on: Melee # melee combat maneuver checks too, as Entangled's
        type: dazzled
        magnitude: -1
      - on: Ranged
        type: dazzled
        magnitude: -1
      - on: Investigation
        type: dazzled
        magnitude: -1
      - on: Perception
        type: dazzled
        magnitude: -1
  - id: frightened # shaken (query-shaken counts it, so the -2 counts once), and flees: query-frightened reads it
    name: "Frightened"
    tags: [penalty, shaken, frightened]
    decks: [becoming-even-more-fearful]
    when-added: # made frightened while shaken or frightened: panicked
      - add-card: panicked
        deck: becoming-even-more-fearful
        prerequisites:
          - query: query-shaken
            minimum: 1
  - id: panicked # flees and can take no other actions; shaken (query-shaken counts it, so the -2 counts once): query-panicked reads it
    name: "Panicked"
    tags: [penalty, shaken, panicked]
  - id: query-dazed # 1 while the character is dazed, however many cards say so
    name: "Dazed"
    tags: [query]
    steps:
      - count-cards-by-tags: dazed
      - at-most: 1
  - id: query-stunned # 1 while the character is stunned, however many cards say so
    name: "Stunned"
    tags: [query]
    steps:
      - count-cards-by-tags: stunned
      - at-most: 1
  - id: query-blinded # 1 while the character is blinded, however many cards say so
    name: "Blinded"
    tags: [query]
    steps:
      - count-cards-by-tags: blinded
      - at-most: 1
  - id: query-nauseated # 1 while the character is nauseated, however many cards say so
    name: "Nauseated"
    tags: [query]
    steps:
      - count-cards-by-tags: nauseated
      - at-most: 1
  - id: query-frightened # 1 while the character is frightened, however many cards say so
    name: "Frightened"
    tags: [query]
    steps:
      - count-cards-by-tags: frightened
      - at-most: 1
  - id: query-panicked # 1 while the character is panicked, however many cards say so
    name: "Panicked"
    tags: [query]
    steps:
      - count-cards-by-tags: panicked
      - at-most: 1
  - id: query-takes-no-actions # 1 while the character holds a card of a state that can take no actions, purely mental ones included; a new such state adds its tag here
    name: "Takes No Actions"
    tags: [query]
    steps:
      - count-cards-by-tags: stunned
      - count-cards-by-tags: cowering
      - count-cards-by-tags: dazed
      - at-most: 1
  - id: ability-loss # abstract: what ability damage and ability drain share (Ability Score Loss); one card is one loss, several add up, and the score queries (rules/Ability Scores) take the points off
    name: "Ability Score Loss"
    tags: [penalty, abstract]
    scalars:
      - id: points # healing takes points off, never below 0: the rest goes to the next card of the same kind and ability, and a card at 0 is removed
        start: 1
  - id: ability-damage-strength # temporary: 1 point a day comes back, which the game takes off
    base: ability-loss
    name: "Strength Damage"
    tags: [ability-damage, ability-loss/strength]
  - id: ability-damage-dexterity
    base: ability-loss
    name: "Dexterity Damage"
    tags: [ability-damage, ability-loss/dexterity]
  - id: ability-damage-constitution
    base: ability-loss
    name: "Constitution Damage"
    tags: [ability-damage, ability-loss/constitution]
  - id: ability-damage-intelligence
    base: ability-loss
    name: "Intelligence Damage"
    tags: [ability-damage, ability-loss/intelligence]
  - id: ability-damage-wisdom
    base: ability-loss
    name: "Wisdom Damage"
    tags: [ability-damage, ability-loss/wisdom]
  - id: ability-damage-charisma
    base: ability-loss
    name: "Charisma Damage"
    tags: [ability-damage, ability-loss/charisma]
  - id: ability-drain-strength # permanent: only magic gives it back
    base: ability-loss
    name: "Strength Drain"
    tags: [ability-drain, ability-loss/strength]
  - id: ability-drain-dexterity
    base: ability-loss
    name: "Dexterity Drain"
    tags: [ability-drain, ability-loss/dexterity]
  - id: ability-drain-constitution
    base: ability-loss
    name: "Constitution Drain"
    tags: [ability-drain, ability-loss/constitution]
  - id: ability-drain-intelligence
    base: ability-loss
    name: "Intelligence Drain"
    tags: [ability-drain, ability-loss/intelligence]
  - id: ability-drain-wisdom
    base: ability-loss
    name: "Wisdom Drain"
    tags: [ability-drain, ability-loss/wisdom]
  - id: ability-drain-charisma
    base: ability-loss
    name: "Charisma Drain"
    tags: [ability-drain, ability-loss/charisma]
  - id: negative-level # one temporary negative level (Energy Drain and Negative Levels)
    name: "Negative Level"
    tags: [penalty, negative-level]
  - id: negative-level-permanent # one permanent negative level: never attacks again, never removed by a miss
    name: "Permanent Negative Level"
    tags: [penalty, negative-level, permanent-negative-level]
  - id: query-negative-levels # every negative level the character has, temporary and permanent
    name: "Negative Levels"
    tags: [query]
    steps:
      - count-cards-by-tags: negative-level
  - id: query-has-negative-levels # 1 while the character has a negative level
    name: "Has Negative Levels"
    tags: [query]
    steps:
      - add-query: query-negative-levels
      - at-most: 1
  - id: query-negative-level-penalties-felt # 0 while something lifts a negative level's penalties (Resist Level Drain), else 1
    name: "Negative Level Penalties Felt"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: No Negative Level Penalties
        best-of: [base]
      - at-least: 0
  - id: query-negative-level-penalty # –1 per negative level on checks, attack rolls and defenses, and on caster level
    name: "Negative Level Penalty"
    tags: [query]
    steps:
      - subtract-query: query-negative-levels
      - multiply-query: query-negative-level-penalties-felt
  - id: query-negative-level-hit-points-lost # 0 while negative levels cost no hit points (Deathless Spirit), else 1
    name: "Negative Level Hit Points Lost"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: No Negative Level Hit Point Loss
        best-of: [base]
      - at-least: 0
  - id: query-negative-level-hit-points # –5 current and total hit points per negative level
    name: "Negative Level Hit Points"
    tags: [query]
    steps:
      - add-query: query-negative-level-penalty
      - multiply: 5
      - multiply-query: query-negative-level-hit-points-lost
  - id: query-negative-levels-dead # 1 once negative levels equal or exceed Hit Dice
    name: "Dead From Negative Levels"
    tags: [query]
    steps:
      - add-query: query-negative-levels
      - subtract-query: query-hit-dice
      - add: 1
      - at-least: 0
      - at-most: 1
      - multiply-query: query-has-negative-levels
---

# Special Abilities and Conditions

## Special Abilities

| |
| |

A special ability is either extraordinary, spell-like, or supernatural in nature.

**Extraordinary Abilities (Ex)**: Extraordinary abilities are nonmagical. They are, however, not something that just anyone can do or even learn to do without extensive training. Effects or areas that negate or disrupt magic have no effect on extraordinary abilities. ^extraordinary-abilities

**Spell-Like Abilities (Sp)**: Spell-like abilities, as the name implies, are spells and magical abilities that are very much like spells. Spell-like abilities are subject to spell resistance and dispel magic. They do not function in areas where magic is suppressed or negated (such as an antimagic field). ^spell-like-abilities

**Supernatural Abilities (Su)**: Supernatural abilities are magical but not spell-like. Supernatural abilities are not subject to spell resistance and do not function in areas where magic is suppressed or negated (such as an antimagic field). A supernatural ability’s effect cannot be dispelled and is not subject to counterspells. See the table below for a summary of the types of special abilities. ^supernatural-abilities

**Table: Special Ability Types** ^table-special-ability-types

|                       | Extraordinary | Spell-Like | Supernatural |
| --------------------- | ------------- | ---------- | ------------ |
| Dispel                | No            | Yes        | No           |
| Spell resistance      | No            | Yes        | No           |
| Antimagic field       | No            | Yes        | Yes          |
| Attack of opportunity | No            | Yes        | No           |

_Dispel_: Can dispel magic and similar spells dispel the effects of abilities of that type?

_Spell Resistance_: Does spell resistance protect a creature from these abilities?

_Antimagic Field_: Does an antimagic field or similar magic suppress the ability?

_Attack of Opportunity_: Does using the ability provoke attacks of opportunity the way that casting a spell does?

#### Ability Score Loss

Various attacks cause ability score loss, either ability damage or ability drain. Points lost to ability damage return at the rate of 1 point per day to each damaged ability, and the spells lesser restoration and restoration offset ability damage as well. Ability drain, however, is permanent, though restoration can restore even those lost ability score points.

While any loss is debilitating, losing all points in an ability score can be devastating.

- Strength 0 means that the character cannot move at all. He lies helpless on the ground.

- Dexterity 0 means that the character cannot move at all. He stands motionless, rigid, and helpless.

- Constitution 0 means that the character is dead.

- Intelligence 0 means that the character cannot think and is unconscious in a coma-like stupor, helpless.

- Wisdom 0 means that the character is withdrawn into a deep sleep filled with nightmares, helpless.

- Charisma 0 means that the character is withdrawn into a catatonic, coma-like stupor, helpless.

Keeping track of negative ability score points is never necessary. A character’s ability score can’t drop below 0.

Having a score of 0 in an ability is different from having no ability score whatsoever.

Some spells or abilities impose an effective ability score reduction, which is different from ability score loss. Any such reduction disappears at the end of the spell’s or ability’s duration, and the ability score immediately returns to its former value.

Ability penalties never reduce an ability score to less than 1, unlike ability damage.

If a character’s Constitution score drops, recalculate his maximum hit points from the lowered score: usually, if his Constitution modifier changes, his hit points change by that much × his Hit Dice.

The ability that some creatures have to drain ability scores is a supernatural one, requiring some sort of attack. Such creatures do not drain abilities from enemies when the enemies strike them, even with unarmed attacks or natural weapons.

#### Antimagic

An [[rangoric-srd/spells/Antimagic Field|antimagic field]] spell or effect cancels magic altogether. An antimagic effect has the following powers and characteristics.

- No supernatural ability, spell-like ability, or spell works in an area of antimagic (but extraordinary abilities still work).

- Antimagic does not dispel magic; it suppresses it. Once a magical effect is no longer affected by the antimagic (the antimagic fades, the center of the effect moves away, and so on), the magic returns. Spells that still have part of their duration left begin functioning again, magic items are once again useful, and so forth.

- Spell areas that include both an antimagic area and a normal area, but are not centered in the antimagic area, still function in the normal area. If the spell’s center is in the antimagic area, then the spell is suppressed.

- Golems and other constructs, elementals, outsiders, and corporeal undead, still function in an antimagic area (though the antimagic area suppresses their spellcasting and their supernatural and spell-like abilities normally). If such creatures are summoned or conjured, however, see below.

- Summoned or conjured creatures of any type, as well as incorporeal undead, wink out if they enter the area of an antimagic effect. They reappear in the same spot once the field goes away.

- Magic items with continuous effects do not function in the area of an antimagic effect, but their effects are not canceled (so the contents of a bag of holding are unavailable, but neither spill out nor disappear forever).

- Two antimagic areas in the same place do not cancel each other out, nor do they stack.

- Wall of force, prismatic wall, and prismatic sphere are not affected by antimagic. Break enchantment, dispel magic, and greater dispel magic spells do not dispel antimagic. Mage’s disjunction has a 1% chance per caster level of destroying an antimagic field. If the antimagic field survives the disjunction, no items within it are disjoined.

#### Blindsight and Blindsense

Some creatures have blindsight, the extraordinary ability to use a nonvisual sense (or a combination of such senses) to operate effectively without vision. Such sense may include sensitivity to vibrations, acute scent, keen hearing, or echolocation. This ability makes invisibility and concealment (even magical darkness) irrelevant to the creature (though it still can’t see ethereal creatures). This ability operates out to a range specified in the creature description.

- Blindsight never allows a creature to distinguish color or visual contrast. A creature cannot read with blindsight.

- Blindsight does not subject a creature to gaze attacks (even though darkvision does).

- Blinding attacks do not penalize creatures using blindsight.

- Deafening attacks thwart blindsight if it relies on hearing.

- Blindsight works underwater but not in a vacuum.

- Blindsight negates displacement and blur effects.

**Blindsense**: Other creatures have blindsense, a lesser ability that lets the creature notice things it cannot see, but without the precision of blindsight. The creature with blindsense usually does not need to make Perception checks to notice and locate creatures within range of its blindsense ability, provided that it has line of effect to that creature. Any opponent the creature cannot see has total concealment (50% miss chance) against the creature with blindsense, and the blindsensing creature still has the normal miss chance when attacking foes that have concealment. Visibility still affects the movement of a creature with blindsense. A creature with blindsense is still denied its Dexterity bonus to Armor Class against attacks from creatures it cannot see. ^blindsense

#### Breath Weapon

A creature attacking with a breath weapon is actually expelling something from its mouth (rather than conjuring it by means of a spell or some other magical effect). Most creatures with breath weapons are limited to a number of uses per day or by a minimum length of time that must pass between uses. Such creatures are usually smart enough to save their breath weapon until they really need it.

- Using a breath weapon is typically a standard action.

- No attack roll against Armor Class is necessary. The breath simply fills its stated area.

- The breath weapon attacks the appropriate defense of each character caught in the area, and a character it hits suffers its full effect. In many cases, a character it misses still takes half damage or some other reduced effect.

- Breath weapons are supernatural abilities except where noted.

- Creatures are immune to their own breath weapons.

- Creatures unable to breathe can still use breath weapons. (The term is something of a misnomer.)

#### Charm and Compulsion

Many abilities and spells can cloud the minds of characters and monsters, leaving them unable to tell friend from foe — or worse yet, deceiving them into thinking that their former friends are now their worst enemies. Two general types of enchantments affect characters and creatures: charms and compulsions.

Charming another creature gives the charming character the ability to befriend and suggest courses of actions to his minion, but the servitude is not absolute or mindless. Charms of this type include the various charm spells. Essentially, a charmed character retains free will but makes choices according to a skewed view of the world.

- A charmed creature doesn’t gain any magical ability to understand his new friend’s language.

- A charmed character retains his original alignment and allegiances, generally with the exception that he now regards the charming creature as a dear friend and will give great weight to his suggestions and directions.

- A charmed character fights his former allies only if they threaten his new friend, and even then he uses the least lethal means at his disposal as long as these tactics show any possibility of success (just as he would in a fight between two actual friends).

- A charmed character is entitled to an opposed Charisma check against his master in order to resist instructions or commands that would make him do something he wouldn’t normally do even for a close friend. If he succeeds, he decides not to go along with that order but remains charmed.

- A charmed character never obeys a command that is obviously suicidal or grievously harmful to her.

- If the charming creature commands his minion to do something that the influenced character would be violently opposed to, the charm attacks the subject again, and if it misses, the subject breaks free of the influence altogether.

- A charmed character who is openly attacked by the creature who charmed him or by that creature’s apparent allies is automatically freed of the spell or effect.

Compulsion is a different matter altogether. A compulsion overrides the subject’s free will in some way or simply changes the way the subject’s mind works. A charm makes the subject a friend of the caster; a compulsion makes the subject obey the caster.

Regardless of whether a character is charmed or compelled, he won’t volunteer information or tactics that his master doesn’t ask for.

#### Cold Immunity

A creature with cold immunity never takes cold damage. It has vulnerability to fire, which means it takes half again as much (+50%) damage as normal from fire, regardless of whether the fire attacks a defense, or if the attack hits or misses.

#### Curses

Curses are [[rangoric-srd/rules/Afflictions#Curse|afflictions]]; see [[rangoric-srd/rules/Afflictions|Afflictions]].

#### Damage Reduction

Some magic creatures have the supernatural ability to instantly heal damage from weapons or to ignore blows altogether as though they were invulnerable.

The numerical part of a creature’s damage reduction is the amount of hit points the creature ignores from normal attacks. Usually, a certain type of weapon can overcome this reduction. This information is separated from the damage reduction number by a slash. Damage reduction may be overcome by special materials, by magic weapons (any weapon with a +1 or higher enhancement bonus, not counting the enhancement from masterwork quality), certain types of weapons (such as slashing or bludgeoning), and weapons imbued with an alignment. If a dash follows the slash then the damage reduction is effective against any attack that does not ignore damage reduction.

Ammunition fired from a projectile weapon with an enhancement bonus of +1 or higher is treated as a magic weapon for the purpose of overcoming damage reduction. Similarly, ammunition fired from a projectile weapon with an alignment gains the alignment of that projectile weapon (in addition to any alignment it may already have).

Whenever damage reduction completely negates the damage from an attack, it also negates most special effects that accompany the attack, such as injury type poison, a monk’s stunning, and injury type disease. Damage reduction does not negate touch attacks, energy damage dealt along with an attack, or energy drains. Nor does it affect poisons or diseases delivered by inhalation, ingestion, or contact.

Attacks that deal no damage because of the target’s damage reduction do not disrupt spells.

Spells, spell-like abilities, and energy attacks (even nonmagical fire) ignore damage reduction.

Sometimes damage reduction is instant healing. Sometimes damage reduction represents the creature’s tough hide or body. In either case, characters can see that conventional attacks don’t work.

If a creature has damage reduction from more than one source, the two forms of damage reduction do not stack. Instead, the creature gets the benefit of the best damage reduction in a given situation.

#### Darkvision

Darkvision is the extraordinary ability to see with no light source at all, out to a range specified for the creature. Darkvision is black and white only (colors cannot be discerned). It does not allow characters to see anything that they could not see otherwise — invisible objects are still invisible, and illusions are still visible as what they seem to be. Likewise, darkvision subjects a creature to gaze attacks normally. The presence of light does not spoil darkvision.

#### Death Attacks

In most cases, a death attack attacks the victim’s Fortitude, and a miss avoids the effect, but on a hit, some death attacks kill the character instantly, while others deal a large amount of damage that is likely to kill anyway. Each death attack says which.

- Raise dead doesn’t work on someone killed by a death attack.

- Death attacks slay instantly. A victim cannot be made stable and thereby kept alive.

- In case it matters, a dead character, no matter how she died, has fallen to the negative hit points that [[rangoric-srd/combat/Injury and Death#^death|kill]] her.

- The spell death ward protects a character against these attacks.

#### Disease

Diseases are [[rangoric-srd/rules/Afflictions#Disease|afflictions]]: how a disease is caught, runs its course and is cured, and the sample diseases, are in [[rangoric-srd/rules/Afflictions|Afflictions]].

#### Energy Drain and Negative Levels

Some spells and a number of undead creatures have the ability to drain away life and energy; this dreadful attack results in “negative levels.” These cause a character to take a number of penalties. Most energy drain attacks require a successful melee attack roll — mere physical contact is not enough. Each successful energy drain attack bestows one or more negative levels on the opponent.

For each negative level a creature has, it takes a cumulative –1 penalty on all ability checks, attack rolls, [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Bonus|combat maneuver checks]], [[rangoric-srd/combat/Combat Maneuvers#Combat Maneuver Defense|Combat Maneuver Defense]], defenses, and skill checks. In addition, the creature reduces its current and total hit points by 5 for each negative level it possesses. The creature is also treated as one level lower for the purpose of level-dependent variables (such as [[rangoric-srd/spells/Magic Overview#^lowered-caster-level|caster level]]) for each negative level possessed. Spellcasters do not lose any prepared spells or slots as a result of negative levels. If a creature’s negative levels equal or exceed its total Hit Dice, it dies. ^negative-levels

Each day, the effect that caused a creature’s temporary negative levels attacks it again, with the same attack bonus, and if it misses, the negative level is removed. A negative level is temporary unless its source says it is permanent: a negative level from [[rangoric-srd/monsters/abilities/Energy Drain|energy drain]] or the _[[rangoric-srd/spells/Energy Drain|energy drain]]_ spell becomes permanent if that daily attack hits, and some effects bestow [[#^permanent-negative-levels|permanent negative levels]] directly. An effect can also say otherwise, such as negative levels that end after a set time or last only while an item is held or worn. ^negative-level-save

Permanent negative levels are treated just like temporary negative levels, but they do not attack again each day, and are not removed by a miss. A permanent negative level never costs the creature a level: the creature keeps its levels, Hit Dice, and experience points. Permanent negative levels are removed with spells such as _[[rangoric-srd/spells/Restoration|restoration]]_ and _[[rangoric-srd/spells/Restoration, Greater|greater restoration]]_. Some effects, such as _[[rangoric-srd/spells/Raise Dead|raise dead]]_, bestow permanent negative levels directly. Permanent negative levels remain after a dead creature is restored to life. A creature whose permanent negative levels equal its Hit Dice cannot be brought back to life through spells like _[[rangoric-srd/spells/Raise Dead|raise dead]]_ and _[[rangoric-srd/spells/Resurrection|resurrection]]_ without also receiving a _[[rangoric-srd/spells/Restoration|restoration]]_ spell, cast the round after it is restored to life. ^permanent-negative-levels

A creature slain by negative levels may rise again, depending on the creature that killed it: if the slayer has a create spawn ability, the slain creature rises as that ability says, as a monster of the slayer’s kind. If not, it rises as a [[rangoric-srd/monsters/Wight|wight]] the next night, with the wight’s statistics. ^energy-drain-spawn

A creature gains 5 temporary hit points for each negative level it bestows (though not if the negative level is caused by a spell or similar effect). An energy drain attack that scores a critical hit bestows twice the listed number of negative levels, and so gives twice the temporary hit points. ^energy-drain-hit-points

#### Etherealness

Phase spiders and certain other creatures can exist on the Ethereal Plane. While on the Ethereal Plane, a creature is called ethereal. Unlike incorporeal creatures, ethereal creatures are not present on the Material Plane.

Ethereal creatures are invisible, inaudible, insubstantial, and scentless to creatures on the Material Plane. Even most magical attacks have no effect on them. See invisibility and true seeing reveal ethereal creatures.

An ethereal creature can see and hear into the Material Plane in a 60-foot radius, though material objects still block sight and sound. (An ethereal creature can’t see through a material wall, for instance.) An ethereal creature inside an object on the Material Plane cannot see. Things on the Material Plane, however, look gray, indistinct, and ghostly. An ethereal creature can’t affect the Material Plane, not even magically. An ethereal creature, however, interacts with other ethereal creatures and objects the way material creatures interact with material creatures and objects.

Even if a creature on the Material Plane can see an ethereal creature the ethereal creature is on another plane. Only force effects can affect the ethereal creatures. If, on the other hand, both creatures are ethereal, they can affect each other normally.

A force effect originating on the Material Plane extends onto the Ethereal Plane, so that a wall of force blocks an ethereal creature, and a magic missile can strike one (provided the spellcaster can see the ethereal target). Gaze effects and abjurations also extend from the Material Plane to the Ethereal Plane. None of these effects extend from the Ethereal Plane to the Material Plane.

Ethereal creatures move in any direction (including up or down) at will. They do not need to walk on the ground, and material objects don’t block them (though they can’t see while their eyes are within solid material).

Ghosts have a power called manifestation that allows them to appear on the Material Plane as incorporeal creatures. Still, they are on the Ethereal Plane, and another ethereal creature can interact normally with a manifesting ghost. Ethereal creatures pass through and operate in water as easily as air. Ethereal creatures do not fall or take falling damage.

#### Evasion and Improved Evasion

These extraordinary abilities allow the target of an area attack to leap or twist out of the way. Rogues and monks have evasion and improved evasion as class features, but certain other creatures have these abilities, too.

If an attack that normally deals half damage on a miss misses its Reflex Defense, a character with evasion takes no damage.

As with Reflex Defense for any creature, a character must have room to move in order to evade. A bound character or one squeezing through an area cannot use evasion.

As with Reflex Defense for any creature, evasion is a reflexive ability. The character need not know that the attack is coming to use evasion.

Rogues and monks cannot use evasion in medium or heavy armor. Some creatures with the evasion ability as an innate quality do not have this limitation.

Improved evasion is like evasion, except that even when the attack hits, the character takes only half damage.

#### Fast Healing

A creature with fast healing has the extraordinary ability to regain hit points at an exceptional rate. Except for what is noted here, fast healing is like natural healing.

At the beginning of each of the creature’s turns, it heals a certain number of hit points (defined in its description).

Unlike regeneration, fast healing does not allow a creature to regrow or reattach lost body parts.

A creature that has taken both nonlethal and lethal damage heals the nonlethal damage first.

Fast healing does not restore hit points lost from starvation, thirst, or suffocation.

Fast healing does not increase the number of hit points regained when a creature polymorphs.

#### Fear

Spells, magic items, and certain monsters can affect characters with fear. In most cases, the effect attacks the character’s Will Defense, and a hit means that the character is shaken, frightened, or panicked.

**Shaken**: Characters who are shaken take a –2 penalty on attack rolls, defenses, skill checks, and ability checks. ^fear-shaken

**Frightened**: Characters who are frightened are shaken, and in addition they flee from the source of their fear as quickly as they can. They can choose the path of their flight. Other than that stipulation, once they are out of sight (or hearing) of the source of their fear, they can act as they want. However, if the duration of their fear continues, characters can be forced to flee once more if the source of their fear presents itself again. Characters unable to flee can fight (though they are still shaken). ^fear-frightened

**Panicked**: See the [[#^panicked|panicked]] condition. ^fear-panicked

**Becoming Even More Fearful**: Fear effects are cumulative. A shaken character who is made shaken again becomes frightened, and a shaken character who is made frightened becomes panicked instead. A frightened character who is made shaken or frightened becomes panicked instead. ^fear-becoming-even-more-frightful

#### Fire Immunity

A creature with fire immunity never takes fire damage. It has vulnerability to cold, which means it takes half again as much (+50%) damage as normal from cold, regardless of whether the cold attacks a defense, or if the attack hits or misses.

#### Gaseous Form

Some creatures have the supernatural or spell-like ability to take the form of a cloud of vapor or gas.

Creatures in gaseous form can’t run but can fly. A gaseous creature can move about and do the things that a cloud of gas can conceivably do, such as flow through the crack under a door. It can’t, however, pass through solid matter. Gaseous creatures can’t attack physically or cast spells with verbal, somatic, material, or focus components. They lose their supernatural abilities (except for the supernatural ability to assume gaseous form, of course).

Creatures in gaseous form have damage reduction 10/magic. Spells, spell-like abilities, and supernatural abilities affect them normally. Creatures in gaseous form lose all benefit of material armor (including natural armor), though size, Dexterity, deflection bonuses, and armor bonuses from force armor still apply.

Gaseous creatures do not need to breathe and are immune to attacks involving breathing (troglodyte stench, poison gas, and the like).

Gaseous creatures can’t enter water or other liquid. They are not ethereal or incorporeal. They are affected by winds or other forms of moving air to the extent that the wind pushes them in the direction the wind is moving. However, even the strongest wind can’t disperse or damage a creature in gaseous form.

Discerning a creature in gaseous form from natural mist requires a DC 15 Perception check. Creatures in gaseous form attempting to hide in an area with mist, smoke, or other gas gain a +20 bonus.

#### Gaze Attacks

While the medusa’s gaze is well known, gaze attacks can also charm, curse, or even kill. Gaze attacks not produced by a spell are supernatural.

A gaze attack attacks each character within range (against Fortitude or Will Defense) each round at the beginning of his turn.

An opponent can avert his eyes from the creature’s face, looking at the creature’s body, watching its shadow, or tracking the creature in a reflective surface. Each round, the opponent has a 50% chance of not being attacked. The creature with the gaze attack gains concealment relative to the opponent. An opponent can shut his eyes, turn his back on the creature, or wear a blindfold. In these cases, the gaze does not attack the opponent. The creature with the gaze attack gains total concealment relative to the opponent.

A creature with a gaze attack can actively attempt to use its gaze as an attack action. The creature simply chooses a target within range, and the gaze attacks that opponent. If the target has chosen to defend against the gaze as discussed above, the opponent gets a chance to avoid the attack (either 50% chance for averting eyes or 100% chance for shutting eyes). It is possible for a creature’s gaze to attack an opponent twice during the same round, once before its own action and once during the creature’s action.

Looking at the creature’s image (such as in a mirror or as part of an illusion) does not subject the viewer to a gaze attack.

A creature is immune to its own gaze attack.

If visibility is limited (by dim lighting, a fog, or the like) so that it results in concealment, there is a percentage chance equal to the normal miss chance for that degree of concealment that the gaze won’t attack a character in a given round. This chance is not cumulative with the chance for averting your eyes, but is rolled separately.

Invisible creatures cannot use gaze attacks.

Characters using darkvision in complete darkness are affected by a gaze attack normally.

Unless specified otherwise, a creature with a gaze attack can control its gaze attack and “turn it off” when so desired.

#### Incorporeality

Spectres, wraiths, and a few other creatures lack physical bodies. Such creatures are insubstantial and can’t be touched by nonmagical matter or energy. Likewise, they cannot manipulate objects or exert physical force on objects. However, incorporeal beings have a tangible presence that sometimes seems like a physical attack against a corporeal creature.

Incorporeal creatures are present on the same plane as the characters, and characters have some chance to affect them.

Incorporeal creatures can be harmed only by other incorporeal creatures, by magic weapons, or by spells, spell-like effects, or supernatural effects. They are immune to all nonmagical attack forms. They are not burned by normal fires, affected by natural cold, or harmed by mundane acids.

Even when struck by magic or magic weapons, an incorporeal creature takes only half damage from a corporeal source — except for a force effect or damage dealt by a ghost touch weapon.

Incorporeal creatures are immune to critical hits, extra damage from being favored enemies, and from sneak attacks. They move in any direction (including up or down) at will. They do not need to walk on the ground. They can pass through solid objects at will, although they cannot see when their eyes are within solid matter.

Incorporeal creatures hiding inside solid objects get a +2 circumstance bonus on Perception checks, because solid objects carry sound well. Pinpointing an opponent from inside a solid object uses the same rules as pinpointing invisible opponents (see Invisibility, below).

Incorporeal creatures are inaudible unless they decide to make noise.

The physical attacks of incorporeal creatures ignore material armor, even magic armor, unless it is made of force (such as mage armor or bracers of armor) or has the ghost touch ability. Incorporeal touch attacks also ignore cover bonuses.

Incorporeal creatures pass through and operate in water as easily as they do in air.

Incorporeal creatures cannot fall or take falling damage.

Corporeal creatures cannot trip or grapple incorporeal creatures.

Incorporeal creatures have no weight and do not set off traps that are triggered by weight.

Incorporeal creatures do not leave footprints, have no scent, and make no noise unless they manifest, and even then they only make noise intentionally.

#### Invisibility

![[rangoric-srd/rules/conditions/Invisibility (Condition)#How Invisibility Works]]

#### Light Blindness

Abrupt exposure to bright light [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinds]] a creature with light blindness for 1 round. On later rounds, it is [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]] as long as it remains in the bright light.

#### Light Sensitivity

A creature with light sensitivity is [[rangoric-srd/rules/Special Abilities and Conditions#^dazzled|dazzled]] in areas of bright light or within the radius of a _[[rangoric-srd/spells/Daylight|daylight]]_ spell.

#### Low-Light Vision

Characters with low-light vision have eyes that are so sensitive to light that they can see twice as far as normal in dim light. Low-light vision is color vision. A spellcaster with low-light vision can read a scroll as long as even the tiniest candle flame is next to her as a source of light.

Characters with low-light vision can see outdoors on a moonlit night as well as they can during the day.

#### Paralysis

Some monsters and spells have the supernatural or spell-like ability to paralyze their victims, immobilizing them through magical means. (Paralysis from a toxin is part of that [[rangoric-srd/rules/Afflictions#Poison|poison]]’s effect.)

A paralyzed character cannot move, speak, or take any physical action. He is rooted to the spot, frozen and helpless. Not even friends can move his limbs. He may take purely mental actions, such as casting a spell with no components.

A winged creature flying in the air at the time that it becomes paralyzed cannot flap its wings and falls. A swimmer can’t swim and may drown.

#### Poison

Poisons are [[rangoric-srd/rules/Afflictions#Poison|afflictions]]: how a poison is delivered, applied, made and cured, and the sample poisons, are in [[rangoric-srd/rules/Afflictions|Afflictions]].

#### Polymorph

Polymorph spells, and the abilities that function as one, follow the [[rangoric-srd/spells/Schools of Magic#^polymorph|polymorph rules]] in Schools of Magic.

#### Psionics

Telepathy, mental combat and psychic powers — psionics is a catchall word that describes special mental abilities possessed by various creatures. These are spell-like abilities that a creature generates from the power of its mind alone — no other outside magical force or ritual is needed. Each psionic creature’s description contains details on its psionic abilities.

Psionic attacks almost always attack Will Defense. However, not all psionic attacks are mental attacks. Some psionic abilities allow the psionic creature to reshape its own body, heal its wounds, or teleport great distances. Some psionic creatures can see into the future, the past, and the present (in far-off locales) as well as read the minds of others.

#### Rays

All ray attacks require the attacker to make a successful ranged touch attack against the target. Rays have varying ranges, which are simple maximums. A ray’s attack roll never takes a range penalty. Even if a ray hits, it usually also attacks the target’s Fortitude or Will Defense. Rays never attack Reflex Defense, but if a character’s Dexterity bonus to AC is high, it might be hard to hit her with the ray in the first place.

#### Regeneration

See [[rangoric-srd/monsters/abilities/Regeneration|regeneration]] under the monster abilities.

#### Resistance to Energy

A creature with resistance to energy has the ability (usually extraordinary) to ignore some damage of a certain type per attack, but it does not have total immunity.

Each resistance ability is defined by what energy type it resists and how many points of damage are resisted. It doesn’t matter whether the damage has a mundane or magical source.

The energy types are acid, cold, electricity, fire and sonic. A feature can also name positive or negative energy, and resistance to it works the same way. A feature that lets you choose an energy type offers only the five, unless it says otherwise.

When resistance completely negates the damage from an energy attack, the attack does not disrupt a spell. This resistance does not stack with the resistance that a spell might provide.

#### Scent

This extraordinary ability lets a creature detect approaching enemies, sniff out hidden foes, and track by sense of smell.

A creature with the scent ability can detect opponents by sense of smell, generally within 30 feet. If the opponent is upwind, the range is 60 feet. If it is downwind, the range is 15 feet. Strong scents, such as smoke or rotting garbage, can be detected at twice the ranges noted above. Overpowering scents, such as skunk musk or troglodyte stench, can be detected at three times these ranges.

The creature detects another creature’s presence but not its specific location. Noting the direction of the scent is a move action. If it moves within 5 feet of the scent’s source, the creature can pinpoint that source.

A creature with the scent ability can follow tracks by smell as if it had the [[rangoric-srd/feats/Track|Track]] feat (it doesn’t need the feat), making a [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] check (even untrained) to find or follow a track. The typical DC for a fresh trail is 10. The DC increases or decreases depending on how strong the quarry’s odor is, the number of creatures, and the age of the trail. For each hour that the trail is cold, the DC increases by 2. The ability otherwise follows the rules for the Track feat. Creatures tracking by scent ignore the effects of surface conditions and poor visibility.

Creatures with the scent ability can identify familiar odors just as humans do familiar sights.

Water, particularly running water, ruins a trail for air-breathing creatures. Water-breathing creatures that have the scent ability, however, can use it in the water easily.

False, powerful odors can easily mask other scents. The presence of such an odor completely spoils the ability to properly detect or identify creatures, and the base Fieldcraft DC to track becomes 20 rather than 10.

#### Spell Resistance

Spell resistance is the extraordinary ability to avoid being affected by spells. (Some spells also grant spell resistance.)

To affect a creature that has spell resistance, a spellcaster must make a caster level check (1d20 + caster level) at least equal to the creature’s spell resistance. (The defender’s spell resistance is like an Armor Class against magical attacks.) If the caster fails the check, the spell doesn’t affect the creature. The possessor does not have to do anything special to use spell resistance. The creature need not even be aware of the threat for its spell resistance to operate.

Only spells and spell-like abilities are subject to spell resistance. Extraordinary and supernatural abilities (including enhancement bonuses on magic weapons) are not. A creature can have some abilities that are subject to spell resistance and some that are not. Even some spells ignore spell resistance; see When Spell Resistance Applies, below.

A creature can voluntarily lower its spell resistance. Doing so is a standard action that does not provoke an attack of opportunity. Once a creature lowers its resistance, it remains down until the creature’s next turn. At the beginning of the creature’s next turn, the creature’s spell resistance automatically returns unless the creature intentionally keeps it down (also a standard action that does not provoke an attack of opportunity).

A creature’s spell resistance never interferes with its own spells, items, or abilities.

A creature with spell resistance cannot impart this power to others by touching them or standing in their midst. Only the rarest of creatures and a few magic items have the ability to bestow spell resistance upon another.

Spell resistance does not stack. It overlaps.

##### When Spell Resistance Applies

Each spell includes an entry that indicates whether spell resistance applies to the spell. In general, whether spell resistance applies depends on what the spell does:

**Targeted Spells**: Spell resistance applies if the spell is targeted at the creature. Some individually targeted spells can be directed at several creatures simultaneously. In such cases, a creature’s spell resistance applies only to the portion of the spell actually targeted at that creature. If several different resistant creatures are subjected to such a spell, each checks its spell resistance separately.

**Area Spells**: Spell resistance applies if the resistant creature is within the spell’s area. It protects the resistant creature without affecting the spell itself. ^spell-resistance-and-area-spells

**Effect Spells**: Most effect spells summon or create something and are not subject to spell resistance. Sometimes, however, spell resistance applies to effect spells, usually to those that act upon a creature more or less directly, such as web. ^spell-resistance-and-effect-spells

Spell resistance can protect a creature from a spell that’s already been cast. Check spell resistance when the creature is first affected by the spell.

Check spell resistance only once for any particular casting of a spell or use of a spell-like ability. If spell resistance fails the first time, it fails each time the creature encounters that same casting of the spell. Likewise, if the spell resistance succeeds the first time, it always succeeds. If the creature has voluntarily lowered its spell resistance and is then subjected to a spell, the creature still has a single chance to resist that spell later, when its spell resistance is up.

Spell resistance has no effect unless the energy created or released by the spell actually goes to work on the resistant creature’s mind or body. If the spell acts on anything else and the creature is affected as a consequence, no roll is required. Creatures can be harmed by a spell without being directly affected.

Spell resistance does not apply if an effect fools the creature’s senses or reveals something about the creature.

Magic actually has to be working for spell resistance to apply. Spells that have instantaneous durations but lasting results aren’t subject to spell resistance unless the resistant creature is exposed to the spell the instant it is cast.

When in doubt about whether a spell’s effect is direct or indirect, consider the spell’s school:

**Abjuration**: The target creature must be harmed, changed, or restricted in some manner for spell resistance to apply. Perception changes aren’t subject to spell resistance. ^spell-resistance-and-abjuration

Abjurations that block or negate attacks are not subject to an attacker’s spell resistance — it is the protected creature that is affected by the spell (becoming immune or resistant to the attack).

**Conjuration**: These spells are usually not subject to spell resistance unless the spell conjures some form of energy. Spells that summon creatures or produce effects that function like creatures are not subject to spell resistance. ^spell-resistance-and-conjuration

**Divination**: These spells do not affect creatures directly and are not subject to spell resistance, even though what they reveal about a creature might be very damaging. ^spell-resistance-and-divination

**Enchantment**: Since enchantment spells affect creatures’ minds, they are typically subject to spell resistance. ^spell-resistance-and-enchantment

**Evocation**: If an evocation spell deals damage to the creature, it has a direct effect. If the spell damages something else, it has an indirect effect. ^spell-resistance-and-evocation

**Illusion**: These spells are almost never subject to spell resistance. Illusions that entail a direct attack are exceptions. ^spell-resistance-and-illusion

**Necromancy**: Most of these spells alter the target creature’s life force and are subject to spell resistance. Unusual necromancy spells that don’t affect other creatures directly are not subject to spell resistance. ^spell-resistance-and-necromancy

**Transmutation**: These spells are subject to spell resistance if they transform the target creature. Transmutation spells are not subject to spell resistance if they are targeted on a point in space instead of on a creature. Some transmutations make objects harmful (or more harmful), such as magic stone. Even these spells are not generally subject to spell resistance because they affect the objects, not the creatures against which the objects are used. Spell resistance works against magic stone only if the creature with spell resistance is holding the stones when the cleric casts magic stone on them. ^spell-resistance-and-transmutation

##### Successful Spell Resistance

Spell resistance prevents a spell or a spell-like ability from affecting or harming the resistant creature, but it never removes a magical effect from another creature or negates a spell’s effect on another creature. Spell resistance prevents a spell from disrupting another spell.

Against an ongoing spell that has already been cast, a failed check against spell resistance allows the resistant creature to ignore any effect the spell might have. The magic continues to affect others normally.

#### Tremorsense

A creature with tremorsense automatically senses the location of anything that is in contact with the ground and within range.

If no straight path exists through the ground from the creature to those that it’s sensing, then the range defines the maximum distance of the shortest indirect path. It must itself be in contact with the ground, and the creatures must be moving.

As long as the other creatures are taking physical actions, including casting spells with somatic components, they’re considered moving; they don’t have to move from place to place for a creature with tremorsense to detect them.

## Conditions

| |
| |

If more than one condition affects a character, apply them all. If certain effects can’t combine, apply the most severe effect.

**Ability Damaged**: The character has temporarily lost 1 or more ability score points. Lost points return at a rate of 1 per day unless noted otherwise by the condition dealing the damage. A character with Strength 0 falls to the ground and is [[#^helpless|helpless]]. A character with Dexterity 0 is [[#^paralyzed|paralyzed]]. A character with Constitution 0 is [[#^dead|dead]]. A character with Intelligence, Wisdom, or Charisma 0 is [[#^unconscious|unconscious]]. Ability damage is different from penalties to ability scores, which go away when the conditions causing them go away.  
Also see [[#Ability Score Loss|Ability Score Loss]].  
 ^ability-damaged

**Ability Drained**: The character has permanently lost 1 or more ability score points. The character can regain these points only through magical means. A character with Strength 0 falls to the ground and is [[#^helpless|helpless]]. A character with Dexterity 0 is [[#^paralyzed|paralyzed]]. A character with Constitution 0 is [[#^dead|dead]]. A character with Intelligence, Wisdom, or Charisma 0 is [[#^unconscious|unconscious]].  
Also see [[#Ability Score Loss|Ability Score Loss]].  
 ^ability-drained

**Bleed**: Takes damage at the beginning of each turn; see [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]]. ^bleed

**Blinded**: The character cannot see. He takes a –2 penalty to Armor Class, loses his Dexterity bonus to AC (if any), moves at half speed, and takes a –4 penalty on [[rangoric-srd/skills/Investigation|Investigation]] checks, on all Strength- and Dexterity-based skill checks, and on [[rangoric-srd/skills/Skills Overview#Opposed Checks|opposed]] Perception checks. Blind creatures must make a DC 10 [[rangoric-srd/skills/Acrobatics|Acrobatics]] check to move faster than half speed. Creatures that fail this check fall [[#^prone|prone]]. All checks and activities that rely on vision (such as reading and [[rangoric-srd/skills/Perception|Perception]] checks based on sight) automatically fail. All opponents are considered to have total concealment (50% miss chance) to the blinded character. Characters who remain blinded for a long time grow accustomed to these drawbacks and can overcome some of them. ^blinded

**Blown Away**: Depending on its size, a creature can be blown away by winds of high velocity. A creature on the ground that is blown away is [[#^knocked-down|knocked down]] and rolls 1d4 x 10 feet, taking 1d4 points of nonlethal damage per 10 feet. A flying creature that is blown away is blown back 2d6 x 10 feet and takes 2d6 points of nonlethal damage due to battering and buffering. ^blown-away

**Broken**: An item that works less well; see [[rangoric-srd/rules/conditions/Broken (Condition)|broken]]. ^broken

**Checked**: Prevented from achieving forward motion by an applied force, such as wind. Checked creatures on the ground merely stop. Checked flying creatures move back a distance specified in the description of the effect. ^checked

**Confused**: A confused character is mentally befuddled and cannot act normally. A confused character cannot tell the difference between ally and foe, treating all creatures as enemies. Allies wishing to cast a beneficial spell that requires a touch on a confused character must succeed on a melee touch attack. If a confused character is attacked, it attacks the creature that last attacked it until that creature is dead or out of sight. A confused character’s actions are determined by rolling d% at the beginning of his turn: 01–25, act normally; 26–50, do nothing but babble incoherently; 51–75, deal 1d8 points of damage + Str modifier to self with item in hand; 76–100, attack nearest creature (for this purpose, a familiar counts as part of the subject’s self). A confused character who can’t carry out the indicated action does nothing but babble incoherently. Attackers are not at any special advantage when attacking a confused character. Any confused character who is attacked automatically attacks its attackers on its next turn, as long as it is still confused when its turn comes. A confused character does not make attacks of opportunity against any creature that it is not already devoted to attacking (either because of its most recent action or because it has just been attacked). ^confused

**Cowering**: The character is frozen in fear and can take no actions. A cowering character takes a –2 penalty to Armor Class and loses her Dexterity bonus (if any). ^cowering

**Dazed**: The creature is unable to act normally. A dazed creature can take no actions, but has no penalty to AC.  
A dazed condition typically lasts 1 round. ^dazed

**Dazzled**: The creature is unable to see well because of overstimulation of the eyes. A dazzled creature takes a –1 penalty on attack rolls, [[rangoric-srd/skills/Investigation|Investigation]] checks, and [[rangoric-srd/skills/Perception|Perception]] checks. ^dazzled

**Dead**: The character’s hit points fall low enough to [[rangoric-srd/combat/Injury and Death#^death|kill him]], his Constitution drops to 0, or he is killed outright by a spell or effect. The character’s soul leaves his body. Dead characters cannot benefit from normal or magical healing, but they can be restored to life via magic. A dead body decays normally unless magically preserved, but magic that restores a dead character to life also restores the body either to full health or to its condition at the time of death (depending on the spell or device). Either way, resurrected characters need not worry about rigor mortis, decomposition, and other conditions that affect dead bodies. ^dead

**Deafened**: A deafened character cannot hear. She takes a –4 penalty on initiative checks, automatically fails [[rangoric-srd/skills/Perception|Perception]] checks based on sound, takes a –4 penalty on opposed Perception checks, and has a 20% chance of spell failure when casting spells with verbal components. Characters who remain deafened for a long time grow accustomed to these drawbacks and can overcome some of them. ^deafened

**Disabled**: A character with 0 hit points, or one who has negative hit points but has become [[#^stable|stable]] and conscious, is disabled. A disabled character is [[#^staggered|staggered]] and may take a single move action or standard action each round (but not both, nor can she take full actions). She moves at half speed. Taking move actions doesn’t risk further injury, but performing any standard action (or any other action the DM deems strenuous, including some free or swift actions such as casting a quickened spell) deals 1 point of damage after the completion of the act. Unless the action increased the disabled character’s hit points, she is now in negative hit points and dying. ^disabled

A disabled character with negative hit points recovers hit points naturally if she is being helped. Otherwise, once a day after resting for 8 hours, she makes a [[rangoric-srd/combat/Injury and Death#Stable Characters and Recovery|Constitution check]] to begin recovering hit points naturally; failing it costs her 1 hit point, but doesn’t make her unconscious. Once an unaided character makes this check, she is no longer in danger of losing hit points (even if her current hit points are negative).

**Dying**: A dying character is [[#^unconscious|unconscious]] and near death: she has negative hit points, isn’t dead, and hasn’t become [[#^stable|stable]]. A dying character can take no actions. Each turn she makes a [[rangoric-srd/combat/Injury and Death#^stabilizing|Constitution check to become stable]]; if she fails, she loses 1 hit point. If her hit points fall low enough to [[rangoric-srd/combat/Injury and Death#^death|kill her]], she is dead. ^dying

**Energy Drained**: The character gains one or more [[#^negative-levels|negative levels]], which might become [[#^permanent-negative-levels|permanent]]. If the subject has at least as many negative levels as Hit Dice, he dies. See [[#Energy Drain and Negative Levels|Energy Drain and Negative Levels]] for the penalties and how negative levels go away. ^energy-drained

**Entangled**: The character is ensnared. Being entangled impedes movement, but does not entirely prevent it unless the bonds are anchored to an immobile object or tethered by an opposing force. An entangled creature moves at half speed, cannot run or [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]], and takes a –2 penalty on all attack rolls and a –4 penalty to Dexterity. An entangled character who attempts to cast a spell or manifest a power must make a [[rangoric-srd/rules/Concentration (Check)|Concentration check]] or lose it. ^entangled

**Exhausted**: An exhausted character moves at half speed, cannot run or charge, and takes a –6 penalty to Strength and Dexterity. After 1 hour of complete rest, an exhausted character becomes [[#^fatigued|fatigued]]. A fatigued character becomes exhausted by doing something else that would normally cause fatigue. ^exhausted

**Fascinated**: A fascinated creature is entranced by a supernatural or spell effect. The creature stands or sits quietly, taking no actions other than to pay attention to the fascinating effect, for as long as the effect lasts. It takes a –4 penalty on skill checks made as reactions, such as [[rangoric-srd/skills/Perception|Perception]] checks. Any potential threat, such as a hostile creature approaching, makes the fascinating effect attack the fascinated creature again, and if it misses, the effect ends. Any obvious threat, such as someone drawing a weapon, casting a spell, or aiming a ranged weapon at the fascinated creature, automatically breaks the effect. A fascinated creature’s ally may shake it free of the spell as a standard action. ^fascinated

**Fatigued**: A fatigued character can neither run nor [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] and takes a –2 penalty to Strength and Dexterity. Doing anything that would normally cause fatigue causes the fatigued character to become [[#^exhausted|exhausted]]. After 8 hours of complete rest, fatigued characters are no longer fatigued. ^fatigued

**Flat-Footed**: A character who has not yet acted during a combat is flat-footed, not yet reacting normally to the situation. A flat-footed character loses his Dexterity bonus to AC (if any) and cannot make attacks of opportunity. ^flat-footed

**Frightened**: A frightened creature flees from the source of its fear as best it can. If unable to flee, it may fight. A frightened creature takes a –2 penalty on all attack rolls, defenses, skill checks, and ability checks. A frightened creature can use special abilities, including spells, to flee; indeed, the creature must use such means if they are the only way to escape.  
Frightened is like [[#^shaken|shaken]], except that the creature must flee if possible. [[#^panicked|Panicked]] is a more extreme state of fear. ^frightened

**Grappled**: Held in a grapple; see [[rangoric-srd/rules/conditions/Grappled (Condition)|grappled]]. ^grappling

**Helpless**: A helpless character is [[#^paralyzed|paralyzed]], held, bound, sleeping, [[#^unconscious|unconscious]], or otherwise completely at an opponent’s mercy. A helpless target is treated as having a Dexterity of 0 (–5 modifier). Melee attacks against a helpless target get a +4 bonus (equivalent to attacking a [[#^prone|prone]] target). Ranged attacks get no special bonus against helpless targets. Rogues can sneak attack helpless targets. ^helpless

As a full action, an enemy can use a melee weapon to deliver a coup de grace to a helpless foe. An enemy can also use a bow or crossbow, provided he is adjacent to the target. The attacker automatically hits and scores a critical hit. (A rogue also gets her sneak attack damage bonus against a helpless foe when delivering a coup de grace.) If the defender survives, the coup de grace attacks his Fortitude with an attack bonus equal to the damage dealt, and on a hit, he dies.

Delivering a coup de grace provokes attacks of opportunity.

Creatures that are immune to critical hits do not take critical damage, nor can a coup de grace attack their Fortitude to kill them.

**Incorporeal**: Having no physical body. Incorporeal creatures are immune to all nonmagical attack forms. They can be harmed only by other incorporeal creatures, +1 or better magic weapons, spells, spell-like effects, or supernatural effects.  
Also see [[#Incorporeality|Incorporeality]].  
 ^incorporeal

**Invisible**: Visually undetectable; see [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisibility]].

**Knocked Down**: Depending on their size, creatures can be knocked down by winds of high velocity. Creatures on the ground are knocked [[#^prone|prone]] by the force of the wind. Flying creatures are instead blown back 1d6 x 10 feet. ^knocked-down

**Nauseated**: Experiencing stomach distress. Nauseated creatures are unable to attack, cast spells, concentrate on spells, or do anything else requiring attention. The only action such a character can take is a single move action per turn. ^nauseated

**Panicked**: A panicked creature must drop anything it holds and flee at top speed from the source of its fear, as well as any other dangers it encounters, along a random path. It can’t take any other actions. In addition, the creature takes a –2 penalty on all defenses, skill checks, and ability checks. If cornered, a panicked creature [[#^cowering|cowers]] and does not attack, typically using the total defense action in combat. A panicked creature can use special abilities, including spells, to flee; indeed, the creature must use such means if they are the only way to escape.  
Panicked is a more extreme state of fear than [[#^shaken|shaken]] or [[#^frightened|frightened]]. ^panicked

**Paralyzed**: A paralyzed character is frozen in place and unable to move or act. A paralyzed character has effective Dexterity and Strength scores of 0 and is [[#^helpless|helpless]], but can take purely mental actions. A winged creature flying in the air at the time that it becomes paralyzed cannot flap its wings and falls. A paralyzed swimmer can’t swim and may drown. A creature can move through a space occupied by a paralyzed creature, ally or not. Each square occupied by a paralyzed creature that isn’t dead, however, counts as 2 squares. ^paralyzed

**Petrified**: A petrified character has been turned to stone and is considered [[#^unconscious|unconscious]]. If a petrified character cracks or breaks, but the broken pieces are joined with the body as he returns to flesh, he is unharmed. If the character’s petrified body is incomplete when it returns to flesh, the body is likewise incomplete and there is some amount of permanent hit point loss and/or debilitation. ^petrified

**Pinned**: Held tightly in a grapple; see [[rangoric-srd/rules/conditions/Pinned (Condition)|pinned]]. ^pinned

**Prone**: The character is on the ground. He can move only by [[rangoric-srd/combat/Combat Actions#^crawling|crawling]], so he can’t take a 5-foot step, charge, run, or withdraw. An attacker who is prone has a –4 penalty on melee attack rolls and cannot use a ranged weapon (except for a crossbow). A defender who is prone gains a +4 bonus to Armor Class against ranged attacks, but takes a –4 penalty to AC against melee attacks.  
Standing up is a move-equivalent action that provokes an attack of opportunity. ^prone

**Shaken**: A shaken character takes a –2 penalty on attack rolls, defenses, skill checks, and ability checks.  
Shaken is a less severe state of fear than [[#^frightened|frightened]] or [[#^panicked|panicked]]. ^shaken

**Sickened**: The character takes a –2 penalty on all attack rolls, weapon damage rolls, defenses, skill checks, and ability checks. ^sickened

**Spent**: Maximum hit points lowered for a time; see [[rangoric-srd/rules/conditions/Spent (Condition)|spent]]. ^spent

**Stable**: A character who was [[#^dying|dying]] but who has stopped losing hit points and still has negative hit points is stable. The character is no longer dying, but is still [[#^unconscious|unconscious]]. If the character has become stable because of aid from another character (such as a [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] check or magical healing), then the character no longer loses hit points. Each hour, he makes a [[rangoric-srd/combat/Injury and Death#Stable Characters and Recovery|Constitution check]] to become conscious and [[#^disabled|disabled]] (even though his hit points are still negative). ^stable

If the character became stable on his own and hasn’t had help, he is still at risk of losing hit points. He makes the same check each hour, but each failed check costs him 1 hit point.

**Staggered**: A character whose nonlethal damage exactly equals his current hit points is staggered. A staggered character may take a single move action or standard action each round (but not both, nor can she take full actions). A staggered character can still take free, swift, and immediate actions. ^staggered

A character whose current hit points exceed his nonlethal damage is no longer staggered; a character whose nonlethal damage exceeds his hit points becomes unconscious.

**Stunned**: A stunned creature drops everything held, can’t take actions, takes a –2 penalty to AC, and loses his Dexterity bonus to AC (if any). ^stunned

**Turned**: Affected by a turn undead attempt. Turned undead flee for 10 rounds (1 minute) by the best and fastest means available to them. If they cannot flee, they cower. ^turned

**Unconscious**: Knocked out and [[#^helpless|helpless]]. Unconsciousness can result from having negative hit points (but not enough to [[rangoric-srd/combat/Injury and Death#^death|kill]]), or from nonlethal damage in excess of current hit points. ^unconscious
