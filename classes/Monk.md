---
srd-type: "class"
section: "Classes"
alignment: "Any lawful"
hit-die: "d10"
bab: full
fort: good
ref: good
will: poor
skill-points: "4 + Int modifier"
status: draft
pi-review: 2026-11-02
decks:
  - id: monk-features
    name: "Class Features"
    cards: [hit-die-d10, bab-full, fortitude-good, reflex-good, will-poor, skill-points-4, monk-level-point]
  - id: monk-bonus-feat-1
    name: "Monk Bonus Feat"
    granted: true
    capacity:
      - tag: monk-bonus
        value: 1
      - tag: monk-bonus-level/6
        value: 0
      - tag: monk-bonus-level/10
        value: 0
  - id: monk-bonus-feat-6
    name: "Monk Bonus Feat"
    granted: true
    capacity:
      - tag: monk-bonus
        value: 1
      - tag: monk-bonus-level/10
        value: 0
  - id: monk-bonus-feat-10
    name: "Monk Bonus Feat"
    granted: true
    capacity:
      - tag: monk-bonus
        value: 1
  - id: monk-ki-power-4
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/6
        value: 0
      - tag: ki-power-level/7
        value: 0
      - tag: ki-power-level/8
        value: 0
      - tag: ki-power-level/10
        value: 0
      - tag: ki-power-level/12
        value: 0
      - tag: ki-power-level/16
        value: 0
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-6
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/7
        value: 0
      - tag: ki-power-level/8
        value: 0
      - tag: ki-power-level/10
        value: 0
      - tag: ki-power-level/12
        value: 0
      - tag: ki-power-level/16
        value: 0
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-8
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/10
        value: 0
      - tag: ki-power-level/12
        value: 0
      - tag: ki-power-level/16
        value: 0
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-10
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/12
        value: 0
      - tag: ki-power-level/16
        value: 0
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-12
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/16
        value: 0
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-16
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
      - tag: ki-power-level/18
        value: 0
  - id: monk-ki-power-18
    name: "Ki Power"
    capacity:
      - tag: option-type/ki-power
        value: 1
  - id: monk-style-strike
    name: "Style Strike"
    capacity:
      - tag: option-type/style-strike
        value: 1
