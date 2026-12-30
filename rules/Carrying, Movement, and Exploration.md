---
srd-type: "overview"
section: "Rules"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: breakable-item # an item with hardness and hit points: the damage it has taken, and the conditions it has
    name: "Breakable Item"
    tags: [abstract]
    settable-values: [material, alignment, in-shield-hand, in-knuckled-hand] # what it is made of, a weapon's alignments (equipment/Special Materials), and 1 for a held weapon in the hand of a buckler or contoured shield (equipment/armor/Buckler) or in one that wears brass knuckles (equipment/weapons/Brass Knuckles)
    scalars:
      - id: item-damage
        max: query-item-hit-points
        hardness-query: query-item-hardness # comes off damage first
        half-card: broken # added at half its hit points or fewer left
        half-deck: item-conditions
        full-deck: destroyed # where an item at 0 hit points goes (combat/Combat Actions, Dropped Items)
    decks:
      - item-conditions
  - id: breaks-as-light-blade
    base: breakable-item
    name: "Light Blade"
    tags: [abstract]
    hardness: 10
    hit-points: 2
  - id: breaks-as-one-handed-blade
    base: breakable-item
    name: "One-Handed Blade"
    tags: [abstract]
    hardness: 10
    hit-points: 5
  - id: breaks-as-two-handed-blade
    base: breakable-item
    name: "Two-Handed Blade"
    tags: [abstract]
    hardness: 10
    hit-points: 10
  - id: breaks-as-light-metal-hafted
    base: breakable-item
    name: "Light Metal-Hafted Weapon"
    tags: [abstract]
    hardness: 10
    hit-points: 10
  - id: breaks-as-one-handed-metal-hafted
    base: breakable-item
    name: "One-Handed Metal-Hafted Weapon"
    tags: [abstract]
    hardness: 10
    hit-points: 20
  - id: breaks-as-two-handed-metal-hafted
    base: breakable-item
    name: "Two-Handed Metal-Hafted Weapon"
    tags: [abstract]
    hardness: 10
    hit-points: 40
  - id: breaks-as-light-hafted
    base: breakable-item
    name: "Light Hafted Weapon"
    tags: [abstract]
    hardness: 5
    hit-points: 2
  - id: breaks-as-one-handed-hafted
    base: breakable-item
    name: "One-Handed Hafted Weapon"
    tags: [abstract]
    hardness: 5
    hit-points: 5
  - id: breaks-as-two-handed-hafted
    base: breakable-item
    name: "Two-Handed Hafted Weapon"
    tags: [abstract]
    hardness: 5
    hit-points: 10
  - id: breaks-as-projectile-weapon
    base: breakable-item
    name: "Projectile Weapon"
    tags: [abstract]
    hardness: 5
    hit-points: 5
  - id: breaks-as-rope-weapon
    base: breakable-item
    name: "Rope Weapon"
    tags: [abstract]
    hardness: 0
    hit-points: 2
  - id: breaks-as-cloth-weapon
    base: breakable-item
    name: "Cloth Weapon"
    tags: [abstract]
    hardness: 0
    hit-points: 2
  - id: breaks-as-leather-weapon
    base: breakable-item
    name: "Leather Weapon"
    tags: [abstract]
    hardness: 2
    hit-points: 2
  - id: breaks-as-buckler # shields and suits may also be made for a nonhumanoid body (equipment/Equipment General, Item Price)
    base: breakable-item
    name: "Buckler (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 10
    hit-points: 5
  - id: breaks-as-light-wooden-shield
    base: breakable-item
    name: "Light Wooden Shield (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 5
    hit-points: 7
  - id: breaks-as-heavy-wooden-shield
    base: breakable-item
    name: "Heavy Wooden Shield (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 5
    hit-points: 15
  - id: breaks-as-light-steel-shield
    base: breakable-item
    name: "Light Steel Shield (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 10
    hit-points: 10
  - id: breaks-as-heavy-steel-shield
    base: breakable-item
    name: "Heavy Steel Shield (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 10
    hit-points: 20
  - id: breaks-as-tower-shield
    base: breakable-item
    name: "Tower Shield (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 5
    hit-points: 20
  - id: breaks-as-metal-armor
    base: breakable-item
    name: "Metal Armor"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 10
  - id: breaks-as-stone-armor
    base: breakable-item
    name: "Stone Armor"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 8
  - id: breaks-as-wooden-armor
    base: breakable-item
    name: "Wooden Armor (Breaking Items Row)"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 5
  - id: breaks-as-bone-armor
    base: breakable-item
    name: "Bone Armor"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 5
  - id: breaks-as-leather-armor
    base: breakable-item
    name: "Leather or Hide Armor"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 2
  - id: breaks-as-cloth-armor
    base: breakable-item
    name: "Cloth Armor"
    tags: [abstract]
    settable-values: [nonhumanoid]
    hardness: 0
  - id: query-item-hardness
    name: "Item Hardness"
    tags: [query]
    steps:
      - add-subject: hardness
  - id: query-item-hit-points # full hit points: halved for each size below Medium, doubled for each above, and at least 1
    name: "Item Hit Points"
    tags: [query]
    steps:
      - add-subject: hit-points
      - multiply-subject: size
        size-weights: [1, 2, 4, 8, 16, 32, 64, 128, 256]
      - divide: 16
      - at-least: 1
      - multiply-query: query-item-has-hit-points
  - id: query-item-has-hit-points # 1 for a card that writes hit points, else 0
    name: "Item Has Hit Points"
    tags: [query]
    steps:
      - add-subject: hit-points
      - at-most: 1
  - id: query-speed
    name: "Speed"
    tags: [query]
    steps:
      - add-query: query-speed-with
        query-params:
          sprinting: 0
  - id: query-sprinting-speed # the speed when charging, running or withdrawing (ancestries/ancestry-traits/Sprinter)
    name: "Sprinting Speed"
    tags: [query]
    steps:
      - add-query: query-speed-with
        query-params:
          sprinting: 1
  - id: query-speed-with
    name: "Speed, Sprinting or Not"
    tags: [query]
    params: [sprinting] # 1 when charging, running or withdrawing, else 0
    steps:
      - add-query: query-armor-speed-second-step
        query-params:
          sprinting: $sprinting
      - multiply: -5
      - add-query: query-speed-after-first-armor-step
        query-params:
          sprinting: $sprinting
      - divide-query: query-speed-divisor # half speed (entangled), rounded down
  - id: query-sprinting-speed-bonus
    name: "Sprinting Speed Bonus"
    tags: [query]
    params: [sprinting]
    steps:
      - add-value: Sprinting Speed
        best-of: [ancestry]
      - multiply: $sprinting
  - id: query-speed-divisor # 2 while a card halves the character's speed or he is disabled, else 1
    name: "Speed Divisor"
    tags: [query]
    steps:
      - add: 1
      - count-cards-by-tags: half-speed
      - add-query: query-is-disabled # a disabled character moves at half speed (rules/Special Abilities and Conditions)
      - at-most: 2
  - id: query-run-multiplier
    name: "Run Multiplier"
    tags: [query]
    steps:
      - add: 4
      - subtract-query: query-run-limited
      - add-value: Run Multiplier
        sum-of: [untyped]
      - multiply-query: query-not-overloaded # overloaded, 5 feet a round is all it moves
      - add-query: query-overloaded
      - multiply-query: query-can-run # no running at all while entangled
  - id: query-can-run # 0 while a card says the character can't run, else 1
    name: "Can Run"
    tags: [query]
    steps:
      - count-cards-by-tags: cannot-run
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-running-speed
    name: "Running Speed"
    tags: [query]
    steps:
      - add-query: query-sprinting-speed
      - multiply-query: query-run-multiplier
  - id: query-speed-before-armor
    name: "Speed Before Armor"
    tags: [query]
    params: [sprinting]
    steps:
      - add-value: Speed Without Heavy Armor
        sum-of: [untyped]
      - multiply-query: query-no-heavy-armor
      - add-value: Speed
        best-of: [base, enhancement]
        sum-of: [untyped, penalty]
      - add-query: query-default-base-speed # 30 feet with no ancestry (combat/Combat Movement)
      - add-query: query-monk-fast-movement
      - add-query: query-sprinting-speed-bonus
        query-params:
          sprinting: $sprinting
      - multiply-query: query-not-overloaded # overloaded, 5 feet whatever the base speed
      - add-query: query-overloaded-speed
  - id: query-armor-speed-first-step
    name: "Armor Speed First Step"
    tags: [query]
    params: [sprinting]
    steps:
      - add-query: query-speed-before-armor
        query-params:
          sprinting: $sprinting
      - divide: 15
      - multiply-query: query-slowed
  - id: query-speed-after-first-armor-step
    name: "Speed After First Armor Step"
    tags: [query]
    params: [sprinting]
    steps:
      - add-query: query-armor-speed-first-step
        query-params:
          sprinting: $sprinting
      - multiply: -5
      - add-query: query-speed-before-armor
        query-params:
          sprinting: $sprinting
  - id: query-armor-speed-second-step
    name: "Armor Speed Second Step"
    tags: [query]
    params: [sprinting]
    steps:
      - add-query: query-speed-after-first-armor-step
        query-params:
          sprinting: $sprinting
      - divide: 15
      - multiply-query: query-armor-slows-twice
  - id: query-gear-carried # Basic Equipment and Inventory, carried contents included; never Dropped Items
    name: "Gear Carried"
    tags: [query]
    include-carried: true
    find:
      - cards-by-template: basic-equipment
      - cards-by-template: inventory
  - id: query-weight-carried # the weight worn and carried, in tenths of a pound, each item by the size it was made for
    name: "Weight Carried"
    tags: [query]
    within: query-gear-carried
    steps:
      - count-weight-by-tags: gear # gear, at the item table: taken off, then added back at its own
        size-weights: [2, 2, 2, 10, 20, 40, 100, 160, 240]
      - multiply: -1
      - count-weight-by-tags: item
        size-weights: [2, 2, 2, 10, 20, 40, 100, 160, 240] # twentieths of the Medium weight, fine to colossal (Armor for Unusual Creatures)
      - count-weight-by-tags: gear
        size-weights: [2, 2, 2, 5, 20, 40, 100, 160, 240] # gear: one-quarter made for Small (Equipment Goods and Services, Weights)
      - divide: 20
  - id: query-carrying-fours # tens of Strength above 20 (Tremendous Strength)
    name: "Carrying Strength Fours"
    tags: [query]
    steps:
      - add-query: query-strength
      - subtract: 20
      - divide: 10
      - at-least: 0
  - id: query-carrying-ramp # the row less from, at least 0, at most span, times times: what a stretch of rows adds
    name: "Carrying Capacity Ramp"
    tags: [query]
    params: [from, span, times]
    steps:
      - add-query: query-carrying-fours
      - multiply: -10
      - add-query: query-strength # the row of the table: Strength less 10 for each ten above 20
      - subtract: $from
      - at-least: 0
      - at-most: $span
      - multiply: $times
  - id: query-carrying-row-thirds # thirds of the row's heavy load, in pounds, rounded down: 1 the light load, 2 the medium, 3 the heavy
    name: "Carrying Capacity Row Thirds"
    tags: [query]
    params: [thirds]
    steps: # what each row adds to the one before, as ramps: the heavy load of the row
      - add-query: query-carrying-ramp
        query-params:
          from: 0
          span: 10
          times: 10
      - add-query: query-carrying-ramp
        query-params:
          from: 10
          span: 2
          times: 15
      - add-query: query-carrying-ramp
        query-params:
          from: 12
          span: 1
          times: 20
      - add-query: query-carrying-ramp
        query-params:
          from: 13
          span: 2
          times: 25
      - add-query: query-carrying-ramp
        query-params:
          from: 15
          span: 2
          times: 30
      - add-query: query-carrying-ramp
        query-params:
          from: 17
          span: 1
          times: 40
      - add-query: query-carrying-ramp
        query-params:
          from: 18
          span: 2
          times: 50
      - add-query: query-carrying-ramp
        query-params:
          from: 20
          span: 2
          times: 60
      - add-query: query-carrying-ramp
        query-params:
          from: 22
          span: 1
          times: 80
      - add-query: query-carrying-ramp
        query-params:
          from: 23
          span: 2
          times: 100
      - add-query: query-carrying-ramp
        query-params:
          from: 25
          span: 2
          times: 120
      - add-query: query-carrying-ramp
        query-params:
          from: 27
          span: 1
          times: 160
      - add-query: query-carrying-ramp
        query-params:
          from: 28
          span: 1
          times: 200
      - multiply: $thirds
      - divide: 3
  - id: query-carrying-fours-factor # 4 when the tens above 20 are more than past, else 1
    name: "Carrying Capacity Fours Factor"
    tags: [query]
    params: [past]
    steps:
      - add-query: query-carrying-fours
      - subtract: $past
      - at-least: 0
      - at-most: 1
      - multiply: 3
      - add: 1
  - id: query-carrying-size-larger # times when the size is more than past steps larger than Medium, else 0
    name: "Carrying Capacity Size Larger"
    tags: [query]
    params: [past, times]
    steps:
      - add-query: query-size-steps-larger
        query-params:
          past: $past
      - at-most: 1
      - multiply: $times
  - id: query-carrying-size-smaller # times when the size is more than past steps smaller than Medium, else 0
    name: "Carrying Capacity Size Smaller"
    tags: [query]
    params: [past, times]
    steps:
      - add-query: query-size-steps-smaller
        query-params:
          past: $past
      - at-most: 1
      - multiply: $times
  - id: query-quadruped # 1 when a card the character holds says it carries as a quadruped
    name: "Quadruped"
    tags: [query]
    steps:
      - count-cards-by-tags: quadruped
      - at-most: 1
  - id: query-carrying-quadruped-eighths # what a quadruped adds to the multiplier in eighths, else 0
    name: "Carrying Capacity Quadruped"
    tags: [query]
    steps:
      - add: 4 # Medium 12 in place of 8
      - add-query: query-carrying-size-larger # Large 24, Huge 48, Gargantuan 96, Colossal 192
        query-params:
          past: 0
          times: 4
      - add-query: query-carrying-size-larger
        query-params:
          past: 1
          times: 8
      - add-query: query-carrying-size-larger
        query-params:
          past: 2
          times: 16
      - add-query: query-carrying-size-larger
        query-params:
          past: 3
          times: 32
      - add-query: query-carrying-size-smaller # Small 8, Tiny 6, Diminutive 4, Fine 2
        query-params:
          past: 0
          times: -2
      - add-query: query-carrying-size-smaller
        query-params:
          past: 3
          times: -1
      - multiply-query: query-quadruped
  - id: query-carrying-multiplier-eighths # the size's multiplier in eighths (Large 16, Small 6; a quadruped's own table), times 4 for each ten above 20
    name: "Carrying Capacity Multiplier"
    tags: [query]
    steps:
      - add: 8
      - add-query: query-carrying-size-larger
        query-params:
          past: 0
          times: 8
      - add-query: query-carrying-size-larger
        query-params:
          past: 1
          times: 16
      - add-query: query-carrying-size-larger
        query-params:
          past: 2
          times: 32
      - add-query: query-carrying-size-larger
        query-params:
          past: 3
          times: 64
      - add-query: query-carrying-size-smaller
        query-params:
          past: 0
          times: -2
      - add-query: query-carrying-size-smaller
        query-params:
          past: 1
          times: -2
      - add-query: query-carrying-size-smaller
        query-params:
          past: 2
          times: -2
      - add-query: query-carrying-size-smaller
        query-params:
          past: 3
          times: -1
      - add-query: query-carrying-quadruped-eighths
      - multiply-query: query-carrying-fours-factor
        query-params:
          past: 0
      - multiply-query: query-carrying-fours-factor
        query-params:
          past: 1
      - multiply-query: query-carrying-fours-factor
        query-params:
          past: 2
      - multiply-query: query-carrying-fours-factor
        query-params:
          past: 3
  - id: query-light-load-limit # the heaviest light load, in tenths of a pound (the load queries work it out themselves)
    name: "Light Load Limit"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds
        query-params:
          thirds: 1
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - divide: 8
  - id: query-medium-load-limit # the heaviest medium load, in tenths of a pound (the load queries work it out themselves)
    name: "Medium Load Limit"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds
        query-params:
          thirds: 2
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - divide: 8
  - id: query-heavy-load-limit # the heaviest heavy load (the maximum load), in tenths of a pound
    name: "Heavy Load Limit (Maximum Load)"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds
        query-params:
          thirds: 3
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - divide: 8
  - id: query-lift-off-ground-limit # twice the maximum load, in tenths of a pound
    name: "Lift Off the Ground"
    tags: [query]
    steps:
      - add-query: query-heavy-load-limit
      - multiply: 2
  - id: query-push-or-drag-limit # five times the maximum load, in tenths of a pound
    name: "Push or Drag"
    tags: [query]
    steps:
      - add-query: query-heavy-load-limit
      - multiply: 5
  - id: query-weight-carried-eighths # the weight carried times 8, to compare with a limit before its last division
    name: "Weight Carried Eighths"
    tags: [query]
    steps:
      - add-query: query-weight-carried
      - multiply: 8
  - id: query-medium-or-heavy-load # 1 over the light load limit, else 0
    name: "Medium or Heavy Load"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds # the limit before its last division by 8, so the chain stays short
        query-params:
          thirds: 1
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - multiply: -1
      - add-query: query-weight-carried-eighths
      - at-least: 0
      - at-most: 1
  - id: query-heavy-load # 1 over the medium load limit, else 0
    name: "Heavy Load"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds # the limit before its last division by 8, so the chain stays short
        query-params:
          thirds: 2
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - multiply: -1
      - add-query: query-weight-carried-eighths
      - at-least: 0
      - at-most: 1
  - id: query-overloaded # 1 over the heavy load limit (the maximum load), else 0
    name: "Overloaded"
    tags: [query]
    steps:
      - add-query: query-carrying-row-thirds # the limit before its last division by 8, as the other loads
        query-params:
          thirds: 3
      - multiply-query: query-carrying-multiplier-eighths
      - multiply: 10
      - multiply: -1
      - add-query: query-weight-carried-eighths
      - at-least: 0
      - at-most: 1
  - id: query-not-overloaded # 1 less overloaded
    name: "Not Overloaded"
    tags: [query]
    steps:
      - add: 1
      - subtract-query: query-overloaded
  - id: query-overloaded-speed # 5 when overloaded, else 0
    name: "Overloaded Speed"
    tags: [query]
    steps:
      - add-query: query-overloaded
      - multiply: 5
  - id: query-load # 0 light, 1 medium, 2 heavy, 3 overloaded
    name: "Load"
    tags: [query]
    steps:
      - add-query: query-medium-or-heavy-load
      - add-query: query-heavy-load
      - add-query: query-overloaded
  - id: carrying-load # a medium load caps Dexterity to AC at +3, a heavy one at +1 (overloaded loses the bonus instead: query-loses-dexterity-bonus)
    name: "Carrying Load"
    effects:
      - on: AC
        limit: query-dexterity-modifier
        to: 3
        conditional-when-query: query-load
        conditional-minimum: 1
      - on: AC
        limit: query-dexterity-modifier
        to: 1
        conditional-when-query: query-load
        conditional-minimum: 2
  - id: query-load-check-penalty # 0, -3, -6 (an overloaded load stays -6)
    name: "Load Check Penalty"
    tags: [query]
    steps:
      - add-query: query-load
      - at-most: 2
      - multiply: -3
  - id: query-load-check-penalty-past-armor # how much worse than the suit's penalty the load's is, else 0
    name: "Load Check Penalty Past Armor"
    tags: [query]
    steps:
      - add-query: query-load-check-penalty
      - subtract-query: query-body-armor-check-penalty
      - at-most: 0
  - id: query-skill-load-check-penalty-past-armor # the same for one skill's penalty, which may ignore the suit's part
    name: "Skill Load Check Penalty Past Armor"
    tags: [query]
    params: [ignored]
    steps:
      - add-query: query-load-check-penalty
      - subtract-query: query-skill-body-armor-check-penalty
        query-params:
          ignored: $ignored
      - at-most: 0
  - id: query-slowed # the worse figure: slowed once by armor or load (a load slows past Normal Speed Under Load)
    name: "Slowed by Armor or Load"
    tags: [query]
    steps:
      - add-query: query-medium-or-heavy-load
      - add-query: query-heavy-load
      - subtract-value: Normal Speed Under Load
        best-of: [base]
      - at-least: 0
      - add-query: query-armor-slows
      - at-most: 1
  - id: query-run-limited # x3: heavy armor or a heavy load
    name: "Run Limited by Armor or Load"
    tags: [query]
    steps:
      - add-query: query-armor-limits-run
      - add-query: query-heavy-load
      - at-most: 1
