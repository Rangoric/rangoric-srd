---
srd-type: "overview"
section: "Combat"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-dead-at # 0 for a creature with no Constitution score: destroyed at 0 hit points or less
    name: "Dead At"
    tags: [query]
    steps:
      - subtract-query: query-constitution
      - subtract-query: query-constitution-against-death-for-fighter-levels
  - id: query-constitution-against-death-for-fighter-levels
    name: "Constitution against Death from Fighter Levels"
    tags: [query]
    steps:
      - add-value: Constitution Against Death Per Fighter Level
        sum-of: [untyped]
      - multiply-query: query-class-levels
        query-params:
          class: class-level/fighter
      - multiply-query: query-has-constitution # no Constitution score, nothing to add to
  - id: query-constitution-gone # never 1 for a creature with no Constitution score: it lacks the score, it didn't lose it
    name: "No Constitution Left"
    tags: [query]
    steps:
      - subtract-query: query-constitution
      - add: 1
      - at-least: 0
      - at-most: 1
      - multiply-query: query-has-constitution # monsters/Monster Types, Sybtypes, and Special Abilities
  - id: query-is-dead
    name: "Dead"
    tags: [query]
    steps:
      - add-query: query-current-hit-points
      - subtract-query: query-dead-at
      - multiply: -1
      - add: 1
      - at-least: 0
      - at-most: 1
      - subtract-query: query-cannot-die-from-injury # stops only the hit point part: Constitution 0 and negative levels, next, still kill
      - at-least: 0
      - add-query: query-constitution-gone
      - add-query: query-negative-levels-dead
      - at-most: 1
  - id: query-stabilize-check # the bonus on the Constitution check to become stable, at 0 or negative hit points; action-stabilize-check rolls it
    name: "Stabilize Check"
    tags: [query]
    steps:
      - add-query: query-current-hit-points
      - at-most: 0 # "a penalty on this roll equal to his negative hit point total"
      - add-query: query-constitution-check
      - add-query: query-stabilize-for-fighter-levels
  - id: query-stabilize-for-fighter-levels
    name: "Stabilize Bonus from Fighter Levels"
    tags: [query]
    steps:
      - add-value: Stabilizing Per Fighter Level
        sum-of: [untyped]
      - multiply-query: query-class-levels
        query-params:
          class: class-level/fighter
  - id: query-stabilizes-automatically # 1 for one who becomes stable with no check (Diehard)
    name: "Stabilizes Automatically"
    tags: [query]
    steps:
      - add-value: Stabilizes Automatically
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: action-stabilize-check # the game takes it for a dying character at the start of each of his turns; a failure costs 1 hit point
    name: "Check to Stabilize"
    tags: [action, taken-at-turn-start]
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
      - query: query-stabilizes-automatically
        maximum: 0
      - query: query-bleed-damage # one who bleeds fails every such check: action-fail-to-stabilize in its place
        maximum: 0
    do:
      - id: stabilize
        check: query-stabilize-check
        dc: 10
        natural-20-succeeds: true
    recoil:
      - add-card: stable
        deck: penalties
        on-success: stabilize
      - lose-hit-points: 1
        on-failure: stabilize
  - id: action-fail-to-stabilize # in place of the check for one who bleeds: "automatically fail all Constitution checks made to stabilize", and the hit point a failure costs is "in addition to the continuous damage"
    name: "Fail to Stabilize"
    tags: [action, taken-at-turn-start]
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
      - query: query-stabilizes-automatically
        maximum: 0
      - query: query-bleed-damage
        minimum: 1
    recoil:
      - lose-hit-points: 1
  - id: action-stabilize-automatically # in place of the check for one who needs none
    name: "Stabilize Automatically"
    tags: [action, taken-at-turn-start]
    actor-prerequisites:
      - query: query-is-dying
        minimum: 1
      - query: query-stabilizes-automatically
        minimum: 1
    recoil:
      - add-card: stable
        deck: penalties
  - id: query-cannot-die-from-injury # 1 while neither hit points nor a `kill` step kills the character: working Regeneration
    name: "Can't Die from Injury"
    tags: [query]
    steps:
      - add-value: Cannot Die From Injury
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-is-healthy
    name: "Healthy"
    tags: [query]
    steps:
      - add-query: query-current-hit-points
      - at-least: 0
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-below-zero # 1 at negative hit points while not dead: dying, stable, or stable and conscious (one fighting on too)
    name: "Below 0 Hit Points"
    tags: [query]
    steps:
      - subtract-query: query-current-hit-points
      - at-least: 0
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-holds-stable # 1 while a Stable or Stable and Conscious card is held, a half-orc fights on, or Diehard's holder acts as disabled (rules/Special Abilities and Conditions)
    name: "Holds Stable"
    tags: [query]
    steps:
      - count-cards-by-tags: stable
      - at-most: 1
  - id: query-is-stable-conscious # 1 below 0 hit points, stable and conscious again, or fighting on (Orc Ferocity, Diehard): disabled
    name: "Stable and Conscious"
    tags: [query]
    steps:
      - count-cards-by-tags: [stable, conscious]
      - at-most: 1
      - add-query: query-below-zero
      - add: -1
      - at-least: 0
  - id: query-is-stable # 1 below 0 hit points, stable and still unconscious: no longer dying
    name: "Stable"
    tags: [query]
    steps:
      - add-query: query-below-zero
      - add-query: query-holds-stable
      - add: -1
      - at-least: 0
      - subtract-query: query-is-stable-conscious
  - id: query-is-dying
    name: "Dying"
    tags: [query]
    steps:
      - add-query: query-below-zero
      - subtract-query: query-holds-stable
      - at-least: 0
  - id: query-is-disabled
    name: "Disabled"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-is-healthy
      - subtract-query: query-is-dying
      - subtract-query: query-is-dead
      - subtract-query: query-is-stable
      - at-least: 0
  - id: query-standard-action-damage # damage a standard action, or a swift or immediate cast, deals the character taking it, after the act: 1 while disabled
    name: "Standard Action Damage"
    tags: [query]
    steps:
      - add-query: query-is-disabled
      - subtract-value: Standard Action Without Damage # Unkillable (Vigilante Talent) 6th, Resiliency (Revelation) 11th
        best-of: [base]
      - at-least: 0
  - id: query-standard-action-damage-ends # the cards the point ends: a stable character who takes it is dying again (Disabled); named, as a half-orc's fighting on and Diehard's acting as disabled (also tagged stable) last
    name: "Ended by Standard Action Damage"
    tags: [query]
    find:
      - cards-by-template: stable
      - cards-by-template: stable-conscious
  - id: query-healing-ends # the cards healing to 0 hit points or more ends: one hurt below 0 again is dying, not stable, and Diehard's choice is made again
    name: "Ended by Healing"
    tags: [query]
    find:
      - cards-by-template: stable
      - cards-by-template: stable-conscious
      - cards-by-template: diehard-acting-disabled
  - id: query-any-healing-ends # the cards any healing ends, however little it cures, even on one already whole: bleeding stops with "any effect that heals hit point damage" (rules/conditions/Bleed (Condition))
    name: "Ended by Any Healing"
    tags: [query]
    find:
      - cards-by-tags: bleed
  - id: query-nonlethal-damage
    name: "Nonlethal Damage"
    tags: [query]
    steps:
      - add-scalar: nonlethal
  - id: query-weapon-nonlethal-natively # 1 for an attack whose weapon deals nonlethal damage
    name: "Weapon Deals Nonlethal Damage"
    tags: [query]
    steps:
      - count-subject-tags: nonlethal
      - add-value: Deals Nonlethal # Merciful, when magic weapons are carded (#1075)
        best-of: [base]
      - at-most: 1
  - id: query-weapon-nonlethal # 1 for an attack that deals nonlethal damage: the weapon's own, or the action's choice
    name: "Deals Nonlethal Damage"
    tags: [query]
    steps:
      - add-query: query-weapon-nonlethal-natively
      - add-value: Nonlethal By Choice # Deal Nonlethal Damage
        best-of: [base]
      - at-most: 1
      - subtract-value: Lethal By Choice # Deal Lethal Damage
        best-of: [base]
      - at-least: 0
  - id: query-weapon-has-damage-dice # 1 for an attack with dice of its own: a touch or a net deals no damage
    name: "Deals Damage"
    tags: [query]
    steps:
      - add-subject: die-count
      - at-least: 0
      - at-most: 1
  - id: query-weapon-nonlethal-allowed # 1 for an attack that can be used to deal nonlethal damage by choice
    name: "Can Deal Nonlethal Damage by Choice"
    tags: [query]
    steps:
      - count-subject-tags: melee
      - add-value: Nonlethal Choice Allowed # the slave catcher's lash; blunt arrows with ammunition
        best-of: [base]
      - at-most: 1
      - subtract-query: query-weapon-nonlethal-natively
      - at-least: 0
      - multiply-query: query-weapon-has-damage-dice # no damage to make nonlethal
  - id: query-weapon-nonlethal-not-allowed # 1 for an attack that can't be used to deal nonlethal damage by choice (a bow): Deal Nonlethal Damage bars it
    name: "Can't Deal Nonlethal Damage by Choice"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-nonlethal-allowed
  - id: query-weapon-not-nonlethal-natively # 1 for an attack whose weapon deals lethal damage only: Deal Lethal Damage bars the rest
    name: "Weapon Deals Lethal Damage Only"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-weapon-nonlethal-natively
  - id: query-weapon-nonlethal-choice-penalized # 0 while something lifts the -4 (Flat of the Blade, slave catcher)
    name: "Nonlethal by Choice Penalized"
    tags: [query]
    steps:
      - add-value: Nonlethal Without Penalty
        best-of: [base]
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-weapon-lethal-choice-penalized # 0 while something lifts the -4 (Improved Unarmed Strike)
    name: "Lethal by Choice Penalized"
    tags: [query]
    steps:
      - add-value: Lethal Without Penalty
        best-of: [base]
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-weapon-form-barred # 1 for an attack that a named attack form doesn't fit: asked of each attack while a form is named
    name: "Attack Form Barred"
    tags: [query]
    steps:
      - add-value: Form Barred # Deal Nonlethal Damage, Deal Lethal Damage
        best-of: [base]
      - at-most: 1
  - id: attack-form-nonlethal # a melee weapon that deals lethal damage, used to deal nonlethal damage at -4
    name: "Deal Nonlethal Damage"
    tags: [attack-form]
    effects:
      - on: Nonlethal By Choice # the attack deals nonlethal damage (query-weapon-nonlethal)
        type: base
        magnitude: 1
        for: self
      - on: Attack # -4, unless something lifts it (query-weapon-nonlethal-choice-penalized)
        type: penalty
        magnitude: -4
        for: self
        for-query: query-weapon-nonlethal-choice-penalized
      - on: Form Barred # an attack that can't deal nonlethal damage by choice
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-nonlethal-not-allowed
  - id: attack-form-lethal # a weapon that deals nonlethal damage, used to deal lethal damage at -4
    name: "Deal Lethal Damage"
    tags: [attack-form]
    effects:
      - on: Lethal By Choice # the attack deals lethal damage (query-weapon-nonlethal answers 0)
        type: base
        magnitude: 1
        for: self
      - on: Attack # -4, unless something lifts it (query-weapon-lethal-choice-penalized)
        type: penalty
        magnitude: -4
        for: self
        for-query: query-weapon-lethal-choice-penalized
      - on: Form Barred # a weapon that doesn't deal nonlethal damage
        type: base
        magnitude: 1
        for: self
        for-query: query-weapon-not-nonlethal-natively
  - id: query-nonlethal-immune # constructs and undead are not subject to nonlethal damage
    name: "Immune to Nonlethal Damage"
    tags: [query]
    steps:
      - count-cards-by-tags: creature-type/construct
      - count-cards-by-tags: creature-type/undead
      - add-value: Nonlethal Immunity # One of Us, Ghoulish Aspect; inevitables and others when carded
        best-of: [base]
      - at-most: 1
  - id: query-nonlethal-uncapped # regeneration: nonlethal damage accrues past maximum hit points
    name: "Nonlethal Damage Uncapped"
    tags: [query]
    steps:
      - count-cards-by-template: regeneration
      - at-most: 1
  - id: query-hit-points-above-nonlethal # 1 while current hit points exceed nonlethal damage
    name: "Hit Points Above Nonlethal"
    tags: [query]
    steps:
      - add-query: query-current-hit-points
      - subtract-query: query-nonlethal-damage
      - at-least: 0
      - at-most: 1
  - id: query-conscious-by-ferocity # 1 while ferocity keeps the character conscious below 0 hit points; any nonlethal damage is past them, and knocks him out
    name: "Conscious by Ferocity"
    tags: [query]
    steps:
      - add-value: Ferocity
        best-of: [base]
      - at-most: 1
      - multiply-query: query-below-zero
      - subtract-query: query-nonlethal-damage
      - at-least: 0
  - id: query-fighting-on-knocked-out # 1 while nonlethal damage knocks out one fighting on below 0 hit points (a half-orc's Orc Ferocity, Diehard), who is stable and conscious meanwhile
    name: "Fighting On, Knocked Out"
    tags: [query]
    steps:
      - count-cards-by-template: orc-ferocity-fighting-on
      - count-cards-by-template: diehard-acting-disabled
      - at-most: 1
      - multiply-query: query-below-zero
      - multiply-query: query-nonlethal-damage
      - at-most: 1
  - id: query-mind-gone # 1 while Intelligence, Wisdom or Charisma is lost to 0: unconscious, and nothing that keeps him awake below 0 hit points helps; a dead one isn't
    name: "Mind Gone"
    tags: [query]
    steps:
      - add-query: query-intelligence-gone # rules/Ability Scores
      - add-query: query-wisdom-gone
      - add-query: query-charisma-gone
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-is-unconscious # nonlethal damage past current hit points; negative hit points too (dying or stable), unless stable and conscious or kept conscious by ferocity; and Intelligence, Wisdom or Charisma lost to 0
    name: "Unconscious"
    tags: [query]
    steps:
      - add-query: query-nonlethal-damage
      - subtract-query: query-current-hit-points
      - at-least: 0
      - at-most: 1
      - subtract-query: query-is-dead
      - at-least: 0
      - subtract-query: query-is-stable-conscious
      - subtract-query: query-conscious-by-ferocity
      - at-least: 0
      - add-query: query-fighting-on-knocked-out
      - add-query: query-mind-gone
      - at-most: 1
  - id: query-is-staggered # nonlethal damage equal to current hit points (0 and 0 is disabled, also staggered), or a staggered card
    name: "Staggered"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-hit-points-above-nonlethal
      - at-least: 0
      - count-cards-by-tags: staggered # the Staggered condition (rules/Special Abilities and Conditions)
      - at-most: 1
      - subtract-query: query-is-unconscious
      - subtract-query: query-is-dead
      - at-least: 0
  - id: query-temporary-hit-point-cards # each card holding temporary hit points is one source of them
    name: "Temporary Hit Point Cards"
    tags: [query]
    find:
      - cards-by-tags: temporary-hit-points
  - id: query-temporary-hit-points # part of current hit points; lethal damage comes off them first, newest first
    name: "Temporary Hit Points"
    tags: [query]
    within: query-temporary-hit-point-cards
    steps:
      - add-scalar: temporary-hit-points
      - at-least: 0 # a source started below 0 never lowers current hit points