cards:
  - id: monk-level-0
    name: "Monk"
    tags: [class-level, class-level/monk, level-slot, abstract, unique]
    decks: [monk-features]
  - id: monk-level-1
    base: monk-level-0
    name: "Monk 1"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 0
        as-of: levels
    decks:
      - id: monk-features
        cards: [fortitude-good-bonus, reflex-good-bonus, monk-ac-bonus, monk-flurry-of-blows-1, monk-stunning-fist, monk-unarmed-strike, monk-unarmed-damage-1d6]
      - id: monk-unarmed-strike-feat
        name: "Unarmed Strike"
        granted: true
        cards: [improved-unarmed-strike]
      - id: monk-class-skills
        name: "Class Skills"
        cards: [class-skill-acrobatics, class-skill-athletics, class-skill-escape-artist, class-skill-intimidation, class-skill-investigation, class-skill-perception, class-skill-sense-motive, class-skill-society, class-skill-stealth, class-skill-meditation, class-skill-theology]
      - id: proficiencies
        name: "Proficiencies"
        cards: [weapon-proficiency-club, weapon-proficiency-light-crossbow, weapon-proficiency-heavy-crossbow, weapon-proficiency-dagger, weapon-proficiency-handaxe, weapon-proficiency-javelin, weapon-proficiency-kama, weapon-proficiency-nunchaku, weapon-proficiency-quarterstaff, weapon-proficiency-sai, weapon-proficiency-short-sword, weapon-proficiency-shortspear, weapon-proficiency-shuriken, weapon-proficiency-siangham, weapon-proficiency-sling, weapon-proficiency-spear, weapon-proficiency-monk, weapon-proficiency-monks-cudgel, weapon-proficiency-iron-pipe, weapon-proficiency-rake]
      - monk-bonus-feat-1
  - id: monk-level-2
    base: monk-level-0
    name: "Monk 2"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 1
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 1
        as-of: levels
    decks:
      - monk-bonus-feat-1
      - id: monk-features
        cards: [monk-evasion]
  - id: monk-level-3
    base: monk-level-0
    name: "Monk 3"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 2
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 2
        as-of: levels
    decks:
      - id: monk-features
        cards: [monk-fast-movement-10, monk-ki-pool, monk-ki-strike-magic]
  - id: monk-level-4
    base: monk-level-0
    name: "Monk 4"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 3
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 3
        as-of: levels
    decks:
      - monk-ki-power-4
      - id: monk-features
        cards: [monk-ac-bonus-1, monk-unarmed-damage-1d8, monk-stunning-fist-fatigued, monk-still-mind]
  - id: monk-level-5
    base: monk-level-0
    name: "Monk 5"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 4
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 4
        as-of: levels
    decks:
      - monk-style-strike
      - id: monk-features
        cards: [monk-purity-of-body, monk-style-strike-1]
  - id: monk-level-6
    base: monk-level-0
    name: "Monk 6"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 5
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 5
        as-of: levels
    decks:
      - monk-bonus-feat-6
      - monk-ki-power-6
      - id: monk-features
        cards: [monk-fast-movement-20]
  - id: monk-level-7
    base: monk-level-0
    name: "Monk 7"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 6
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 6
        as-of: levels
    decks:
      - id: monk-features
        cards: [monk-ki-strike-cold-iron-and-silver]
  - id: monk-level-8
    base: monk-level-0
    name: "Monk 8"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 7
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 7
        as-of: levels
    decks:
      - monk-ki-power-8
      - id: monk-features
        cards: [monk-ac-bonus-2, monk-unarmed-damage-1d10, monk-stunning-fist-sickened]
  - id: monk-level-9
    base: monk-level-0
    name: "Monk 9"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 8
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 8
        as-of: levels
    decks:
      - monk-style-strike
      - id: monk-features
        cards: [monk-improved-evasion, monk-fast-movement-30]
  - id: monk-level-10
    base: monk-level-0
    name: "Monk 10"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 9
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 9
        as-of: levels
    decks:
      - monk-bonus-feat-10
      - monk-ki-power-10
      - id: monk-features
        cards: [monk-ki-strike-lawful]
  - id: monk-level-11
    base: monk-level-0
    name: "Monk 11"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 10
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 10
        as-of: levels
    decks:
      - id: monk-features
        cards: [monk-flurry-of-blows-2]
  - id: monk-level-12
    base: monk-level-0
    name: "Monk 12"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 11
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 11
        as-of: levels
    decks:
      - monk-ki-power-12
      - id: monk-features
        cards: [monk-ac-bonus-3, monk-unarmed-damage-2d6, monk-stunning-fist-staggered, monk-fast-movement-40]
  - id: monk-level-13
    base: monk-level-0
    name: "Monk 13"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 12
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 12
        as-of: levels
    decks:
      - monk-style-strike
      - id: monk-features
        cards: [monk-tongue-of-the-sun-and-moon]
  - id: monk-level-14
    base: monk-level-0
    name: "Monk 14"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 13
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 13
        as-of: levels
    decks:
      - monk-bonus-feat-10
      - monk-ki-power-12
  - id: monk-level-15
    base: monk-level-0
    name: "Monk 15"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 14
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 14
        as-of: levels
    decks:
      - id: monk-features
        cards: [monk-style-strike-2, monk-fast-movement-50]
  - id: monk-level-16
    base: monk-level-0
    name: "Monk 16"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 15
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 15
        as-of: levels
    decks:
      - monk-ki-power-16
      - id: monk-features
        cards: [monk-ac-bonus-4, monk-unarmed-damage-2d8, monk-stunning-fist-blinded-or-deafened, monk-ki-strike-adamantine]
  - id: monk-level-17
    base: monk-level-0
    name: "Monk 17"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 16
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 16
        as-of: levels
    decks:
      - monk-style-strike
      - id: monk-features
        cards: [monk-timeless-body]
  - id: monk-level-18
    base: monk-level-0
    name: "Monk 18"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 17
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 17
        as-of: levels
    decks:
      - monk-bonus-feat-10
      - monk-ki-power-18
      - id: monk-features
        cards: [monk-fast-movement-60]
  - id: monk-level-19
    base: monk-level-0
    name: "Monk 19"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 18
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 18
        as-of: levels
    decks:
      - id: monk-features
        cards: [monk-flawless-mind]
  - id: monk-level-20
    base: monk-level-0
    name: "Monk 20"
    prerequisites:
      - query: query-class-levels
        query-params:
          class: class-level/monk
        minimum: 19
        as-of: levels
      - query: query-class-levels
        query-params:
          class: class-level/monk
        maximum: 19
        as-of: levels
    decks:
      - monk-ki-power-18
      - id: monk-features
        cards: [monk-ac-bonus-5, monk-unarmed-damage-2d10, monk-stunning-fist-paralyzed, monk-perfect-self]
  - id: monk-level-point
    name: "Monk Level +1"
    effects:
      - on: Monk Level
        type: levels
        magnitude: 1
      - on: Ki Pool Levels
        type: sixths
        magnitude: 3
        conditional-when-tags: ki-pool/monk
  - id: query-monk-level
    name: "Monk Level"
    tags: [query]
    steps:
      - add-value: Monk Level
        sum-of: [levels]
  - id: query-monk-unhindered # 1 with no armor, no shield (a buckler not counted with Unhindering Shield) and no medium or heavy load, else 0
    name: "Monk Unhindered"
    tags: [query]
    steps:
      - add-value: Monk Ignores Shield
        best-of: [base]
      - multiply: -1
      - count-cards-by-tags: shield
      - count-cards-by-tags: armor
      - add-query: query-medium-or-heavy-load
      - at-least: 0
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-monk-ac-bonus
    name: "Monk AC Bonus"
    tags: [query]
    steps:
      - add-query: query-wisdom-bonus
      - multiply-value: Monk Wisdom To AC
        best-of: [base]
      - add-value: Monk AC Bonus
        sum-of: [untyped]
      - multiply-query: query-monk-unhindered
      - multiply-query: query-not-helpless
  - id: query-monk-fast-movement # max(fast movement if unhindered, Speed's enhancement) − Speed's enhancement
    name: "Monk Fast Movement"
    tags: [query]
    steps:
      - add-value: Monk Fast Movement
        best-of: [enhancement]
      - multiply-query: query-monk-unhindered
      - subtract-value: Speed
        best-of: [enhancement]
      - at-least: 0
  - id: monk-ac-bonus
    name: "AC Bonus (Wisdom)"
    on: Monk Wisdom To AC
    type: base
    magnitude: 1
  - id: monk-flurry-of-blows-1
    name: "Flurry of Blows (1 Bonus Attack)"
  - id: monk-stunning-fist
    name: "Stunning Fist (Monk)"
  - id: query-unarmed-damage-monk-level # monk level + what Martial Discipline, Monastic Legacy and Unarmed Combat Mastery add, while held
    name: "Unarmed Damage Monk Level"
    tags: [query]
    steps:
      - add-query: query-monk-level
      - add-query: query-martial-discipline-levels
      - add-query: query-monastic-legacy-levels
      - add-query: query-unarmed-combat-mastery-levels
  - id: monk-unarmed-strike
    name: "Unarmed Strike"
  - id: monk-unarmed-damage-1d6
    name: "Unarmed Damage 1d6"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: unarmed-strike
      - on: Base Damage
        die-count: 1
        die-sides: 6
        for: brass-knuckles
  - id: monk-evasion
    name: "Evasion"
    on: Evasion
    type: base
    magnitude: 1
    conditional-when-query: query-light-or-no-armor
  - id: monk-fast-movement-10
    name: "Fast Movement +10 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 10
  - id: monk-ki-pool
    base: ki-pool
    name: "Ki Pool"
    tags: [ki-pool/class, ki-pool/monk]
    override: query-ki-ability-wisdom
  - id: monk-ki-strike-magic
    name: "Ki Strike (Magic)"
  - id: monk-ac-bonus-1
    name: "AC Bonus +1"
    on: Monk AC Bonus
    type: untyped
    magnitude: 1
  - id: monk-unarmed-damage-1d8
    name: "Unarmed Damage 1d8"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: unarmed-strike
      - on: Base Damage
        die-count: 1
        die-sides: 8
        for: brass-knuckles
  - id: monk-stunning-fist-fatigued
    name: "Stunning Fist (Fatigued)"
  - id: monk-still-mind
    name: "Still Mind"
  - id: monk-purity-of-body
    name: "Purity of Body"
  - id: monk-style-strike-1
    name: "Style Strike 1/round"
  - id: monk-fast-movement-20
    name: "Fast Movement +20 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 20
  - id: monk-ki-strike-cold-iron-and-silver
    name: "Ki Strike (Cold Iron and Silver)"
  - id: monk-ac-bonus-2
    name: "AC Bonus +2"
    on: Monk AC Bonus
    type: untyped
    magnitude: 1
  - id: monk-unarmed-damage-1d10
    name: "Unarmed Damage 1d10"
    effects:
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: unarmed-strike
      - on: Base Damage
        die-count: 1
        die-sides: 10
        for: brass-knuckles
  - id: monk-stunning-fist-sickened
    name: "Stunning Fist (Sickened)"
  - id: monk-improved-evasion
    name: "Improved Evasion"
    on: Improved Evasion
    type: base
    magnitude: 1
    conditional-when-query: query-light-or-no-armor
  - id: monk-fast-movement-30
    name: "Fast Movement +30 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 30
  - id: monk-ki-strike-lawful
    name: "Ki Strike (Lawful)"
  - id: monk-flurry-of-blows-2
    name: "Flurry of Blows (2 Bonus Attacks)"
  - id: monk-ac-bonus-3
    name: "AC Bonus +3"
    on: Monk AC Bonus
    type: untyped
    magnitude: 1
  - id: monk-unarmed-damage-2d6
    name: "Unarmed Damage 2d6"
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: unarmed-strike
      - on: Base Damage
        die-count: 2
        die-sides: 6
        for: brass-knuckles
  - id: monk-stunning-fist-staggered
    name: "Stunning Fist (Staggered)"
  - id: monk-fast-movement-40
    name: "Fast Movement +40 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 40
  - id: monk-tongue-of-the-sun-and-moon
    name: "Tongue of the Sun and Moon"
  - id: monk-style-strike-2
    name: "Style Strike 2/round"
  - id: monk-fast-movement-50
    name: "Fast Movement +50 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 50
  - id: monk-ac-bonus-4
    name: "AC Bonus +4"
    on: Monk AC Bonus
    type: untyped
    magnitude: 1
  - id: monk-unarmed-damage-2d8
    name: "Unarmed Damage 2d8"
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: unarmed-strike
      - on: Base Damage
        die-count: 2
        die-sides: 8
        for: brass-knuckles
  - id: monk-stunning-fist-blinded-or-deafened
    name: "Stunning Fist (Blinded or Deafened)"
  - id: monk-ki-strike-adamantine
    name: "Ki Strike (Adamantine)"
  - id: monk-timeless-body
    name: "Timeless Body"
  - id: monk-fast-movement-60
    name: "Fast Movement +60 ft."
    on: Monk Fast Movement
    type: enhancement
    magnitude: 60
  - id: monk-flawless-mind
    name: "Flawless Mind"
  - id: monk-ac-bonus-5
    name: "AC Bonus +5"
    on: Monk AC Bonus
    type: untyped
    magnitude: 1
  - id: monk-unarmed-damage-2d10
    name: "Unarmed Damage 2d10"
    effects:
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: unarmed-strike
      - on: Base Damage
        die-count: 2
        die-sides: 10
        for: brass-knuckles
  - id: monk-stunning-fist-paralyzed
    name: "Stunning Fist (Paralyzed)"
  - id: monk-perfect-self
    name: "Perfect Self"
  - id: weapon-proficiency-monk
    name: "Weapon Proficiency (Monk Weapons)"
    tags: [proficiency]
    on: Proficient
    type: base
    magnitude: 1
    for-tags: [monk]
