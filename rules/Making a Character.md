---
srd-type: "rule"
section: "Rules"
status: draft
pi-review: 2026-12-04
cards:
  - id: query-starting-money
    name: "Starting Money"
    tags: [query]
    steps:
      - add: 20000 # 200 gp (Step 5), in copper pieces like every cost
  - id: query-ability-score-points # what a new character has to spend (Purchase): a Standard Fantasy campaign's
    name: "Ability Score Points"
    tags: [query]
    steps:
      - add: 15
  - id: query-ability-score-start # what every score starts at (Purchase)
    name: "Ability Score Start"
    tags: [query]
    steps:
      - add: 10
  - id: query-ability-score-lowest # the lowest score that can be bought (Purchase)
    name: "Lowest Bought Ability Score"
    tags: [query]
    steps:
      - add: 7
  - id: query-ability-score-highest # the highest score that can be bought (Purchase)
    name: "Highest Bought Ability Score"
    tags: [query]
    steps:
      - add: 18
  - id: query-ability-score-cost # Table: Ability Score Costs; check the lowest and highest first, since a score outside them still gets a number
    name: "Ability Score Cost"
    tags: [query]
    params: [score]
    steps:
      - add: $score
      - subtract: 10
      - add-query: query-ability-score-past
        query-params:
          score: $score
          past: 13
      - add-query: query-ability-score-past
        query-params:
          score: $score
          past: 15
      - add-query: query-ability-score-past
        query-params:
          score: $score
          past: 17
      - subtract-query: query-ability-score-short
        query-params:
          score: $score
  - id: query-ability-score-past # a point for each point the score is past `past`
    name: "Ability Score Past"
    tags: [query]
    params: [score, past]
    steps:
      - add: $score
      - subtract: $past
      - at-least: 0
  - id: query-ability-score-short # the point more that each point below 8 gives back
    name: "Ability Score Short"
    tags: [query]
    params: [score]
    steps:
      - add: 8
      - subtract: $score
      - at-least: 0
---

# Making a Character

From the sly rogue to the stalwart paladin, you can make the character you want to play. When generating a character, start with your character’s concept. Do you want a character who goes toe-to-toe with terrible monsters, matching sword and shield against claws and fangs? Or do you want a mystical seer who draws his powers from the great beyond to further his own ends? Nearly anything is possible.

Once you have a general concept worked out, use the following steps to bring your idea to life, recording the resulting information and statistics on your [[rangoric-srd/rules/Character Sheet|character sheet]].

**Step 1—Determine Ability Scores**: Start by generating your character’s [[rangoric-srd/rules/Ability Scores|ability scores]] (see [[#Generating Ability Scores]], below). These six scores determine your character’s most basic attributes and are used to decide a wide variety of details and statistics. Some class selections require you to have better than average scores for some of your abilities.

**Step 2—Pick Your Ancestry**: Next, pick your character’s [[rangoric-srd/ancestries/PC Ancestries|ancestry]], noting any modifiers to your ability scores and any other ancestry traits. Each ancestry lists the languages your character automatically knows, as well as a number of bonus languages. A character knows a number of additional bonus languages equal to his or her [[rangoric-srd/rules/Ability Scores#Intelligence (Int)|Intelligence modifier]].

**Step 3—Pick Your Class**: A character’s [[rangoric-srd/classes/PC Classes|class]] represents a profession, such as fighter or wizard. If this is a new character, he starts at 1st level in his chosen class. As he gains experience points (XP) for defeating monsters, he goes up in level, granting him new powers and abilities ([[rangoric-srd/rules/Experience|Experience]], [[rangoric-srd/classes/PC Classes#Character Advancement|Character Advancement]]).

**Step 4—Pick Skills and Select Feats**: Determine the number of skill ranks possessed by your character, based on his class and Intelligence modifier (and any other bonuses, such as the bonus received by humans). Then spend these ranks on [[rangoric-srd/skills/Skills Overview|skills]], but remember that you cannot have [[rangoric-srd/skills/Skills Overview#Skills Summary|more ranks than your level]] in any one skill (for a starting character, this is usually one). After skills, determine how many feats your character receives, based on his class and level, and select them from those presented in [[rangoric-srd/feats/Feats Overview|Feats]].

**Step 5—Buy Equipment**: Each new character begins the game with 200 gp that can be spent on a wide range of equipment and gear, from chainmail armor to leather backpacks. This gear helps your character survive while adventuring. Generally speaking, you cannot use this starting money to buy magic items without the consent of your GM. ^starting-gold

**Step 6—Finishing Details**: Finally, you need to determine all of a character’s details, including his starting hit points (hp), Armor Class (AC), defenses, initiative modifier, and attack values. All of these numbers are determined by the decisions made in previous steps. Aside from these, you need to decide on your character’s name, alignment, and physical appearance. It is best to jot down a few personality traits as well, to help you play the character during the game. Additional rules (like age and alignment) are described in [[rangoric-srd/rules/Alignment and Description|Alignment and Description]].

## Generating Ability Scores

There are a number of different methods used to generate ability scores. Each of these methods gives a different level of flexibility and randomness to character generation.

Ancestry modifiers (adjustments made to your ability scores due to your character’s ancestry) are applied after the scores are generated.

**Standard**: Roll 4d6, discard the lowest die result, and add the three remaining results together. Record this total and repeat the process until six numbers are generated. Assign these totals to your ability scores as you see fit. This method tends to create characters with above-average ability scores.

### Purchase

Each character receives a number of points to spend on increasing his basic attributes. In this method, all attributes start at a base of 10. A character can increase an individual score by spending some of his points. Likewise, he can gain more points to spend on other scores by decreasing one or more of his ability scores. No score can be reduced below 7 or raised above 18 using this method. See Table: Ability Score Costs for the costs of each score. After all the points are spent, apply any ancestry modifiers the character might have.

**Table: Ability Score Costs** ^table-ability-score-costs

| Score | Points |
| ----- | ------ |
| 7     | –4     |
| 8     | –2     |
| 9     | –1     |
| 10    | 0      |
| 11    | 1      |
| 12    | 2      |
| 13    | 3      |
| 14    | 5      |
| 15    | 7      |
| 16    | 10     |
| 17    | 13     |
| 18    | 17     |

The number of points you have to spend using the purchase method depends on the type of campaign you are playing. The standard value for a character is 15 points. See Table: Ability Score Points for a number of possible point values depending on the style of campaign. The purchase method emphasizes player choice and creates equally balanced characters.

**Table: Ability Score Points** ^table-ability-score-points

| Campaign Type    | Points |
| ---------------- | ------ |
| Low Fantasy      | 10     |
| Standard Fantasy | 15     |
| High Fantasy     | 20     |
| Epic Fantasy     | 25     |