---

# Carrying, Movement, and Exploration

## Carrying Capacity

Encumbrance rules determine how much a character’s armor and equipment slow him or her down. Encumbrance comes in two parts: encumbrance by armor and encumbrance by total weight.

**Encumbrance by Armor**: A character’s armor defines his or her maximum Dexterity bonus to AC, armor check penalty, speed, and running speed. Unless your character is weak or carrying a lot of gear, that’s all you need to know. The extra gear your character carries won’t slow him or her down any more than the armor already does.

If your character is weak or carrying a lot of gear, however, then you’ll need to calculate encumbrance by weight. Doing so is most important when your character is trying to carry some heavy object.

**Weight**: If you want to determine whether your character’s gear is heavy enough to slow him or her down more than the armor already does, total the weight of all the character’s items, including armor, weapons, and gear. Compare this total to the character’s Strength on Table: Carrying Capacity. Depending on how the weight compares to the character’s carrying capacity, he or she may be carrying a light, medium, or heavy load. Like armor, a character’s load affects his or her maximum Dexterity bonus to AC, carries a check penalty (which works like an armor check penalty), reduces the character’s speed, and affects how fast the character can run, as shown on Table: Carrying Loads. A medium or heavy load counts as medium or heavy armor for the purpose of abilities or skills that are restricted by armor. Carrying a light load does not encumber a character.