---

## Character Classes

### Monk

Physical and mental perfection—that is the life goal of every monk. For these skilled warriors, martial prowess and mental clarity are one and the same. Capable of pummeling foes with both fist and weapon, monks are among the more versatile combatants on the battlefield. Monks are also able to harness their ki, a spiritual life force that resides within, allowing them to perform amazing acts of acrobatics and mystical skill. All of this depends on incredible discipline and focus, and monks spend their entire lives perfecting these arts.

**Role**: Monks excel at overcoming even the most daunting perils, striking where it's least expected, and taking advantage of enemy vulnerabilities. Fleet of foot and skilled in combat, monks can navigate any battlefield with ease, aiding allies wherever they are needed most.

**Alignment**: Any lawful.

**Hit Die**: d10.

**[[rangoric-srd/rules/Base Attack Bonus|Base Attack Bonus]]**: Full (1 per level).

**[[rangoric-srd/rules/Saving Throws|Saving Throws]]**: Good Fortitude and Reflex, poor Will.

###### Class Skills

The monk’s class skills (and the key ability for each skill) are

- [[rangoric-srd/skills/Acrobatics|Acrobatics]] (Dex)
- [[rangoric-srd/skills/Athletics|Athletics]] (Str)
- [[rangoric-srd/skills/Escape Artist|Escape Artist]] (Dex)
- [[rangoric-srd/skills/Intimidation|Intimidation]] (Cha)
- [[rangoric-srd/skills/Investigation|Investigation]] (Int)
- [[rangoric-srd/skills/Perception|Perception]] (Wis)
- [[rangoric-srd/skills/Sense Motive|Sense Motive]] (Wis)
- [[rangoric-srd/skills/Society|Society]] (Int)
- [[rangoric-srd/skills/Stealth|Stealth]] (Dex)
- [[rangoric-srd/skills/Meditation|Meditation]] (Wis)
- [[rangoric-srd/skills/Theology|Theology]] (Int).

