---
srd-type: "skill"
section: "Skills"
key-ability: "Cha"
status: draft
pi-review: 2026-10-22
tags: [core]
cards:
  - id: persuasion-rank
    name: "Persuasion Rank"
    tags: [skill-rank, trait-skill/divine-courtesan, trait-skill/friend-in-every-town, trait-skill/influence, trait-skill/well-informed, trait-skill/world-traveler]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: persuasion-rank
        minimum: 1
    on: Persuasion
    type: ranks
    magnitude: 1
  - id: query-skill-persuasion-trained
    name: "Persuasion Trained"
    tags: [query]
    steps:
      - add-value: Persuasion
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-persuasion-class-bonus
    name: "Persuasion Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-persuasion-trained
      - multiply-value: Persuasion
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-persuasion-ability
    name: "Persuasion Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-charisma-modifier
  - id: query-skill-persuasion
    name: "Persuasion"
    tags: [query]
    steps:
      - add-value: Persuasion
        best-of: [competence, enhancement, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-persuasion-ability
      - add-query: query-skill-persuasion-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-persuasion
    name: "Class Skill: Persuasion"
    short-name: "Persuasion"
    tags: [class-skill]
    on: Persuasion
    type: class-skill
    magnitude: 1
---

# Persuasion

Persuasion covers changing people's attitudes and finding things out by talking to them. It joins Diplomacy and Gather Information.

## Influencing Attitudes

**Check**: You can change the attitudes of others (nonplayer characters) with a successful Persuasion check; see the Influencing NPC Attitudes sidebar, below, for basic DCs. If your result is 5 or more below the DC to improve the creature’s attitude by one step, its attitude gets one step worse instead; this takes the place of the "Less than" entries in the table, except for a helpful creature. An attitude changed this way usually lasts 1d4 hours, though it can last much longer or shorter depending on the situation.

You can’t influence a creature that doesn’t understand you or has an Intelligence of 3 or less. Persuasion is generally ineffective in combat, and against creatures that intend to harm you or your allies in the immediate future.

In negotiations, participants roll opposed Persuasion checks, and the winner gains the advantage. Opposed checks also resolve situations when two advocates or diplomats plead opposite cases in a hearing before a third party.

**Action**: Changing others’ attitudes with Persuasion generally takes at least 1 full minute (10 consecutive full actions). In some situations, this time requirement may greatly increase. A rushed Persuasion check can be made as a full action, but you take a –10 penalty on the check.

**Try Again**: You can’t use Persuasion to influence a given creature’s attitude more than once in 24 hours. If a request is refused, more checks don’t change the answer, though other requests can be made.

### Influencing NPC Attitudes

Use the table below to determine the effectiveness of Persuasion checks (or Charisma checks) made to influence the attitude of a nonplayer character, or wild empathy checks made to influence the attitude of an animal or magical beast.

| Initial Attitude | New Attitude (DC to achieve): Hostile | New Attitude (DC to achieve): Unfriendly | New Attitude (DC to achieve): Indifferent | New Attitude (DC to achieve): Friendly | New Attitude (DC to achieve): Helpful | New Attitude (DC to achieve): Fanatic |
| ---------------- | ------------------------------------- | ---------------------------------------- | ----------------------------------------- | -------------------------------------- | ------------------------------------- | ------------------------------------- |
| Hostile          | Less than 20                          | 20                                       | 25                                        | 35                                     | 50                                    | 150                                   |
| Unfriendly       | Less than 5                           | 5                                        | 15                                        | 25                                     | 40                                    | 120                                   |
| Indifferent      | —                                     | Less than 1                              | 1                                         | 15                                     | 30                                    | 90                                    |
| Friendly         | —                                     | —                                        | Less than 1                               | 1                                      | 20                                    | 60                                    |
| Helpful          | —                                     | —                                        | —                                         | Less than 1                            | 1                                     | 50                                    |

| Attitude    | Means                       | Possible Actions                                                                      |
| ----------- | --------------------------- | ------------------------------------------------------------------------------------- |
| Hostile     | Will take risks to hurt you | Attack, interfere, berate, flee                                                       |
| Unfriendly  | Wishes you ill              | Mislead, gossip, avoid, watch suspiciously, insult                                    |
| Indifferent | Doesn’t much care           | Socially expected interaction                                                         |
| Friendly    | Wishes you well             | Chat, advise, offer limited help, advocate                                            |
| Helpful     | Will take risks to help you | Protect, back up, heal, aid                                                           |
| Fanatic     | Will give life to serve you | Fight to the death against overwhelming odds, throw self in front of onrushing dragon |

### Advanced Uses

The character can turn a person into a fanatic follower. The attitude tables above include it.

_Fanatic_: The attitude of fanatic is added to the tables above. In addition to the obvious effects, any NPC whose attitude is fanatic gains a +2 morale bonus to Strength and Constitution scores, a +1 morale bonus on Will Defense, and a -1 penalty to AC whenever fighting for the character or his or her cause. This attitude will remain for one day plus one day per point of the character’s Charisma bonus, at which point the NPC’s attitude will revert to its original attitude (or indifferent, if no attitude is specified).

Treat the fanatic attitude as a mind-affecting enchantment effect for purposes of immunity, defense bonuses, or being detected by the Sense Motive skill. Since it is nonmagical, it can’t be dispelled; however, any effect that suppresses or counters mind-affecting effects will affect it normally. A fanatic NPC’s attitude can’t be further adjusted by the use of skills.

## Gathering Information

**Check**: An evening’s time, a few gold pieces for buying drinks and making friends, and a DC 10 Persuasion check get you a general idea of a city’s major news items, assuming there are no obvious reasons why the information would be withheld. The higher your check result, the better the information.

If you want to find out about a specific rumor, or a specific item, or obtain a map, or do something else along those lines, the DC for the check is 15 to 25, or even higher.

**Action**: A typical Persuasion check takes 1d4+1 hours.

**Try Again**: Yes, but it takes time for each check. Furthermore, you may draw attention to yourself if you repeatedly pursue a certain type of information.

### Advanced Uses

The character can gather information without eliciting suspicion.

| Task            | Check Modifier |
| --------------- | -------------- |
| Avoid suspicion | -20            |

_Avoid Suspicion_: By accepting a -20 penalty on his or her Persuasion check, a character can avoid any suspicions that might otherwise be aroused by someone pursuing sensitive information.

## Unlocks

You gain these only through [[rangoric-srd/feats/Signature Skill|Signature Skill]] or a class feature such as the [[rangoric-srd/classes/Rogue#^rogue-edge|rogue’s edge]]; see [[rangoric-srd/skills/Skills Overview#^skill-unlocks|Skill Unlocks]].

**5 Ranks**: The time required to influence a creature's attitude or gather information is halved.

**10 Ranks**: You can attempt to adjust a creature's attitude in 1 round by taking a –10 penalty. If you take 1 minute to adjust a creature's attitude, add your Charisma bonus to the number of hours that attitude change persists.

**15 Ranks**: You can attempt to adjust a creature's attitude in 1 round with no penalty. If you take 1 minute to adjust a creature's attitude, the duration of the resulting change is measured in days, not hours. You can gather information in 10 minutes by taking a –5 penalty.

**20 Ranks**: You can attempt to adjust a creature's attitude in 1 round with no penalty. If you take 1 minute to adjust a creature's attitude, the duration of the resulting change is measured in weeks, not hours. You can gather information in 1d4 minutes with no penalty.

## Occult Unlocks

Occult skill unlocks need the ability to cast [[rangoric-srd/spells/Magic Overview#Psychic Magic|psychic spells]] or the [[rangoric-srd/feats/Psychic Sensitivity|Psychic Sensitivity]] feat; see [[rangoric-srd/skills/Skills Overview#^occult-unlocks|Occult Skill Unlocks]] for who can use them and how often.

### Hypnotism

You use the power of suggestion and subtle psychic influence to alter a subject’s mind and dredge up repressed memories.

**Items that help**: a [[rangoric-srd/equipment/gear/Hypnotist's Locket|hypnotist's locket]], a [[rangoric-srd/equipment/gear/Talking Board|talking board]] (recall memory on yourself).

**Check**: You can use hypnotism once per day. The DC of a Persuasion check to hypnotize is 10 + the subject’s Will Defense against mind-affecting enchantment (compulsion) effects. Every use of hypnotism is a mind-affecting enchantment (compulsion) effect.

_Implant Suggestion_: You can implant a suggested course of reasonable action in the mind of a willing creature, along with a defined trigger. You spend 1 minute inducing a trance-like state in the subject, then attempt a Persuasion check. If you succeed, you implant the course of action, as _[[rangoric-srd/spells/Suggestion|suggestion]]_ with a duration of 10 minutes plus 10 more minutes for every 1 by which your result exceeds the DC. If the subject stops being willing, the effect attacks its Will once each round (1/2 your character level + your Charisma modifier), and it shakes off the effect on a miss. You can try to implant a suggestion subtly in the mind of an unwilling creature whose [[rangoric-srd/skills/Persuasion#Influencing Attitudes|attitude]] is indifferent or better after 1 minute of continuous, calm interaction with it, but the DC is 10 higher.

_Recall Memory_: You can draw out forgotten memories from a willing subject. You spend 1 minute inducing a calming, trance-like state in the subject, then attempt a Persuasion check. If you succeed, the hypnotized creature can reroll any failed Intelligence or [[rangoric-srd/skills/Knowledge|Knowledge]] check to recall the forgotten information, with a +4 bonus. The information must be something the subject once knew or was exposed to.

**Action**: Hypnotism takes 1 minute of calm interaction.

**Try Again**: Yes. You can try to hypnotize the same creature more than once, but only once per day.