If your character is wearing armor, use the worse figure (from armor or from load) for each category. Do not stack the penalties.

**Lifting and Dragging**: A character can lift as much as his or her maximum load over his or her head.

A character can lift as much as double his or her maximum load off the ground, but he or she can only stagger around with it. While overloaded in this way, the character loses any Dexterity bonus to AC and can move only 5 feet per round (as a full action).

A character can generally push or drag along the ground as much as five times his or her maximum load. Favorable conditions can double these numbers, and bad circumstances can reduce them to one-half or less.

**Bigger and Smaller Creatures**: The figures on Table: Carrying Capacity are for Medium bipedal creatures. A larger bipedal creature can carry more weight depending on its size category, as follows: Large x2, Huge x4, Gargantuan x8, Colossal x16. A smaller creature can carry less weight depending on its size category, as follows: Small x3/4, Tiny x1/2, Diminutive x1/4, Fine x1/8.

Quadrupeds can carry heavier loads than characters can. Instead of the multipliers given above, multiply the value corresponding to the creature’s Strength score from Table: Carrying Capacity by the appropriate modifier, as follows: Fine x1/4, Diminutive x1/2, Tiny x3/4, Small x1, Medium x1-1/2, Large x3, Huge x6, Gargantuan x12, Colossal x24.

