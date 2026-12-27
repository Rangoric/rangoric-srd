---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [flavor]
cards:
  - id: query-skill-performance-trained
    name: "Performance Trained"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-performance-class-bonus
    name: "Performance Class Skill Bonus"
    tags: [query]
    params: [skill]
    steps:
      - add-query: query-skill-performance-trained
        query-params:
          skill: $skill
      - multiply: 3
  - id: query-skill-performance-ability
    name: "Performance Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-performance
    name: "Performance"
    tags: [query]
    params: [skill]
    steps:
      - add-value: $skill
        best-of: [competence, flavor-class-skill, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-value: Performance
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-performance-ability
      - add-query: query-skill-performance-class-bonus
        query-params:
          skill: $skill
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: query-skill-performance-subjects
    name: "Performance Subjects"
    tags: [query]
    find:
      - cards-by-tags: skill-subject/performance
  - id: query-performance-ranks-at-least # 1 with at least `ranks` ranks in any one Performance category
    name: "Performance Ranks at Least"
    tags: [query]
    params: [ranks]
    steps:
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (act)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (comedy)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (dance)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (keyboard instruments)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (oratory)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (percussion instruments)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (string instruments)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (wind instruments)
          ranks: $ranks
      - add-query: query-skill-ranks-at-least
        query-params:
          skill: Performance (sing)
          ranks: $ranks
      - at-most: 1
  - id: class-skill-performance
    name: "Class Skill: Performance"
    tags: [flavor-class-skill]
    effects:
      - on: Performance (act)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (comedy)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (dance)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (keyboard instruments)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (oratory)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (percussion instruments)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (string instruments)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (wind instruments)
        type: flavor-class-skill
        magnitude: 2
      - on: Performance (sing)
        type: flavor-class-skill
        magnitude: 2
  - id: performance-act-rank
    name: "Performance (act) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-act-rank
        minimum: 1
    on: Performance (act)
    type: ranks
    magnitude: 1
  - id: performance-comedy-rank
    name: "Performance (comedy) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-comedy-rank
        minimum: 1
    on: Performance (comedy)
    type: ranks
    magnitude: 1
  - id: performance-dance-rank
    name: "Performance (dance) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-dance-rank
        minimum: 1
    on: Performance (dance)
    type: ranks
    magnitude: 1
  - id: performance-keyboard-instruments-rank
    name: "Performance (keyboard instruments) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-keyboard-instruments-rank
        minimum: 1
    on: Performance (keyboard instruments)
    type: ranks
    magnitude: 1
  - id: performance-oratory-rank
    name: "Performance (oratory) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-oratory-rank
        minimum: 1
    on: Performance (oratory)
    type: ranks
    magnitude: 1
  - id: performance-percussion-instruments-rank
    name: "Performance (percussion instruments) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-percussion-instruments-rank
        minimum: 1
    on: Performance (percussion instruments)
    type: ranks
    magnitude: 1
  - id: performance-string-instruments-rank
    name: "Performance (string instruments) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-string-instruments-rank
        minimum: 1
    on: Performance (string instruments)
    type: ranks
    magnitude: 1
  - id: performance-wind-instruments-rank
    name: "Performance (wind instruments) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-wind-instruments-rank
        minimum: 1
    on: Performance (wind instruments)
    type: ranks
    magnitude: 1
  - id: performance-sing-rank
    name: "Performance (sing) Rank"
    tags: [skill-rank, flavor, skill-subject/performance, trait-skill/mentored]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: performance-sing-rank
        minimum: 1
    on: Performance (sing)
    type: ranks
    magnitude: 1
---

# Performance

Performance covers entertaining an audience. It was Perform.

Like Background and Knowledge, Performance is actually a number of separate skills. You could have several Performance skills, each with its own ranks, each purchased as a separate skill.

Each of the nine categories of the Performance skill includes a variety of methods, instruments, or techniques, a small list of which is provided for each category below.

- Act (comedy, drama, mime)
- Comedy (buffoonery, limericks, joke-telling)
- Dance (ballet, waltz, jig)
- Keyboard instruments (harpsichord, piano, pipe organ)
- Oratory (epic, ode, storytelling)
- Percussion instruments (bells, chimes, drums, gong)
- String instruments (fiddle, harp, lute, mandolin)
- Wind instruments (flute, pan pipes, recorder, shawm, trumpet)
- Sing (ballad, chant, melody)

**Check**: You can impress audiences with your talent and skill.

| Performance DC | Performance                                                                                                                                                                |
| -------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 10             | Routine performance. Trying to earn money by playing in public is essentially begging. You can earn 1d10 cp/day.                                                           |
| 15             | Enjoyable performance. In a prosperous city, you can earn 1d10 sp/day.                                                                                                     |
| 20             | Great performance. In a prosperous city, you can earn 3d10 sp/day. In time, you may be invited to join a professional troupe and may develop a regional reputation.        |
| 25             | Memorable performance. In a prosperous city, you can earn 1d6 gp/day. In time, you may come to the attention of noble patrons and develop a national reputation.           |
| 30             | Extraordinary performance. In a prosperous city, you can earn 3d6 gp/day. In time, you may draw attention from distant potential patrons, or even from extraplanar beings. |

A [[rangoric-srd/equipment/gear/Musical Instrument, Masterwork|masterwork musical instrument]] helps with Performance checks that involve its use.

**Action**: Varies. Trying to earn money by playing in public requires anywhere from an evening’s work to a full day’s performance. The bard’s special Perform-based abilities are described in that class’s description.

**Try Again**: Yes. Retries are allowed, but they don’t negate previous failures, and an audience that has been unimpressed in the past is likely to be prejudiced against future performances. (Increase the DC by 2 for each previous failure.)

**Special**: A bard uses Performance for his [[rangoric-srd/classes/Bard#^bardic-music|bardic performance]] and [[rangoric-srd/classes/Bard#^bard-versatile-performance|versatile performance]]; see the bard.

In addition to using the Performance skill, you can entertain people with sleight of hand, tumbling, tightrope walking, and spells (especially illusions).

## Advanced Uses

The character can sway an audience’s attitude with his or her performance, up to making them fanatic: use the attitudes and DCs in the [[rangoric-srd/skills/Persuasion|Persuasion]] tables, which include the fanatic attitude and what it does.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: Whenever you attempt a Deception, Persuasion, Animal Handling, or Intimidation check, you can attempt a DC 20 Performance check to gain a +2 circumstance bonus on the check.

**10 Ranks**: Whenever you cast a spell with the emotion or language-dependent [[rangoric-srd/spells/Magic Overview#^descriptors|descriptor]], you can attempt a DC 25 Performance check to increase the attack bonus by 1.

**15 Ranks**: Whenever you cast a spell with the emotion or language-dependent [[rangoric-srd/spells/Magic Overview#^descriptors|descriptor]], you can attempt a DC 30 Performance check to increase your caster level by 1. You must choose whether to use this ability or the ability unlocked at 10 ranks when casting the spell.

**20 Ranks**: Choose one of the following skills: Deception, Persuasion, or Intimidation. When you attempt a skill check with that skill, you can also attempt a Performance check and use the better result to determine the success of that skill check.
