---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: imitation-rank
    name: "Imitation Rank"
    tags: [skill-rank]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: imitation-rank
        minimum: 1
    on: Imitation
    type: ranks
    magnitude: 1
  - id: query-skill-imitation-trained
    name: "Imitation Trained"
    tags: [query]
    steps:
      - add-value: Imitation
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-imitation-class-bonus
    name: "Imitation Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-imitation-trained
      - multiply-value: Imitation
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-imitation-ability
    name: "Imitation Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-imitation
    name: "Imitation"
    tags: [query]
    steps:
      - add-value: Imitation
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-imitation-ability
      - add-query: query-skill-imitation-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-imitation
    name: "Class Skill: Imitation"
    short-name: "Imitation"
    tags: [class-skill]
    on: Imitation
    type: class-skill
    magnitude: 1
---

# Imitation

Imitation is making a convincing fake: a disguise, a forged document or seal. It joins Disguise (which was Cha) and Forgery. Acting the part is Deception.

## Disguise

**Check**: Your Imitation check result determines how good the disguise is, and it is [[rangoric-srd/skills/Skills Overview#Opposed Checks|opposed]] by others’ [[rangoric-srd/skills/Perception|Perception]]. If you don’t draw any attention to yourself, others do not get to oppose it. People who are suspicious of you (such as a guard who is watching commoners walking through a city gate) always do.

You get only one Imitation check per use of the skill, even if several people oppose it with their Perception. Your Imitation check is always the one rolled: those who oppose it don’t roll, even when they study you or are suspicious. The Imitation check is made secretly, so that you can’t be sure how good the result is.

The effectiveness of your disguise depends in part on how much you’re attempting to change your appearance.

| Imitation                                  | Imitation Check Modifier |
| ------------------------------------------ | ------------------------ |
| Minor details only                         | +5                       |
| Disguised as different gender (1)          | –2                       |
| Disguised as different ancestry (1)        | –2                       |
| Disguised as different age category (1)    | –2 (2)                   |
| Change height and/or weight 11% to 25% (3) | –25                      |
| Change height and/or weight 26% to 50% (3) | –50                      |

1 _These modifiers are cumulative; use any that apply._

2 _Per step of difference between your actual age category and your disguised age category.  
The steps are: young (younger than adulthood), adulthood, middle age, old, and venerable._

3 _Can be negated by any effect that can duplicate a height and/or weight change of this degree._

If you are impersonating a particular individual, those who know what that person looks like get a bonus on their Perception checks according to the table below. Furthermore, they are automatically considered to be suspicious of you, so opposed checks are always called for.

| Familiarity           | Viewer’s Perception Check Bonus |
| --------------------- | ------------------------------- |
| Recognizes on sight   | +4                              |
| Friends or associates | +6                              |
| Close friends         | +8                              |
| Intimate              | +10                             |

Usually, an individual opposes your disguise immediately upon meeting you and again each hour thereafter, with a new Imitation check each time. If you casually meet many different creatures, each for a short time, check once per day or hour, using an average Perception modifier for the group.

**Action**: Creating a disguise requires 1d3×10 minutes of work.

**Try Again**: Yes. You may try to redo a failed disguise, but once others know that a disguise was attempted, they’ll be more suspicious.

**Special**: Magic that alters your form, such as alter self, disguise self, polymorph, or shapechange, grants you a +10 bonus on Imitation checks (see the individual spell descriptions). You must succeed on an Imitation check with a +10 bonus to duplicate the appearance of a specific individual using the veil spell. Divination magic that allows people to see through illusions (such as true seeing) does not penetrate a mundane disguise, but it can negate the magical component of a magically enhanced one.

You must make an Imitation check when you cast a simulacrum spell to determine how good the likeness is.

## Forgery

**Check**: Imitation requires writing materials appropriate to the document being forged, enough light or sufficient visual acuity to see the details of what you’re writing, wax for seals (if appropriate), and some time. To forge a document on which the handwriting is not specific to a person (military orders, a government decree, a business ledger, or the like), you need only to have seen a similar document before, and you gain a +8 bonus on your check. To forge a signature, you need an autograph of that person to copy, and you gain a +4 bonus on the check. To forge a longer document written in the hand of some particular person, a large sample of that person’s handwriting is needed.

The Imitation check is made secretly, so that you’re not sure how good your forgery is. As with a disguise, you don’t even need to make a check until someone examines the work, and your Imitation check is always the one rolled. Your Imitation check is [[rangoric-srd/skills/Skills Overview#Opposed Checks|opposed]] by the [[rangoric-srd/skills/Investigation|Investigation]] of the person who examines the document to check its authenticity. The examiner gains modifiers on his or her Investigation if any of the conditions on the table below exist.

| Condition                                            | Reader’s Investigation Modifier |
| ---------------------------------------------------- | ------------------------------- |
| Type of document unknown to reader                   | –2                              |
| Type of document somewhat known to reader            | +0                              |
| Type of document well known to reader                | +2                              |
| Handwriting not known to reader                      | –2                              |
| Handwriting somewhat known to reader                 | +0                              |
| Handwriting intimately known to reader               | +2                              |
| Reader only casually reviews the document            | –2                              |
| Document forged without a sample (see Advanced Uses) | +50                             |

A document that contradicts procedure, orders, or previous knowledge, or one that requires sacrifice on the part of the person checking the document can increase that character’s suspicion (and thus create favorable circumstances for the checker’s opposing Investigation).

**Action**: Forging a very short and simple document takes about 1 minute. A longer or more complex document takes 1d4 minutes per page.

**Try Again**: Usually, no. A retry is never possible after a particular reader detects a particular forgery. But the document created by the forger might still fool someone else. The result of an Imitation check for a particular document must be used for every instance of a different reader examining the document. No reader can oppose a particular forgery more than once; if that one opposed check goes in favor of the forger, then the reader can’t try again, even if he’s suspicious about the document.

**Restriction**: Imitation is language-dependent; thus, to forge documents and detect forgeries, you must be able to read and write the language in question. A barbarian can’t learn the Imitation skill unless he has learned to read and write.

### Advanced Uses

The character can forge handwriting he or she haven’t even seen.

_Forge Document without Sample_: The character can forge a document without having seen a similar document or having a sample of the handwriting to be copied.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: You can create a disguise in 1d3 minutes.

**10 Ranks**: You can create a disguise in 1d3 rounds. If you take the full normal amount of time to create your disguise, you take no penalty for disguising your gender, ancestry, or age category.

**15 Ranks**: You can create a disguise as a full action.

**20 Ranks**: You can create a disguise as a standard action, or as a full action combined with a Deception check to create a diversion to hide.
