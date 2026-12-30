---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-12-04
cards:
  # 0 is never a total to reach, so check for it before comparing the character's points with the answer.
  # Two others say which 0 it is: at 0 query-character-level, the character has no level yet (1st level takes no
  # points), whatever his ECL, since a level adjustment counts before any level is taken; at 20 or more
  # query-effective-character-level, the table gives no next level.
  - id: query-next-level-experience # Table: Experience: the total the character's next level takes, by ECL (monsters/Monsters as Ancestries)
    name: "Next Level Experience"
    tags: [query]
    steps: # what each level takes, added up to the one the character is on
      - add-query: query-next-level-experience-row # 2nd level at 1,000
        query-params:
          past: 0
          adds: 1000
      - add-query: query-next-level-experience-row # 3rd level at 3,500
        query-params:
          past: 1
          adds: 2500
      - add-query: query-next-level-experience-row # 4th level at 7,500
        query-params:
          past: 2
          adds: 4000
      - add-query: query-next-level-experience-row # 5th level at 13,000
        query-params:
          past: 3
          adds: 5500
      - add-query: query-next-level-experience-row # 6th level at 20,000
        query-params:
          past: 4
          adds: 7000
      - add-query: query-next-level-experience-row # 7th level at 28,000
        query-params:
          past: 5
          adds: 8000
      - add-query: query-next-level-experience-row # 8th level at 38,000
        query-params:
          past: 6
          adds: 10000
      - add-query: query-next-level-experience-row # 9th level at 49,000
        query-params:
          past: 7
          adds: 11000
      - add-query: query-next-level-experience-row # 10th level at 62,000
        query-params:
          past: 8
          adds: 13000
      - add-query: query-next-level-experience-row # 11th level at 76,000
        query-params:
          past: 9
          adds: 14000
      - add-query: query-next-level-experience-row # 12th level at 91,000
        query-params:
          past: 10
          adds: 15000
      - add-query: query-next-level-experience-row # 13th level at 108,000
        query-params:
          past: 11
          adds: 17000
      - add-query: query-next-level-experience-row # 14th level at 126,000
        query-params:
          past: 12
          adds: 18000
      - add-query: query-next-level-experience-row # 15th level at 146,000
        query-params:
          past: 13
          adds: 20000
      - add-query: query-next-level-experience-row # 16th level at 167,000
        query-params:
          past: 14
          adds: 21000
      - add-query: query-next-level-experience-row # 17th level at 189,000
        query-params:
          past: 15
          adds: 22000
      - add-query: query-next-level-experience-row # 18th level at 213,000
        query-params:
          past: 16
          adds: 24000
      - add-query: query-next-level-experience-row # 19th level at 238,000
        query-params:
          past: 17
          adds: 25000
      - add-query: query-next-level-experience-row # 20th level at 265,000
        query-params:
          past: 18
          adds: 27000
      - add-query: query-next-level-experience-row # past the table, from ECL 20: back to 0
        query-params:
          past: 19
          adds: -265000
  - id: query-next-level-experience-row # adds when the character's ECL is more than past, else 0
    name: "Next Level Experience Row"
    tags: [query]
    params: [past, adds]
    steps:
      - add-query: query-effective-character-level
      - subtract: $past
      - at-least: 0
      - at-most: 1
      - multiply: $adds
---

# Experience

As player characters overcome challenges, they gain experience points. As these points accumulate, PCs advance in level and power.

Rangoric has one experience table for every kind of game, and two ways to award experience: Tabletop and CRPG. An encounter at the table takes far longer to play than one in a computer game, so a tabletop encounter is worth more and a level takes fewer of them. A computer game's encounters take a fraction of the time, so a level can take more of them. Both start fast and get slower as levels rise. At the table, the number of encounters a level takes stops growing at 14, from 4th level on, so high levels don't turn into a long string of fights. In a computer game, combat at 1st level is quickly lethal, so 1st level passes in a few encounters, and from 6th level on a level takes about 20. A character behind the rest of the party gains more from the same encounters, so characters who fall behind catch up to their allies.

## Advancing a Level

A character advances in level as soon as he earns enough experience points to do so—typically, this occurs at the end of a game session, when your GM hands out that session's experience point awards. Characters advance in level according to Table: Experience.

**Table: Experience**

| Character Level | Experience Point Total |
| --------------- | ---------------------- |
| 1st             | —                      |
| 2nd             | 1,000                  |
| 3rd             | 3,500                  |
| 4th             | 7,500                  |
| 5th             | 13,000                 |
| 6th             | 20,000                 |
| 7th             | 28,000                 |
| 8th             | 38,000                 |
| 9th             | 49,000                 |
| 10th            | 62,000                 |
| 11th            | 76,000                 |
| 12th            | 91,000                 |
| 13th            | 108,000                |
| 14th            | 126,000                |
| 15th            | 146,000                |
| 16th            | 167,000                |
| 17th            | 189,000                |
| 18th            | 213,000                |
| 19th            | 238,000                |
| 20th            | 265,000                |

## Awarding Experience

Characters advance in level by defeating monsters, overcoming challenges, and completing adventures—in so doing, they earn experience points (XP for short). Although you can award experience points as soon as a challenge is overcome, this can quickly disrupt the flow of game play. It's easier to simply award experience points at the end of a game session—that way, if a character earns enough XP to gain a level, he won't disrupt the game while he levels up his character. He can instead take the time between game sessions to do that.

Keep a list of the CRs of all the monsters, traps, obstacles, and roleplaying encounters the PCs overcome. At the end of each session, award XP to each PC that participated. You should never bother awarding XP for challenges that have a CR of 10 or more lower than the average level of the party. Pure roleplaying encounters generally have a CR equal to the average level of the party (although particularly easy or difficult roleplaying encounters might be one higher or lower).

**Tabletop XP**: Each monster, trap, and obstacle is worth 400 XP for each point of its CR (CR 1 is worth 400 XP, CR 5 is worth 2,000 XP, CR 10 is worth 4,000 XP). For each character, multiply that value by 1.25 for each level its CR is higher than the character's level, or divide it by 1.25 for each level its CR is lower. Add up a character's values for every CR on the list and then divide this total by the number of characters—the character earns an amount of XP equal to this number. In a party of four characters of the same level, a challenge of their level gives each of them 100 XP per character level. A CR 5 challenge gives each of four characters 500 XP if they are 5th level, 500 × 1.25 × 1.25 × 1.25 × 1.25 (about 1,220 XP) if they are 1st level, and 500 ÷ 1.25 ÷ 1.25 (320 XP) if they are 7th level.

**CRPG XP**: In a computer game, each character earns a percentage of its Tabletop XP, by the character's level, on Table: CRPG Experience.

**Table: CRPG Experience**

| Character Level | Percentage of Tabletop XP |
| --------------- | ------------------------- |
| 1st             | 170%                      |
| 2nd             | 150%                      |
| 3rd             | 130%                      |
| 4th             | 110%                      |
| 5th             | 90%                       |
| 6th and higher  | 70%                       |

^crpg-experience

**Story Awards**: Feel free to award Story Awards when players conclude a major storyline or make an important accomplishment. These awards should be worth double the amount of experience points for a CR equal to the average level of the party. Particularly long or difficult story arcs might award even more, at your discretion as GM.
