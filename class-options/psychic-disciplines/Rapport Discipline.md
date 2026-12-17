---
srd-type: "class-option"
section: "Class Options"
option-type: "psychic-discipline"
class: ["Psychic"]
phrenic-pool-ability: "Charisma"
tags: [option-type/psychic-discipline]
status: draft
pi-review: 2026-11-17
cards:
  - id: rapport-discipline
    name: "Rapport Discipline"
    tags: [option-type/psychic-discipline]
    decks:
      - id: rapport-discipline-powers
        name: "Discipline Powers"
        cards: [rapport-discipline-emotional-bond, rapport-discipline-emotional-push]
      - id: rapport-discipline-power-share-memory
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/share-memory
            value: query-psychic-discipline-power-5
      - id: rapport-discipline-power-team-player
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/team-player
            value: query-psychic-discipline-power-5
      - id: rapport-discipline-power-shared-skill
        name: "Discipline Power"
        capacity:
          - tag: psychic-discipline-power/shared-skill
            value: query-psychic-discipline-power-13
  - id: rapport-discipline-emotional-bond
    name: "Emotional Bond"
    tags: [psychic-discipline-power]
  - id: rapport-discipline-emotional-push
    name: "Emotional Push"
    tags: [psychic-discipline-power]
  - id: rapport-discipline-share-memory
    name: "Share Memory"
    tags: [psychic-discipline-power, psychic-discipline-power/share-memory]
  - id: rapport-discipline-team-player
    name: "Team Player"
    tags: [psychic-discipline-power, psychic-discipline-power/team-player]
    decks:
      - id: rapport-discipline-team-player-feat-5
        name: "Teamwork Feat"
        capacity:
          - tag: teamwork
            value: 1
      - id: rapport-discipline-team-player-feat-13
        name: "Teamwork Feat"
        capacity:
          - tag: teamwork
            value: query-psychic-discipline-power-13
  - id: rapport-discipline-shared-skill
    name: "Shared Skill"
    tags: [psychic-discipline-power, psychic-discipline-power/shared-skill]
---

# Rapport Discipline

_A [[rangoric-srd/classes/Psychic (Class)#^psychic-discipline|psychic discipline]]._

Forging a close bond with other people brings out the best in you, making it easier for you to link your mind with theirs. Through bonding your psyche with another person, you’re able to fill in your own mental gaps and develop new psychic powers.

**Phrenic Pool Ability**: Charisma.

**Bonus Spells**: _[[rangoric-srd/spells/Charm Person|charm person]]_ (1st), _[[rangoric-srd/spells/Enthrall|enthrall]]_ (4th), _[[rangoric-srd/spells/Coordinated Effort|coordinated effort]]_ (6th), _[[rangoric-srd/spells/Geas, Lesser|lesser geas]]_ (8th), _[[rangoric-srd/spells/Telepathy|telepathy]]_ (10th), _[[rangoric-srd/spells/Battlemind Link|battlemind link]]_ (12th), _[[rangoric-srd/spells/Hold Person, Mass|mass hold person]]_ (14th), _[[rangoric-srd/spells/Charm Monster, Mass|mass charm monster]]_ (16th), _[[rangoric-srd/spells/Overwhelming Presence|overwhelming presence]]_ (18th).

## Discipline Powers

Your powers meld several minds together, or allow you to more easily influence others.

**Emotional Bond (Su)**: You can create an empathic link between yourself and your allies, allowing you to monitor their emotional states. Setting up the link requires 10 minutes of uninterrupted concentration from you and all subjects, who must remain within 10 feet of you. You can link with a number of allies equal to your Charisma modifier. This bond lasts until the next time you regain your spells, or until you go unconscious or voluntarily end the bond as a free action. If the bond ends, you can establish a new bond at will with another 10 minutes of mutual concentration. This link allows you to monitor emotions, detecting when allies become angry, surprised, confused, fearful, or the like, but doesn’t allow them to communicate specific details. You can also easily tell whether a subject is unconscious. If a subject dies or moves to a different plane than you, your bond with that creature is severed. The distance between you and the subjects doesn’t affect the bond as long as you’re on the same plane of existence. At 4th level, the bond also gives you the benefits of the _[[rangoric-srd/spells/Status|status]]_ spell with all subjects of the emotional bond.

**Emotional Push (Su)**: You can draw upon the intense power of your own emotions in desperate situations, and your allies can call upon you through your emotional link to protect themselves. When an effect attacks a defense of you or a subject of your emotional bond, the creature attacked can gain a bonus equal to your Charisma bonus to that defense as an immediate action. This ability can be used once per day, plus one additional time per day for every 4 psychic levels you possess. Allies using this ability don’t need your permission, since the emotional connection is so direct, though you know when one of the uses has been expended. If the attack misses the ally, you regain 1 point in your phrenic pool.

**Share Memory (Sp)**: At 5th level, you can use _[[rangoric-srd/spells/Share Memory|share memory]]_ at will, but only with a willing target.

**Team Player (Ex)**: At 5th level and 13th level, you gain a bonus [[rangoric-srd/feats/Feats Overview#Teamwork Feats|teamwork feat]].

**Shared Skill (Ex)**: At 13th level, each time you set up an emotional bond, you can choose one Intelligence- or Charisma-based skill from the list of [[rangoric-srd/classes/Psychic (Class)#Class Skills|psychic’s class skills]]. Any subject of your bond can use your bonus instead of his own when attempting checks with that skill as long as the bond lasts.