**Skill Points at Each Level**: 4 + Int modifier.

**Table: The Monk** ^table-the-monk

| Level | Special                                                                   | Unarmed Damage | AC Bonus | Fast Movement |
| ----- | ------------------------------------------------------------------------- | -------------- | -------- | ------------- |
| 1st   | Bonus feat, flurry of blows (bonus attack), stunning fist, unarmed strike | 1d6            | +0       | +0 ft.        |
| 2nd   | Bonus feat, evasion                                                       | 1d6            | +0       | +0 ft.        |
| 3rd   | Fast movement, ki pool, ki strike (magic)                                 | 1d6            | +0       | +10 ft.       |
| 4th   | Ki power, still mind                                                      | 1d8            | +1       | +10 ft.       |
| 5th   | Purity of body, style strike (1/round)                                    | 1d8            | +1       | +10 ft.       |
| 6th   | Bonus feat, ki power                                                      | 1d8            | +1       | +20 ft.       |
| 7th   | Ki strike (cold iron/silver)                                              | 1d8            | +1       | +20 ft.       |
| 8th   | Ki power                                                                  | 1d10           | +2       | +20 ft.       |
| 9th   | Improved evasion, style strike                                            | 1d10           | +2       | +30 ft.       |
| 10th  | Bonus feat, ki power, ki strike (lawful)                                  | 1d10           | +2       | +30 ft.       |
| 11th  | Flurry of blows (bonus attack)                                            | 1d10           | +2       | +30 ft.       |
| 12th  | Ki power                                                                  | 2d6            | +3       | +40 ft.       |
| 13th  | Style strike, tongue of the sun and moon                                  | 2d6            | +3       | +40 ft.       |
| 14th  | Bonus feat, ki power                                                      | 2d6            | +3       | +40 ft.       |
| 15th  | Style strike (2/round)                                                    | 2d6            | +3       | +50 ft.       |
| 16th  | Ki power, ki strike (adamantine)                                          | 2d8            | +4       | +50 ft.       |
| 17th  | Style strike, timeless body                                               | 2d8            | +4       | +50 ft.       |
| 18th  | Bonus feat, ki power                                                      | 2d8            | +4       | +60 ft.       |
| 19th  | Flawless mind                                                             | 2d8            | +4       | +60 ft.       |
| 20th  | Ki power, perfect self                                                    | 2d10           | +5       | +60 ft.       |