**Tremendous Strength**: For Strength scores not shown on Table: Carrying Capacity, find the Strength score between 20 and 29 that has the same number in the “ones” digit as the creature’s Strength score does and multiply the numbers in that for by 4 for every ten points the creature’s strength is above the score for that row.

**Table: CARRYING CAPACITY**

| Strength Score | Light Load      | Medium Load | Heavy Load    |
| -------------- | --------------- | ----------- | ------------- |
| 1              | 3 lb. or less   | 4–6 lb.     | 7–10 lb.      |
| 2              | 6 lb. or less   | 7–13 lb.    | 14–20 lb.     |
| 3              | 10 lb. or less  | 11–20 lb.   | 21–30 lb.     |
| 4              | 13 lb. or less  | 14–26 lb.   | 27–40 lb.     |
| 5              | 16 lb. or less  | 17–33 lb.   | 34–50 lb.     |
| 6              | 20 lb. or less  | 21–40 lb.   | 41–60 lb.     |
| 7              | 23 lb. or less  | 24–46 lb.   | 47–70 lb.     |
| 8              | 26 lb. or less  | 27–53 lb.   | 54–80 lb.     |
| 9              | 30 lb. or less  | 31–60 lb.   | 61–90 lb.     |
| 10             | 33 lb. or less  | 34–66 lb.   | 67–100 lb.    |
| 11             | 38 lb. or less  | 39–76 lb.   | 77–115 lb.    |
| 12             | 43 lb. or less  | 44–86 lb.   | 87–130 lb.    |
| 13             | 50 lb. or less  | 51–100 lb.  | 101–150 lb.   |
| 14             | 58 lb. or less  | 59–116 lb.  | 117–175 lb.   |
| 15             | 66 lb. or less  | 67–133 lb.  | 134–200 lb.   |
| 16             | 76 lb. or less  | 77–153 lb.  | 154–230 lb.   |
| 17             | 86 lb. or less  | 87–173 lb.  | 174–260 lb.   |
| 18             | 100 lb. or less | 101–200 lb. | 201–300 lb.   |
| 19             | 116 lb. or less | 117–233 lb. | 234–350 lb.   |
| 20             | 133 lb. or less | 134–266 lb. | 267–400 lb.   |
| 21             | 153 lb. or less | 154–306 lb. | 307–460 lb.   |
| 22             | 173 lb. or less | 174–346 lb. | 347–520 lb.   |
| 23             | 200 lb. or less | 201–400 lb. | 401–600 lb.   |
| 24             | 233 lb. or less | 234–466 lb. | 467–700 lb.   |
| 25             | 266 lb. or less | 267–533 lb. | 534–800 lb.   |
| 26             | 306 lb. or less | 307–613 lb. | 614–920 lb.   |
| 27             | 346 lb. or less | 347–693 lb. | 694–1,040 lb. |
| 28             | 400 lb. or less | 401–800 lb. | 801–1,200 lb. |
| 29             | 466 lb. or less | 467–933 lb. | 934–1,400 lb. |
| +10            | x4              | x4          | x4            |