---

## Combat

### Injury and Death

Your hit points measure how hard you are to kill. No matter how many hit points you lose, your character isn’t hindered in any way until your hit points drop to 0 or lower.

##### Loss of Hit Points

The most common way that your character gets hurt is to take lethal damage and lose hit points

**What Hit Points Represent**: Hit points mean two things in the game world: the ability to take physical punishment and keep going, and the ability to turn a serious blow into a less serious one.

**Effects of Hit Point Damage**: Damage doesn’t slow you down until your current hit points reach 0 or lower. At 0 hit points, you’re disabled.

If your hit point total is negative, but not equal to or greater than your Constitution score, you’re unconscious and dying.

When your negative hit point total is equal to or greater than your Constitution score, you’re dead.

**Massive Damage**: If you ever sustain a single attack that deals damage equal to half your total hit points or more (minimum 50 points of damage) and it doesn’t kill you outright, the damage attacks your Fortitude at +5. If it hits, you die regardless of your current hit points. If you take that much damage from multiple attacks, no one of which dealt that much by itself, the massive damage rule does not apply. ^massive-damage

##### Disabled (0 Hit Points)

When your current hit points drop to exactly 0, you’re disabled. You gain the [[rangoric-srd/rules/conditions/Staggered (Condition)|staggered]] condition and can only take a single move or standard action each turn (but not both, nor can you take full actions). You can take move actions without further injuring yourself, but if you perform any standard action (or any other strenuous action) you take 1 point of damage after completing the act. Unless your activity increased your hit points, you are now at –1 hit points, and you’re dying. ^disabled