###### Class Features

All of the following are class features of the monk.

**Weapon and Armor Proficiency**: Monks are proficient with the club, crossbow (light or heavy), dagger, handaxe, javelin, kama, nunchaku, quarterstaff, sai, short sword, shortspear, shuriken, siangham, sling, spear, and any weapon with the monk special weapon quality. ^monk-weapon-and-armor-proficiency

Monks are not proficient with any armor or shields.

When wearing armor, using a shield, or carrying a medium or heavy load, a monk loses his AC bonus, as well as his fast movement and flurry of blows abilities.

**AC Bonus (Ex)**: When unarmored and unencumbered, the monk adds his Wisdom bonus (if any) to his AC and CMD. In addition, a monk gains a +1 bonus to AC and CMD at 4th level. This bonus increases by 1 for every four monk levels thereafter, up to a maximum of +5 at 20th level. ^monk-ac-bonus

These bonuses to AC apply even against touch attacks or when the monk is [[rangoric-srd/rules/Special Abilities and Conditions#^flat-footed|flat-footed]]. He loses these bonuses when he is immobilized or [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]], when he wears any armor, when he carries a shield, or when he carries a medium or heavy load.

**Bonus Feat**: At 1st level, 2nd level, and every 4 levels thereafter, a monk can select a bonus feat. These feats must be taken from the following list: Catch Off-Guard, [[rangoric-srd/feats/Combat Reflexes|Combat Reflexes]], [[rangoric-srd/feats/Deflect Arrows|Deflect Arrows]], [[rangoric-srd/feats/Dodge|Dodge]], [[rangoric-srd/feats/Improved Grapple|Improved Grapple]], Scorpion Style, and Throw Anything. At 6th level, the following feats are added to the list: Gorgon's Fist, [[rangoric-srd/feats/Improved Bull Rush|Improved Bull Rush]], [[rangoric-srd/feats/Improved Disarm|Improved Disarm]], [[rangoric-srd/feats/Improved Feint|Improved Feint]], [[rangoric-srd/feats/Improved Trip|Improved Trip]], and [[rangoric-srd/feats/Mobility|Mobility]]. At 10th level, the following feats are added to the list: [[rangoric-srd/feats/Improved Critical|Improved Critical]], Medusa's Wrath, [[rangoric-srd/feats/Snatch Arrows|Snatch Arrows]], and [[rangoric-srd/feats/Spring Attack|Spring Attack]]. A monk need not have any of the prerequisites normally required for these feats to select them. ^monk-bonus-feat

**Flurry of Blows (Ex)**: At 1st level, a monk can make a flurry of blows as a full-attack action. When making a flurry of blows, the monk can make one additional attack at his highest base attack bonus. This additional attack stacks with the bonus attacks from _[[rangoric-srd/spells/Haste|haste]]_ and other similar effects. When using this ability, the monk can make these attacks with any combination of his unarmed strikes and weapons that have the monk special weapon quality. He takes no penalty for using multiple weapons when making a flurry of blows, but he does not gain any additional attacks beyond what's already granted by the flurry for doing so. (He can still gain additional attacks from a high base attack bonus, from this ability, and from _[[rangoric-srd/spells/Haste|haste]]_ and similar effects). ^monk-flurry-of-blows

At 11th level, a monk can make an additional attack at his highest base attack bonus whenever he makes a flurry of blows. This stacks with the first attack from this ability and additional attacks from _[[rangoric-srd/spells/Haste|haste]]_ and similar effects.

A monk applies his full Strength bonus to his damage rolls for all successful attacks made with flurry of blows, whether the attacks are made with an off-hand or with a weapon wielded in both hands. A monk may substitute disarm, sunder, and trip [[rangoric-srd/combat/Combat Maneuvers|combat maneuvers]] for unarmed attacks as part of a flurry of blows. A monk cannot use any weapon other than an unarmed strike or a special monk weapon as part of a flurry of blows. A monk with natural weapons cannot use such weapons as part of a flurry of blows, nor can he make natural attacks in addition to his flurry of blows attacks.

**Stunning Fist (Ex)**: At 1st level, the monk gains [[rangoric-srd/feats/Stunning Fist|Stunning Fist]] as a bonus feat, even if he does not meet the prerequisites. At 4th level, and every 4 levels thereafter, the monk gains the ability to apply a new condition to the target of his Stunning Fist. This condition replaces stunning the target for 1 round, and a miss against the target’s Fortitude still negates the effect. At 4th level, the monk can choose to make the target [[rangoric-srd/rules/Special Abilities and Conditions#^fatigued|fatigued]]. At 8th level, he can make the target [[rangoric-srd/rules/Special Abilities and Conditions#^sickened|sickened]] for 1 minute. At 12th level, he can make the target [[rangoric-srd/rules/Special Abilities and Conditions#^staggered|staggered]] for 1d6+1 rounds. At 16th level, he can permanently blind or deafen the target. At 20th level, he can paralyze the target for 1d6+1 rounds. The monk must choose which condition will apply before the attack roll is made. These effects do not stack with themselves (a creature fatigued by Stunning Fist cannot become exhausted if hit by Stunning Fist again), but additional hits do increase the duration. ^monk-stunning-fist

**Unarmed Strike (Ex)**: At 1st level, a monk gains [[rangoric-srd/feats/Improved Unarmed Strike|Improved Unarmed Strike]] as a bonus feat. A monk's attacks can be with fists, elbows, knees, and feet. This means that a monk can make unarmed strikes with his hands full. There is no such thing as an off-hand attack for a monk striking unarmed. A monk can apply his full Strength bonus on damage rolls for all his unarmed strikes. A monk's unarmed strikes deal lethal damage, although he can choose to deal nonlethal damage with no penalty on his attack roll. He can make this choice while grappling as well. ^monk-unarmed-strike

A monk's unarmed strike is treated as both a manufactured weapon and a natural weapon for the purpose of spells and effects that enhance or improve either manufactured weapons or natural weapons.

The damage dealt by a monk's unarmed strike is determined by the unarmed damage column on Table: The Monk. The damage listed is for Medium monks. The damage for Small or Large monks is listed on Table: Small or Large Monk Unarmed Damage.

**Table: Small or Large Monk Unarmed Damage**

| Level     | Damage (Small Monk) | Damage (Large Monk) |
| --------- | ------------------- | ------------------- |
| 1st–3rd   | 1d4                 | 1d8                 |
| 4th–7th   | 1d6                 | 2d6                 |
| 8th–11th  | 1d8                 | 2d8                 |
| 12th–15th | 1d10                | 3d6                 |
| 16th–19th | 2d6                 | 3d8                 |
| 20th      | 2d8                 | 4d8                 |

**Evasion (Ex)**: At 2nd level, a monk can avoid damage from many area-effect attacks. If an attack against a monk’s Reflex Defense that normally deals half damage on a miss misses him, he instead takes no damage. Evasion can be used only if a monk is wearing light armor or no armor. A [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] monk does not gain the benefit of evasion. ^monk-evasion

**Fast Movement (Ex)**: At 3rd level, a monk gains an enhancement bonus to his land speed, as shown on Table: The Monk. A monk in armor or carrying a medium or heavy load loses this extra speed. ^monk-fast-movement

**Ki Pool (Su)**: At 3rd level, a monk gains a [[rangoric-srd/rules/Ki Pool|pool of ki points]]. The number of points in a monk's ki pool is equal to 1/2 his monk level + his Wisdom modifier. As long as he has at least 1 point in his ki pool, he can make a ki strike. At 3rd level, ki strike allows his unarmed attacks to be treated as magic weapons for the purpose of overcoming damage reduction. At 7th level, his unarmed attacks are also treated as cold iron and silver for the purpose of overcoming damage reduction. At 10th level, his unarmed attacks are also treated as lawful weapons for the purpose of overcoming damage reduction. At 16th level, his unarmed attacks are treated as adamantine weapons for the purpose of overcoming damage reduction and bypassing hardness. ^monk-ki-pool

By spending 1 point from his ki pool as a swift action, a monk can make one additional unarmed strike at his highest attack bonus when making a flurry of blows attack. This bonus attack stacks with all bonus attacks gained from flurry of blows, as well as those from _[[rangoric-srd/spells/Haste|haste]]_ and similar effects. A monk gains additional powers that consume points from his ki pool as he gains levels.

**Ki Powers (Su)**: At 4th level and every 2 levels thereafter, a monk can select one ki power. These powers allow the monk to perform amazing feats of mystical power and acrobatic prowess by expending points from his ki pool. Once a ki power is selected, it cannot be changed. Some ki powers require the monk to be of a specific level or higher before they can be chosen. Unless otherwise noted, a monk cannot select an individual ki power more than once. The ki powers: [[rangoric-srd/class-options/ki-powers/Abundant Step (Ki Power)|abundant step]], [[rangoric-srd/class-options/ki-powers/Cobra Breath (Ki Power)|cobra breath]], [[rangoric-srd/class-options/ki-powers/Diamond Body (Ki Power)|diamond body]], [[rangoric-srd/class-options/ki-powers/Diamond Mind (Ki Power)|diamond mind]], [[rangoric-srd/class-options/ki-powers/Diamond Resilience (Ki Power)|diamond resilience]], [[rangoric-srd/class-options/ki-powers/Diamond Soul (Ki Power)|diamond soul]], [[rangoric-srd/class-options/ki-powers/Elemental Burst (Ki Power)|elemental burst]], [[rangoric-srd/class-options/ki-powers/Elemental Fury (Ki Power)|elemental fury]], [[rangoric-srd/class-options/ki-powers/Empty Body (Ki Power)|empty body]], [[rangoric-srd/class-options/ki-powers/Feather Balance (Ki Power)|feather balance]], [[rangoric-srd/class-options/ki-powers/Formless Mastery (Ki Power)|formless mastery]], [[rangoric-srd/class-options/ki-powers/Furious Defense (Ki Power)|furious defense]], [[rangoric-srd/class-options/ki-powers/High Jump (Ki Power)|high jump]], [[rangoric-srd/class-options/ki-powers/Insightful Wisdom (Ki Power)|insightful wisdom]], [[rangoric-srd/class-options/ki-powers/Ki Blocker (Ki Power)|ki blocker]], [[rangoric-srd/class-options/ki-powers/Ki Guardian (Ki Power)|ki guardian]], [[rangoric-srd/class-options/ki-powers/Ki Hurricane (Ki Power)|ki hurricane]], [[rangoric-srd/class-options/ki-powers/Ki Metabolism (Ki Power)|ki metabolism]], [[rangoric-srd/class-options/ki-powers/Ki Mount (Ki Power)|ki mount]], [[rangoric-srd/class-options/ki-powers/Ki Range (Ki Power)|ki range]], [[rangoric-srd/class-options/ki-powers/Ki Visions (Ki Power)|ki visions]], [[rangoric-srd/class-options/ki-powers/Ki Volley (Ki Power)|ki volley]], [[rangoric-srd/class-options/ki-powers/Light Steps (Ki Power)|light steps]], [[rangoric-srd/class-options/ki-powers/One Touch (Ki Power)|one touch]], [[rangoric-srd/class-options/ki-powers/Quivering Palm (Ki Power)|quivering palm]], [[rangoric-srd/class-options/ki-powers/Slow Fall (Ki Power)|slow fall]], [[rangoric-srd/class-options/ki-powers/Sudden Speed (Ki Power)|sudden speed]], [[rangoric-srd/class-options/ki-powers/Water Sprint (Ki Power)|water sprint]], [[rangoric-srd/class-options/ki-powers/Wholeness of Body (Ki Power)|wholeness of body]], [[rangoric-srd/class-options/ki-powers/Wind Jump (Ki Power)|wind jump]] (see [[rangoric-srd/class-options/ki-powers/Ki Powers|Ki Powers]]). ^monk-ki-powers

**Still Mind (Ex)**: At 4th level, a monk gains a +2 bonus on defenses against enchantment spells and effects. ^monk-still-mind

**Purity of Body (Ex)**: At 5th level, a monk gains immunity to all diseases, including supernatural and magical diseases. ^monk-purity-of-body

**Style Strike (Ex)**: At 5th level, a monk can learn one type of style strike. Whenever he makes a flurry of blows, he can designate one of his unarmed strikes as a style strike. This attack is resolved as normal, but it has an additional effect depending on the type of strike chosen. At 9th level, and every 4 levels thereafter, a monk learns an additional style strike. He must choose which style strike to apply before the attack roll is made. At 15th level, he can designate up to two of his unarmed strikes each round as a style strike, and each one can be a different type. The monk can choose from any of the following strikes. The style strikes: [[rangoric-srd/class-options/style-strikes/Defensive Spin (Style Strike)|defensive spin]], [[rangoric-srd/class-options/style-strikes/Elbow Smash (Style Strike)|elbow smash]], [[rangoric-srd/class-options/style-strikes/Flying Kick (Style Strike)|flying kick]], [[rangoric-srd/class-options/style-strikes/Foot Stomp (Style Strike)|foot stomp]], [[rangoric-srd/class-options/style-strikes/Hammerblow (Style Strike)|hammerblow]], [[rangoric-srd/class-options/style-strikes/Head-Butt (Style Strike)|head-butt]], [[rangoric-srd/class-options/style-strikes/Knockback Kick (Style Strike)|knockback kick]], [[rangoric-srd/class-options/style-strikes/Leg Sweep (Style Strike)|leg sweep]], [[rangoric-srd/class-options/style-strikes/Shattering Punch (Style Strike)|shattering punch]], [[rangoric-srd/class-options/style-strikes/Spin Kick (Style Strike)|spin kick]] (see [[rangoric-srd/class-options/style-strikes/Style Strikes|Style Strikes]]). ^monk-style-strike

**Improved Evasion (Ex)**: At 9th level, a monk's evasion ability improves. He still takes no damage when an attack misses his Reflex Defense, but henceforth he takes only half damage when it hits. A [[rangoric-srd/rules/Special Abilities and Conditions#^helpless|helpless]] monk does not gain the benefit of improved evasion. ^monk-improved-evasion

**Tongue of the Sun and Moon (Ex)**: At 13th level, a monk can understand and speak with any living creature, as if under a permanent _[[rangoric-srd/spells/Tongues|tongues]]_ effect. ^monk-tongue-of-the-sun-and-moon

**Timeless Body (Ex)**: At 17th level, a monk no longer takes penalties to his ability scores for aging and cannot be magically aged. Any such penalties that he has already taken, however, remain in place. Age bonuses still accrue, and the monk still dies of old age when his time is up. ^monk-timeless-body

**Flawless Mind**: At 19th level, a monk gains total control over his mental faculties. Whenever an effect attacks his Will Defense, the attacker [[rangoric-srd/rules/Basics#Fortune and Misfortune|rolls twice and takes the worse result]]. If a spell or effect that has a duration longer than 1 hour hits his Will Defense, it attacks him again at the end of each hour, and ends on a miss. ^monk-flawless-mind

**Perfect Self**: At 20th level, a monk becomes a magical creature. He is forevermore treated as an outsider rather than a humanoid (or whatever his original creature type was) for the purpose of spells and magical effects. Additionally, the monk gains damage reduction 10/chaotic, which allows him to ignore the first 10 points of damage from any attack made by a nonchaotic weapon or by any natural attack made by a creature that doesn’t have similar damage reduction. Unlike other outsiders, the monk can still be brought back from the dead as if he were a member of his previous creature type. Finally, the monk gains the ability to enter a state of perfect calm. During this time, the monk can take no actions, but he does regain ki at the rate of 1 point per 10 minutes spent at calm. He cannot use this ability to gain an amount of ki in excess of his maximum. ^monk-perfect-self

**Archetypes**: A monk can take one or more [[rangoric-srd/class-options/archetypes/Archetypes|archetypes]], which replace some of the class features above with others. The monk’s archetypes, with what each replaces: ^monk-archetypes

![[rangoric-srd/class-options/archetypes/Archetypes Index.base#Monk]]

Where an archetype replaces maneuver training or a feature the monk gains as a ki power (abundant step, diamond body, diamond soul, empty body, high jump, quivering palm, slow fall or wholeness of body), it replaces one ki power instead: for each such feature, the monk gives up the first ki power he would gain at or after that feature’s level that another replaced feature hasn’t already taken. Where it replaces still mind, ki pool or tongue of the sun and moon, it replaces that feature at the level given above. ^monk-archetypes-ki-powers

**Class Bonuses**: Members of some ancestries gain a [[rangoric-srd/ancestries/PC Ancestries#^class-bonuses|class bonus]] for each level they have in this class. The monk’s class bonuses, by ancestry: ^monk-class-bonuses

![[rangoric-srd/ancestries/class-bonuses/Class Bonuses.base#Monk]]

###### Ex-Monks

A monk who becomes nonlawful cannot gain new levels as a monk but retains all monk abilities.