**Table: CARRYING LOADS**

| Load   | Max Dex | Check Penalty | –—— Speed —–— (30 ft.) | –—— Speed —–— (20 ft.) | Run |
| ------ | ------- | ------------- | ---------------------- | ---------------------- | --- |
| Medium | +3      | –3            | 20 ft.                 | 15 ft.                 | x4  |
| Heavy  | +1      | –6            | 20 ft.                 | 15 ft.                 | x3  |

##### Armor and Encumbrance for Other Base Speeds

The table below provides reduced speed figures for all base speeds from 5 feet to 120 feet (in 5-foot increments).

| Base Speed | Reduced Speed | Base Speed  | Reduced Speed |
| ---------- | ------------- | ----------- | ------------- |
| 5 ft.      | 5 ft.         | 65 ft.      | 45 ft.        |
| 10–15 ft.  | 10 ft.        | 70–75 ft.   | 50 ft.        |
| 20 ft.     | 15 ft.        | 80 ft.      | 55 ft.        |
| 25–30 ft.  | 20 ft.        | 85–90 ft.   | 60 ft.        |
| 35 ft.     | 25 ft.        | 95 ft.      | 65 ft.        |
| 40–45 ft.  | 30 ft.        | 100–105 ft. | 70 ft.        |
| 50 ft.     | 35 ft.        | 110 ft.     | 75 ft.        |
| 55–60 ft.  | 40 ft.        | 115–120 ft. | 80 ft.        |

## Movement

There are three movement scales, as follows.

- Tactical, for combat, measured in feet (or squares) per round.

- Local, for exploring an area, measured in feet per minute.

- Overland, for getting from place to place, measured in miles per hour or miles per day.

**Modes of Movement**: While moving at the different movement scales, creatures generally walk, hustle, or run.

_Walk_: A walk represents unhurried but purposeful movement at 3 miles per hour for an unencumbered human.

_Hustle_: A hustle is a jog at about 6 miles per hour for an unencumbered human. A character moving his or her speed twice in a single round, or moving that speed in the same round that he or she performs a standard action or another move action is hustling when he or she moves.

_Run (x3)_: Moving three times speed is a running pace for a character in heavy armor.

_Run (x4)_: Moving four times speed is a running pace for a character in light, medium, or no armor. It represents about 12 miles per hour for an unencumbered human.

#### Tactical Movement

Use tactical movement for combat. Characters generally don’t walk during combat—they hustle or run. A character who moves his or her speed and takes some action is hustling for about half the round and doing something else the other half.

**Hampered Movement**: Difficult terrain, obstacles, or poor visibility can hamper movement. When movement is hampered, each square moved into usually counts as two squares, effectively reducing the distance that a character can cover in a move.

If more than one condition applies, multiply together all additional costs that apply. (This is a specific exception to the normal rule for doubling)

In some situations, your movement may be so hampered that you don’t have sufficient speed even to move 5 feet (1 square). In such a case, you may use a full action to move 5 feet (1 square) in any direction, even diagonally. Even though this looks like a 5-foot step, it’s not, and thus it provokes attacks of opportunity normally. (You can’t take advantage of this rule to move through impassable terrain or to move when all movement is prohibited to you.)

You can’t run or [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] through any square that would hamper your movement.

#### Local Movement

Characters exploring an area use local movement, measured in feet per minute.

**Walk**: A character can walk without a problem on the local scale.

**Hustle**: A character can hustle without a problem on the local scale. See Overland Movement, below, for movement measured in miles per hour.

