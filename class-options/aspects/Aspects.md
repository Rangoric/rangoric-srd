---
srd-type: "overview"
section: "Class Options"
status: draft
pi-review: 2026-11-10
cards:
  - id: shifter-alternate # one claw made another natural attack (^aspects-alternate-natural-attacks): its kind and damage types change, the rest is her claw's
    base: natural-weapon
    name: "Alternate Natural Attack"
    tags: [abstract, shifter-claw, grown-claw-attack, shifter-alternate, unique]
    die-count: 1
    die-sides: 4
  - id: shifter-alternate-action
    name: "Alternate Natural Attack"
    tags: [abstract, action]
    actor-prerequisites:
      - query: query-card-by-id
        query-params:
          id: shifter-claws-extending
        minimum: 1
      - query: query-claw-attacked # nor after a claw's attack, before she extended them too
        maximum: 0
  - id: shifter-bite
    base: shifter-alternate
    name: "Shifter Bite"
    tags: [natural-weapon/bite]
    counts-as: bite
    damage-types: [bludgeoning, piercing, slashing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/bite
  - id: shifter-alternate-bite
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Bite"
    on: Proficient # always, not only while it is out
    type: base
    magnitude: 1
    for-tags: natural-weapon/bite
    recoil:
      - add-card: shifter-bite
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-wing
    base: shifter-alternate
    name: "Shifter Wing"
    tags: [natural-weapon/wing]
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/wing
  - id: shifter-alternate-wing
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Wing"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/wing
    recoil:
      - add-card: shifter-wing
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-gore
    base: shifter-alternate
    name: "Shifter Gore"
    tags: [natural-weapon/gore]
    counts-as: gore
    damage-types: [piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/gore
    applies-when-query: query-horns-bare # the gore with serrated horncaps takes this one's place
  - id: shifter-alternate-gore
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Gore"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/gore
    recoil:
      - add-card: shifter-gore
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-hoof
    base: shifter-alternate
    name: "Shifter Hoof"
    tags: [natural-weapon/hoof]
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/hoof
  - id: shifter-alternate-hoof
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Hoof"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/hoof
    recoil:
      - add-card: shifter-hoof
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-slam
    base: shifter-alternate
    name: "Shifter Slam"
    tags: [natural-weapon/slam]
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/slam
  - id: shifter-alternate-slam
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Slam"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/slam
    recoil:
      - add-card: shifter-slam
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-tail-slap
    base: shifter-alternate
    name: "Shifter Tail Slap"
    tags: [natural-weapon/tail-slap]
    counts-as: tail-slap
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/tail-slap
    applies-when-query: query-tail-bare # a tail attachment's slap takes this one's place, with everything her claws give it; so does a tailblade, with nothing from them
  - id: shifter-alternate-tail-slap
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Tail Slap"
    actor-prerequisites: # the base's two, and no tailblade on the tail
      - query: query-card-by-id
        query-params:
          id: shifter-claws-extending
        minimum: 1
      - query: query-claw-attacked
        maximum: 0
      - query: query-card-by-id
        query-params:
          id: tailblade
        maximum: 0
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/tail-slap
    recoil:
      - add-card: shifter-tail-slap
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-talon
    base: shifter-alternate
    name: "Shifter Talon"
    tags: [natural-weapon/talon]
    damage-types: [slashing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/talon
  - id: shifter-alternate-talon
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Talon"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/talon
    recoil:
      - add-card: shifter-talon
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-sting
    base: shifter-alternate
    name: "Shifter Sting"
    tags: [natural-weapon/sting]
    damage-types: [piercing]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/sting
  - id: shifter-alternate-sting
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Sting"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/sting
    recoil:
      - add-card: shifter-sting
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-tentacle
    base: shifter-alternate
    name: "Shifter Tentacle"
    tags: [natural-weapon/tentacle]
    damage-types: [bludgeoning]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/tentacle
  - id: shifter-alternate-tentacle
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Tentacle"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/tentacle
    recoil:
      - add-card: shifter-tentacle
        deck: natural-weapons
        of: shifter-claws-extended
  - id: shifter-pincers
    base: shifter-alternate
    name: "Shifter Pincers"
    tags: [natural-weapon/pincers]
    effects:
      - on: Proficient
        type: base
        magnitude: 1
        for-tags: natural-weapon/pincers
      - on: Attack Barred # made with a hand, and both are full
        type: base
        magnitude: 1
        for: self
        conditional-when-query: query-hands-full
        conditional-minimum: 2
    damage-types: [bludgeoning]
  - id: shifter-alternate-pincers
    base: shifter-alternate-action
    name: "Alternate Natural Attack: Pincers"
    on: Proficient
    type: base
    magnitude: 1
    for-tags: natural-weapon/pincers
    recoil:
      - add-card: shifter-pincers
        deck: natural-weapons
        of: shifter-claws-extended
---

# Aspects

The aspects a [[rangoric-srd/classes/Shifter|shifter]] can take with the [[rangoric-srd/classes/Shifter#^shifter-aspect|shifter aspect]] class feature. The shifter’s class note says how aspects work: how long a minor form lasts and how she takes it on ([[rangoric-srd/classes/Shifter#^shifter-aspect|shifter aspect]]), taking her major form ([[rangoric-srd/classes/Shifter#^shifter-wild-shape|wild shape]]), and taking several minor forms at once ([[rangoric-srd/classes/Shifter#^shifter-chimeric-aspect|chimeric aspect]], [[rangoric-srd/classes/Shifter#^shifter-greater-chimeric-aspect|greater chimeric aspect]] and [[rangoric-srd/classes/Shifter#^shifter-final-aspect|final aspect]]). Each aspect note says only what its minor and major forms grant; the levels in them are shifter levels.

**Alternate Natural Attacks**: Each aspect ends with its alternate natural attacks. When a shifter in her natural form extends her [[rangoric-srd/classes/Shifter#^shifter-claws|shifter claws]], she can make one claw an alternate natural attack listed under one of her aspects instead, such as a falcon’s talons or a bear’s bite, and she can have up to two different alternate natural attacks this way. An alternate natural attack changes only the attack’s type and its damage type; otherwise it works as her claw does. ^aspects-alternate-natural-attacks

**All aspects**: [[rangoric-srd/class-options/aspects/Bat Aspect|Bat]], [[rangoric-srd/class-options/aspects/Bear Aspect|Bear]], [[rangoric-srd/class-options/aspects/Boar Aspect|Boar]], [[rangoric-srd/class-options/aspects/Bull Aspect|Bull]], [[rangoric-srd/class-options/aspects/Crocodile Aspect|Crocodile]], [[rangoric-srd/class-options/aspects/Deinonychus Aspect|Deinonychus]], [[rangoric-srd/class-options/aspects/Dolphin Aspect|Dolphin]], [[rangoric-srd/class-options/aspects/Dragonfly Aspect|Dragonfly]], [[rangoric-srd/class-options/aspects/Electric Eel Aspect|Electric Eel]], [[rangoric-srd/class-options/aspects/Elephant Aspect|Elephant]], [[rangoric-srd/class-options/aspects/Falcon Aspect|Falcon]], [[rangoric-srd/class-options/aspects/Frog Aspect|Frog]], [[rangoric-srd/class-options/aspects/Giant Wasp Aspect|Giant Wasp]], [[rangoric-srd/class-options/aspects/Horse Aspect|Horse]], [[rangoric-srd/class-options/aspects/Lion Aspect|Lion]], [[rangoric-srd/class-options/aspects/Lizard Aspect|Lizard]], [[rangoric-srd/class-options/aspects/Mantis Aspect|Mantis]], [[rangoric-srd/class-options/aspects/Monkey Aspect|Monkey]], [[rangoric-srd/class-options/aspects/Mouse Aspect|Mouse]], [[rangoric-srd/class-options/aspects/Octopus Aspect|Octopus]], [[rangoric-srd/class-options/aspects/Owl Aspect|Owl]], [[rangoric-srd/class-options/aspects/Peafowl Aspect|Peafowl]], [[rangoric-srd/class-options/aspects/Scorpion Aspect|Scorpion]], [[rangoric-srd/class-options/aspects/Snake Aspect|Snake]], [[rangoric-srd/class-options/aspects/Snapping Turtle Aspect|Snapping Turtle]], [[rangoric-srd/class-options/aspects/Spider Aspect|Spider]], [[rangoric-srd/class-options/aspects/Stag Aspect|Stag]], [[rangoric-srd/class-options/aspects/Tiger Aspect|Tiger]], [[rangoric-srd/class-options/aspects/Wolf Aspect|Wolf]], [[rangoric-srd/class-options/aspects/Wolverine Aspect|Wolverine]].