Healing that raises your hit points above 0 makes you fully functional again, just as if you’d never been reduced to 0 or fewer hit points.

You can also become disabled when recovering from dying. In this case, it’s a step toward recovery, and you can have fewer than 0 hit points (see Stable Characters and Recovery, below).

##### Dying

When your character’s hit point total is negative, but not equal to or greater than his Constitution score, he’s dying. ^dying

A dying character immediately falls unconscious and can take no actions.

A dying character loses 1 hit point every round. This continues until the character dies or becomes stable (see below).

##### Dead

When your character’s current hit points drop to a negative amount equal to his Constitution score or lower, or if he takes massive damage (see above), he’s dead. A character can also die from taking ability damage or suffering an ability drain that reduces his Constitution to 0. ^death

A creature with no Constitution score, such as a [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^construct|construct]] or an [[rangoric-srd/monsters/Monster Types, Sybtypes, and Special Abilities#^undead|undead]] creature, doesn’t go through dying: its type says when it’s destroyed.

The Dead At, Dead, Dying, Stable, Disabled and Healthy queries follow these rules from current hit points, Constitution and the Stable cards (Special Abilities and Conditions), which the Stabilize action and spell and a heal add and a game adds otherwise; a heal to 0 or more takes them away. A rule that changes when a creature dies changes Dead At or No Constitution Left, and one that keeps injury from killing it gives Cannot Die From Injury, which stops only the hit point part of Dead; neither changes the five states themselves, so exactly one of them always holds. A creature with no Constitution score is Healthy above 0 hit points and Dead, which is how the queries say destroyed, at 0 or less.

##### Stable Characters and Recovery

On the character’s next turn after being reduced to negative hit points (but not dead), and on all later turns, he must make a DC 10 Constitution check to become stable. He takes a penalty on this roll equal to his negative hit point total. A natural 20 on this check is an automatic success. A character who is stable doesn’t need to make this check. If he fails it, he loses 1 hit point. (A character who’s unconscious or dying can’t use any special action that changes the initiative count on which his action occurs.) ^stabilizing

Characters taking continuous damage, such as from an _[[rangoric-srd/spells/Acid Arrow|acid arrow]]_ or a [[rangoric-srd/rules/conditions/Bleed (Condition)|bleed]] effect, automatically fail all Constitution checks made to stabilize. Such characters lose 1 hit point per round in addition to the continuous damage.

You can keep a dying character from losing any more hit points and make him stable with the [[rangoric-srd/actions/Stabilize (Action)|Stabilize]] action, a [[rangoric-srd/actions/First Aid|First Aid]] action.

If any sort of healing cures the dying character of even 1 point of damage, he stops losing hit points and becomes stable.

Healing that raises the dying character’s hit points to 0 makes him conscious and disabled. Healing that raises his hit points to 1 or more makes him fully functional again, just as if he’d never been reduced to 0 or lower. A spellcaster retains the spellcasting capability she had before dropping below 0 hit points.

A stable character who has been tended by a healer or who has been magically healed eventually regains consciousness and recovers hit points naturally. If the character has no one to tend him, however, his life is still in danger, and he may yet slip away.

**Recovering with Help**: One hour after a tended, dying character becomes stable, he must make a DC 10 Constitution check to become conscious, taking a penalty on this roll equal to his negative hit point total. A natural 20 on this check is an automatic success. A conscious character with a negative hit point total is disabled. If he remains unconscious, he makes another check every hour to regain consciousness. Even if unconscious, he recovers hit points naturally. He automatically regains consciousness when his hit points rise to 1 or higher.

**Recovering without Help**: A severely wounded character left alone usually dies. He has a small chance, however, of recovering on his own.

A character who becomes stable on his own (by making the Constitution check while dying) and who has no one to tend to him is treated as a character recovering with help, but every failed Constitution check to regain consciousness costs him 1 hit point. He also does not recover hit points through natural healing.

Once conscious, an unaided character can make a DC 10 Constitution check once per day, after resting for 8 hours, to begin recovering hit points naturally, taking a penalty on this roll equal to his negative hit point total. Failing this check costs him 1 hit point, but doesn’t make him unconscious.

Once an unaided character makes this check, he recovers hit points naturally and is no longer in danger of naturally losing hit points (even if his current hit point total is negative).

##### Healing

After taking damage, you can recover hit points through natural healing or through magical healing. In any case, you can’t regain hit points past your full normal hit point total.

**Natural Healing**: With a full night’s rest (8 hours of sleep or more), you recover 1 hit point per character level. Any significant interruption during your rest prevents you from healing that night.

If you undergo complete bed rest for an entire day and night, you recover twice your character level in hit points.

**Magical Healing**: Various abilities and spells can restore hit points.

**Healing Limits**: You can never recover more hit points than you lost. Magical healing won’t raise your current hit points higher than your full normal hit point total.

**Healing Ability Damage**: Ability damage is temporary, just as hit point damage is. Ability damage returns at the rate of 1 point per night of rest (8 hours) for each affected ability score. Complete bed rest restores 2 points per day (24 hours) for each affected ability score.

##### Temporary Hit Points

Certain effects give a character temporary hit points. When a character gains temporary hit points, note his current hit point total. When the temporary hit points go away the character’s hit points drop to his current hit point total. If the character’s hit points are below his current hit point total at that time, all the temporary hit points have already been lost and the character’s hit point total does not drop further.

When temporary hit points are lost, they cannot be restored as real hit points can be, even by magic.

**Increases in Constitution Score and Current Hit Points**: An increase in a character’s Constitution score, even a temporary one, can give her more hit points (an effective hit point increase), but these are not temporary hit points. They can be restored and they are not lost first as temporary hit points are.

##### Nonlethal Damage

**Dealing Nonlethal Damage**: Certain attacks deal nonlethal damage. Other effects, such as heat or being exhausted, also deal nonlethal damage. When you take nonlethal damage, keep a running total of how much you’ve accumulated. _Do not deduct the nonlethal damage number from your current hit points_. It is not “real” damage. Instead, when your nonlethal damage equals your current hit points, you’re staggered, and when it exceeds your current hit points, you fall unconscious. It doesn’t matter whether the nonlethal damage equals or exceeds your current hit points because the nonlethal damage has gone up or because your current hit points have gone down. If a creature’s nonlethal damage is equal to his total maximum hit points (not his current hit points), all further nonlethal damage is treated as lethal damage. This does not apply to creatures with regeneration. Such creatures simply accrue additional nonlethal damage, increasing the amount of time they remain unconscious.

_Nonlethal Damage with a Weapon that Deals Lethal Damage_: You can use a melee weapon that deals lethal damage to deal nonlethal damage instead, but you take a –4 penalty on your attack roll.

_Lethal Damage with a Weapon that Deals Nonlethal Damage_: You can use a weapon that deals nonlethal damage, including an unarmed strike, to deal lethal damage instead, but you take a –4 penalty on your attack roll.

**Staggered and Unconscious**: When your nonlethal damage equals your current hit points, you’re staggered. You can only take a standard action or a move action in each round. You cease being staggered when your current hit points once again exceed your nonlethal damage.

When your nonlethal damage exceeds your current hit points, you fall unconscious. While unconscious, you are helpless.

Spellcasters who fall unconscious retain any spellcasting ability they had before going unconscious.

**Healing Nonlethal Damage**: You heal nonlethal damage at the rate of 1 hit point per hour per character level.

When a spell or a magical power cures hit point damage, it also removes an equal amount of nonlethal damage.