**Run**: A character can [[rangoric-srd/combat/Combat Actions#Run|run]] for a number of rounds equal to his Constitution score on the local scale without needing to rest.

#### Overland Movement

Characters covering long distances cross-country use overland movement. Overland movement is measured in miles per hour or miles per day. A day represents 8 hours of actual travel time. For rowed watercraft, a day represents 10 hours of rowing. For a sailing ship, it represents 24 hours.

**Walk**: A character can walk 8 hours in a day of travel without a problem. Walking for longer than that can wear him or her out (see Forced March, below).

**Hustle**: A character can hustle for 1 hour without a problem. Hustling for a second hour in between sleep cycles deals 1 point of nonlethal damage, and each additional hour deals twice the damage taken during the previous hour of hustling. A character who takes any nonlethal damage from hustling becomes [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]].

A fatigued character can’t run or [[rangoric-srd/combat/Combat Special Attacks#Charge|charge]] and takes a penalty of –2 to Strength and Dexterity. Eliminating the nonlethal damage also eliminates the fatigue.

**Run**: A character can’t run for an extended period of time.

Attempts to run and rest in cycles effectively work out to a hustle.

**Terrain**: The terrain through which a character travels affects how much distance he or she can cover in an hour or a day (see Table: Terrain and Overland Movement). A highway is a straight, major, paved road. A road is typically a dirt track. A trail is like a road, except that it allows only single-file travel and does not benefit a party traveling with vehicles. Trackless terrain is a wild area with no paths.

**Forced March**: In a day of normal walking, a character walks for 8 hours. The rest of the daylight time is spent making and breaking camp, resting, and eating.

A character can walk for more than 8 hours in a day by making a forced march. For each hour of marching beyond 8 hours, a Constitution check (DC 10, +2 per extra hour) is required. If the check fails, the character takes 1d6 points of nonlethal damage. A character who takes any nonlethal damage from a forced march becomes [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]]. Eliminating the nonlethal damage also eliminates the fatigue. It’s possible for a character to march into unconsciousness by pushing himself too hard.

**Mounted Movement**: A mount bearing a rider can move at a hustle. The damage it takes when doing so, however, is lethal damage, not nonlethal damage. The creature can also be ridden in a forced march, but its Constitution checks automatically fail, and, again, the damage it takes is lethal damage. Mounts also become [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]] when they take any damage from hustling or forced marches.

See Table: Mounts and Vehicles for mounted speeds and speeds for vehicles pulled by draft animals.

**Waterborne Movement**: See Table: Mounts and Vehicles for speeds for water vehicles.

**Table: MOVEMENT AND DISTANCE**

|                          | ——————— Speed ——–————: 15 feet | ——————— Speed ——–————: 20 feet | ——————— Speed ——–————: 30 feet | ——————— Speed ——–————: 40 feet |
| ------------------------ | ------------------------------ | ------------------------------ | ------------------------------ | ------------------------------ |
| One Round (Tactical) (1) |                                |                                |                                |                                |
| Walk                     | 15 ft.                         | 20 ft.                         | 30 ft.                         | 40 ft.                         |
| Hustle                   | 30 ft.                         | 40 ft.                         | 60 ft.                         | 80 ft.                         |
| Run (x3)                 | 45 ft.                         | 60 ft.                         | 90 ft.                         | 120 ft.                        |
| Run (x4)                 | 60 ft.                         | 80 ft.                         | 120 ft.                        | 160 ft.                        |
| One Minute (Local)       |                                |                                |                                |                                |
| Walk                     | 150 ft.                        | 200 ft.                        | 300 ft.                        | 400 ft.                        |
| Hustle                   | 300 ft.                        | 400 ft.                        | 600 ft.                        | 800 ft.                        |
| Run (x3)                 | 450 ft.                        | 600 ft.                        | 900 ft.                        | 1,200 ft.                      |
| Run (x4)                 | 600 ft.                        | 800 ft.                        | 1,200 ft.                      | 1,600 ft.                      |
| One Hour (Overland)      |                                |                                |                                |                                |
| Walk                     | 1-1/2 miles                    | 2 miles                        | 3 miles                        | 4 miles                        |
| Hustle                   | 3 miles                        | 4 miles                        | 6 miles                        | 8 miles                        |
| Run                      | —                              | —                              | —                              | —                              |
| One Day (Overland)       |                                |                                |                                |                                |
| Walk                     | 12 miles                       | 16 miles                       | 24 miles                       | 32 miles                       |
| Hustle                   | —                              | —                              | —                              | —                              |
| Run                      | —                              | —                              | —                              | —                              |

1 _Tactical movement is often measured in squares on the battle grid (1 square = 5 feet) rather than feet._

**Table: HAMPERED MOVEMENT**

| Condition         | Additional Movement Cost |
| ----------------- | ------------------------ |
| Difficult terrain | x2                       |
| Obstacle (1)      | x2                       |
| Poor visibility   | x2                       |
| Impassable        | —                        |

1 _May require a skill check_

**Table: TERRAIN AND OVERLAND MOVEMENT**

| Terrain        | Highway | Road or Trail | Trackless |
| -------------- | ------- | ------------- | --------- |
| Desert, sandy  | x1      | x1/2          | x1/2      |
| Forest         | x1      | x1            | x1/2      |
| Hills          | x1      | x3/4          | x1/2      |
| Jungle         | x1      | x3/4          | x1/4      |
| Moor           | x1      | x1            | x3/4      |
| Mountains      | x3/4    | x3/4          | x1/2      |
| Plains         | x1      | x1            | x3/4      |
| Swamp          | x1      | x3/4          | x1/2      |
| Tundra, frozen | x1      | x3/4          | x3/4      |

**Table: MOUNTS AND VEHICLES**

| Mount/Vehicle                      | Per Hour    | Per Day  |
| ---------------------------------- | ----------- | -------- |
| Mount (carrying load)              |             |          |
| Light horse or light warhorse      | 6 miles     | 48 miles |
| Light horse (151–450 lb.) (1)      | 4 miles     | 32 miles |
| Light warhorse (231–690 lb.) (1)   | 4 miles     | 32 miles |
| Heavy horse or heavy warhorse      | 5 miles     | 40 miles |
| Heavy horse (201–600 lb.) (1)      | 3-1/2 miles | 28 miles |
| Heavy warhorse (301–900 lb.) (1)   | 3-1/2 miles | 28 miles |
| Pony or warpony                    | 4 miles     | 32 miles |
| Pony (76–225 lb.) (1)              | 3 miles     | 24 miles |
| Warpony (101–300 lb.) (1)          | 3 miles     | 24 miles |
| Donkey or mule                     | 3 miles     | 24 miles |
| Donkey (51–150 lb.) (1)            | 2 miles     | 16 miles |
| Mule (231–690 lb.) (1)             | 2 miles     | 16 miles |
| Dog, riding                        | 4 miles     | 32 miles |
| Dog, riding (101–300 lb.) (1)      | 3 miles     | 24 miles |
| Cart or wagon                      | 2 miles     | 16 miles |
| Ship                               |             |          |
| Raft or barge (poled or towed) (2) | 1/2 mile    | 5 miles  |
| Keelboat (rowed) (2)               | 1 mile      | 10 miles |
| Rowboat (rowed) (2)                | 1-1/2 miles | 15 miles |
| Sailing ship (sailed)              | 2 miles     | 48 miles |
| Warship (sailed and rowed)         | 2-1/2 miles | 60 miles |
| Longship (sailed and rowed)        | 3 miles     | 72 miles |
| Galley (rowed and sailed)          | 4 miles     | 96 miles |

1 _Quadrupeds, such as horses, can carry heavier loads than characters can. See Carrying Capacity, above, for more information._

2 _Rafts, barges, keelboats, and rowboats are used on lakes and rivers. If going downstream, add the speed of the current (typically 3 miles per hour) to the speed of the vehicle. In addition to 10 hours of being rowed, the vehicle can also float an additional 14 hours, if someone can guide it, so add an additional 42 miles to the daily distance traveled. These vehicles can’t be rowed against any significant current, but they can be pulled upstream by draft animals on the shores._

#### Moving in Three Dimensions

##### Tactical Aerial Movement

A flying creature moves freely within these limits, with no check:

- It stays aloft at the end of its turn as long as it moved more than half its speed.
- It can turn up to 45 degrees by spending 5 feet of movement.
- It can climb at half speed, at an angle of up to 45 degrees.
- It can descend at any angle at normal speed.

These limits apply only to movement on the creature’s current turn. At the start of its next turn it can set off in a different direction without a check.

Anything beyond these limits, such as hovering, moving slower, turning sharper or climbing steeper, takes an Acrobatics check; see [[rangoric-srd/skills/Acrobatics#Flying|Flying]]. A creature’s maneuverability and size make those checks easier or harder.

#### Evasion and Pursuit

In round-by-round movement, simply counting off squares, it’s impossible for a slow character to get away from a determined fast character without mitigating circumstances. Likewise, it’s no problem for a fast character to get away from a slower one.

When the speeds of the two concerned characters are equal, there’s a simple way to resolve a chase: If one creature is pursuing another, both are moving at the same speed, and the chase continues for at least a few rounds, have them make opposed Dexterity checks to see who is the faster over those rounds. If the creature being chased wins, it escapes. If the pursuer wins, it catches the fleeing creature.

Sometimes a chase occurs overland and could last all day, with the two sides only occasionally getting glimpses of each other at a distance. In the case of a long chase, an opposed Constitution check made by all parties determines which can keep pace the longest. If the creature being chased rolls the highest, it gets away. If not, the chaser runs down its prey, outlasting it with stamina.

#### Moving Around in Squares

In general, when the characters aren’t engaged in round-by-round combat, they should be able to move anywhere and in any manner that you can imagine real people could. A 5-foot square, for instance, can hold several characters; they just can’t all fight effectively in that small space. The rules for movement are important for combat, but outside combat they can impose unnecessary hindrances on character activities.

## Exploration

#### Vision and Light

Dwarves and half-orcs have darkvision, but everyone else needs light to see by. See Table: Light Sources and Illumination for the radius that a light source illuminates and how long it lasts. The increased entry indicates an area outside the lit radius in which the light level is increased by one step (from darkness to dim light, for example).

In an area of bright light, all characters can see clearly. Some creatures, such as those with [[rangoric-srd/rules/Special Abilities and Conditions#Light Sensitivity|light sensitivity]] and [[rangoric-srd/rules/Special Abilities and Conditions#Light Blindness|light blindness]], take penalties while in areas of bright light. A creature can’t hide in an area of bright light unless it is [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] or has cover. Areas of bright light include outside in direct sunshine and inside the area of a daylight spell.

Normal light functions just like bright light, but characters with light sensitivity and light blindness do not take penalties. Areas of normal light include underneath a forest canopy during the day, within 20 feet of a torch, and inside the area of a light spell.

In an area of dim light, a character can see somewhat. Creatures within this area have concealment (20% miss chance in combat) from those without darkvision or the ability to see in darkness. A creature within an area of dim light can make a Stealth check to conceal itself. Areas of dim light include outside at night with a moon in the sky, bright starlight, and the area between 20 and 40 feet from a torch.

In areas of darkness, creatures without darkvision are effectively [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]]. In addition to the obvious effects, a blinded creature has a 50% miss chance in combat (all opponents have total concealment), loses any Dexterity bonus to AC, takes a –2 penalty to AC, moves at half speed, and takes a –4 penalty on [[rangoric-srd/skills/Investigation|Investigation]] checks and all Strength- and Dexterity-based skill checks. Areas of darkness include an unlit dungeon chamber, most caverns, and outside on a cloudy, moonless night.

Characters with low-light vision (elves, gnomes, and half-elves) can see objects twice as far away as the given radius. Double the effective radius of bright light, normal light, and dim light for such characters.

Characters with darkvision (dwarves and half-orcs) can see lit areas normally as well as dark areas within 60 feet. A creature can’t hide within 60 feet of a character with darkvision unless it is invisible or has cover.

**Table: LIGHT SOURCES AND ILLUMINATION**

| Object                   | Normal        | Increased     | Duration      |
| ------------------------ | ------------- | ------------- | ------------- |
| Candle                   | n/a (1)       | 5 ft.         | 1 hr.         |
| Everburning torch        | 20 ft.        | 40 ft.        | Permanent     |
| Lamp, common             | 15 ft.        | 30 ft.        | 6 hr./pint    |
| Lantern, bullseye (2)    | 60-ft. cone   | 120-ft. cone  | 6 hr./pint    |
| Lantern, hooded          | 30 ft.        | 60 ft.        | 6 hr./pint    |
| Sunrod                   | 30 ft.        | 60 ft.        | 6 hr.         |
| Torch                    | 20 ft.        | 40 ft.        | 1 hr.         |
| Spell                    | Normal        | Increased     | Duration      |
| Continual flame          | 20 ft.        | 40 ft.        | Permanent     |
| Dancing lights (torches) | 20 ft. (each) | 40 ft. (each) | 1 min.        |
| Daylight                 | 60 ft. (3)    | 120 ft.       | 10 min./level |
| Light                    | 20 ft.        | 40 ft.        | 10 min./level |

1 _A candle does not provide normal light, only dim light._

2 _A bullseye lantern illuminates a cone, not a radius._

3 _The light for a daylight spell is bright light._

#### Breaking and Entering

**When attempting to break an object, you have two choices**: smash it with a weapon or break it with sheer strength.

##### Smashing an Object

Smashing a weapon or shield with a slashing or bludgeoning weapon is accomplished by the [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] special attack. Smashing an object is a lot like sundering a weapon or shield, except that your combat maneuver check is opposed by the object’s AC. Generally, you can smash an object only with a bludgeoning or slashing weapon.

**Armor Class**: Objects are easier to hit than creatures because they usually don’t move, but many are tough enough to shrug off some damage from each blow. An object’s Armor Class is equal to 10 + its size modifier + its Dexterity modifier. An inanimate object has not only a Dexterity of 0 (–5 penalty to AC), but also an additional –2 penalty to its AC. Furthermore, if you take a full action to line up a shot, you get an automatic hit with a melee weapon and a +5 bonus on attack rolls with a ranged weapon.

**Hardness**: Each object has hardness—a number that represents how well it resists damage. Whenever an object takes damage, subtract its hardness from the damage. Only damage in excess of its hardness is deducted from the object’s hit points (see Table: Common Armor, Weapon, and Shield Hardness and Hit Points; Table: Substance Hardness and Hit Points; and Table: Object Hardness and Hit Points).

**Hit Points**: An object’s hit point total depends on what it is made of and how big it is (see Table: Common Armor, Weapon, and Shield Hardness and Hit Points; Table: Substance Hardness and Hit Points; and Table: Object Hardness and Hit Points). When an object’s hit points reach 0, it’s ruined.

Very large objects have separate hit point totals for different sections.

_Energy Attacks_: Acid and sonic attacks deal damage to most objects just as they do to creatures; roll damage and apply it normally after a successful hit. Electricity and fire attacks deal half damage to most objects; divide the damage dealt by 2 before applying the hardness. Cold attacks deal one-quarter damage to most objects; divide the damage dealt by 4 before applying the hardness.

_Ranged Weapon Damage_: Objects take half damage from ranged weapons (unless the weapon is a [[rangoric-srd/rules/Siege Engines|siege engine]] or something similar). Divide the damage dealt by 2 before applying the object’s hardness.

_Ineffective Weapons_: Certain weapons just can’t effectively deal damage to certain objects.

_Immunities_: Objects are immune to nonlethal damage and to critical hits.

Even animated objects, which are otherwise considered creatures, have these immunities because they are constructs.

_Magic Armor, Shields, and Weapons_: Each +1 of enhancement bonus adds 2 to the hardness of armor, a weapon, or a shield and +10 to the item’s hit points.

_Vulnerability to Certain Attacks_: Certain attacks are especially successful against some objects. In such cases, attacks deal double their normal damage and may ignore the object’s hardness.

_Damaged Objects_: A damaged object remains functional with the [[rangoric-srd/rules/conditions/Broken (Condition)|broken]] condition until the item’s hit points are reduced to 0, at which point it is destroyed.

Damaged (but not destroyed) objects can be repaired with the [[rangoric-srd/skills/Background#Making Things|Craft]] skill and a number of spells.

**Defenses**: Nonmagical, unattended items have no defenses. Spells hit them automatically, so they are always affected. An item attended by a character (being grasped, touched, or worn) uses the character’s defenses.

Magic items always have defenses. A magic item’s Fortitude, Reflex, and Will Defenses are equal to 12 + one-half its caster level. An attended magic item uses its owner’s defenses or its own, whichever is better.

_Animated Objects_: Animated objects count as creatures for purposes of determining their Armor Class (do not treat them as inanimate objects).

##### Breaking Items

When a character tries to break something with sudden force rather than by dealing damage, use a Strength check (rather than an attack roll and damage roll, as with the [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] special attack) to see whether he or she succeeds. The DC depends more on the construction of the item than on the material.

If an item has lost half or more of its hit points, the item gains the broken condition and the DC to break it drops by 2.

Larger and smaller creatures get size bonuses and size penalties on Strength checks to break open doors as follows: Fine –16, Diminutive –12, Tiny –8, Small –4, Large +4, Huge +8, Gargantuan +12, Colossal +16.

A crowbar or portable ram improves a character’s chance of breaking open a door.

**Table: COMMON ARMOR, WEAPON, AND SHIELD HARDNESS AND HIT POINTS**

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

2 _Varies by material; see Table: Substance Hardness and Hit Points._

**Which row an item uses**: A weapon’s groups, and whether it is light, one-handed or two-handed, choose its row, unless its note names another.

- Heavy and light blades use the blade rows, even when they are in another group too.
- Axes, flails, hammers, pole arms and spears use the hafted rows.
- Bows, crossbows, firearms and anything else that launches ammunition use the projectile row.
- A shield used as a weapon uses its shield row.
- Any other weapon uses the metal-hafted row if it is mostly metal, or the hafted row if it isn’t.
- A thrown weapon that isn’t light, one-handed or two-handed counts as light, except a javelin of any kind, which counts as one-handed.
- Ammunition has no row.
- A weapon made mostly of rope, cloth or leather has that substance’s hardness and 2 hit points, whatever its group and even if it launches ammunition, unless its note says otherwise.

Armor has the hardness of its main material: metal 10, stone 8, wood or bone 5, leather or hide 2, cloth 0. Armor whose material has a hardness of its own, in the table below or in [[rangoric-srd/equipment/Special Materials|Special Materials]], uses that instead. Armor made of anything else has the hardness of the closest of the materials named here.

**Table: SUBSTANCE HARDNESS AND HIT POINTS**

| Substance       | Hardness | Hit Points           |
| --------------- | -------- | -------------------- |
| Paper or cloth  | 0        | 2/inch of thickness  |
| Rope            | 0        | 2/inch of thickness  |
| Glass           | 1        | 1/inch of thickness  |
| Ice             | 0        | 3/inch of thickness  |
| Leather or hide | 2        | 5/inch of thickness  |
| Wood            | 5        | 10/inch of thickness |
| Stone           | 8        | 15/inch of thickness |
| Iron or steel   | 10       | 30/inch of thickness |
| Mithral         | 15       | 30/inch of thickness |
| Adamantine      | 20       | 40/inch of thickness |

**Table: SIZE AND ARMOR CLASS OF OBJECTS**

| Size       | AC Modifier |
| ---------- | ----------- |
| Colossal   | –8          |
| Gargantuan | –4          |
| Huge       | –2          |
| Large      | –1          |
| Medium     | +0          |
| Small      | +1          |
| Tiny       | +2          |
| Diminutive | +4          |
| Fine       | +8          |

**Table: OBJECT HARDNESS AND HIT POINTS**

| Object                     | Hardness | Hit Points | Break DC |
| -------------------------- | -------- | ---------- | -------- |
| Rope (1 inch diam.)        | 0        | 2          | 23       |
| Simple wooden door         | 5        | 10         | 15       |
| Small chest                | 5        | 1          | 17       |
| Good wooden door           | 5        | 15         | 18       |
| Treasure chest             | 5        | 15         | 23       |
| Strong wooden door         | 5        | 20         | 25       |
| Masonry wall (1 ft. thick) | 8        | 90         | 35       |
| Hewn stone (3 ft. thick)   | 8        | 540        | 50       |
| Chain                      | 10       | 5          | 26       |
| Manacles                   | 10       | 10         | 26       |
| Masterwork manacles        | 10       | 10         | 28       |
| Iron door (2 in. thick)    | 10       | 60         | 28       |

**Table: DCs TO BREAK OR BURST ITEMS**

| Strength Check to:     | DC                |
| ---------------------- | ----------------- |
| Break down simple door | 15                |
| Break down good door   | 18                |
| Break down strong door | 25                |
| Burst rope bonds       | 23                |
| Bend iron bars         | 24                |
| Break down barred door | 25                |
| Burst chain bonds      | 26                |
| Break down iron door   | 28                |
| Condition              | DC Adjustment (1) |
| Hold portal            | +5                |
| Arcane lock            | +10               |

1 _If both apply, use the larger number._
