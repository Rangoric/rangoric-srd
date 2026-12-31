---
srd-type: "overview"
section: "Equipment"
status: draft
pi-review: scanned 2026-10-15
cards:
  - id: query-armor-check-penalty
    name: "Armor Check Penalty"
    tags: [query]
    steps:
      - add-query: query-body-armor-check-penalty
      - add-query: query-load-check-penalty-past-armor # the worse figure of the suit's and the load's
      - add-query: query-shield-check-penalty
  - id: query-body-armor-check-penalty
    name: "Body Armor Check Penalty"
    tags: [query]
    steps:
      - add-value: Armor Check Penalty
        sum-of: [armor, armor-reduction]
      - at-most: 0
  - id: query-shield-check-penalty
    name: "Shield Check Penalty"
    tags: [query]
    steps:
      - add-value: Armor Check Penalty
        sum-of: [shield, shield-reduction]
      - at-most: 0
  - id: query-armor-keeps-climb-jump-penalty # 0 in a suit with its own climb and jump penalty, else 1
    name: "Armor Keeps Climb and Jump Penalty"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: Armor Replaces Climb and Jump Penalty
        best-of: [base]
      - at-least: 0
  - id: query-armor-climb-jump-penalty # that suit's own penalty, after reductions; 0 in any other suit
    name: "Armor Climb and Jump Penalty"
    tags: [query]
    steps:
      - add-value: Climb and Jump Armor Check Penalty
        sum-of: [armor]
      - add-value: Armor Check Penalty
        sum-of: [armor-reduction]
      - at-most: 0
  - id: query-armor-keeps-swim-penalty # 0 in a suit with no swim penalty, else 1
    name: "Armor Keeps Swim Penalty"
    tags: [query]
    steps:
      - add: 1
      - subtract-value: Armor Replaces Swim Penalty
        best-of: [base]
      - at-least: 0
  - id: query-skill-armor-check-penalty # the penalty one skill takes
    name: "Skill Armor Check Penalty"
    tags: [query]
    params: [ignored] # the skill's "<Skill> Armor Check Penalty Ignored" value
    steps:
      - add-query: query-skill-body-armor-check-penalty
        query-params:
          ignored: $ignored
      - add-query: query-skill-load-check-penalty-past-armor # the load's, past the suit's part
        query-params:
          ignored: $ignored
      - add-query: query-shield-check-penalty # a shield's penalty always applies
  - id: query-skill-body-armor-check-penalty # the suit's part of one skill's penalty
    name: "Skill Body Armor Check Penalty"
    tags: [query]
    params: [ignored]
    steps:
      - add-query: query-body-armor-check-penalty
      - multiply-query: query-body-armor-check-penalty-applies
        query-params:
          ignored: $ignored
  - id: query-body-armor-check-penalty-applies # 1 while the worn armor is heavier than the skill ignores, else 0
    name: "Body Armor Check Penalty Applies"
    tags: [query]
    params: [ignored]
    steps:
      - count-cards-by-tags: light-armor # light 1, medium 2, heavy 3, as query-armor-nonproficient
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: heavy-armor
      - count-cards-by-tags: heavy-armor
      - count-cards-by-tags: heavy-armor
      - subtract-value: $ignored
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-armor-worn-cards # the suit worn, for what lands on it
    name: "Armor Worn"
    tags: [query]
    find:
      - cards-by-tags: armor
  - id: query-shields-wielded-cards # each shield wielded, for what lands on one
    name: "Shields Wielded"
    tags: [query]
    find:
      - cards-by-tags: shield
  - id: query-armor-nonproficient
    name: "Nonproficient with Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: light-armor
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: heavy-armor
      - count-cards-by-tags: heavy-armor
      - count-cards-by-tags: heavy-armor
      - subtract-value: Armor Proficiency
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-armor-proficient # asked about a suit: 1 when proficient with its category, else 0
    name: "Proficient with Armor"
    tags: [query]
    steps:
      - count-subject-tags: light-armor # light 1, medium 2, heavy 3, as query-armor-nonproficient
      - count-subject-tags: medium-armor
      - count-subject-tags: medium-armor
      - count-subject-tags: heavy-armor
      - count-subject-tags: heavy-armor
      - count-subject-tags: heavy-armor
      - subtract-value: Armor Proficiency
        best-of: [base]
      - at-least: 0
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-shield-nonproficient
    name: "Nonproficient with Shield"
    tags: [query]
    steps:
      - count-cards-by-tags: shield
      - at-most: 1
      - count-cards-by-tags: tower-shield
      - subtract-value: Shield Proficiency
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-armor-nonproficiency-penalty
    name: "Armor Nonproficiency Penalty"
    tags: [query]
    steps:
      - add-query: query-body-armor-check-penalty
      - multiply-query: query-armor-nonproficient
  - id: query-shield-nonproficiency-penalty
    name: "Shield Nonproficiency Penalty"
    tags: [query]
    steps:
      - add-query: query-shield-check-penalty
      - multiply-query: query-shield-nonproficient
  - id: query-nonproficiency-penalty
    name: "Nonproficiency Penalty"
    tags: [query]
    steps:
      - add-query: query-armor-nonproficiency-penalty
      - add-query: query-shield-nonproficiency-penalty
  - id: query-armor-slows
    name: "Slowed by Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: heavy-armor
      - count-cards-by-tags: heavy-armor
      - subtract-value: Normal Speed In Armor
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-armor-slows-twice
    name: "Slowed Twice by Armor"
    tags: [query]
    steps:
      - add-value: Armor Speed Reductions
        best-of: [base]
      - subtract: 1
      - at-least: 0
      - multiply-query: query-armor-slows
  - id: query-no-heavy-armor # a heavy load counts as heavy armor
    name: "Not in Heavy Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: heavy-armor
      - add-query: query-heavy-load
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-armor-limits-run
    name: "Run Limited by Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: heavy-armor
      - subtract-value: Full Run In Heavy Armor
        best-of: [base]
      - at-least: 0
      - at-most: 1
  - id: query-light-or-no-armor # a medium or heavy load counts as medium or heavy armor
    name: "In Light or No Armor"
    tags: [query]
    steps:
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: heavy-armor
      - add-query: query-medium-or-heavy-load
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-light-or-no-armor-worn # the suit worn only, for the feats that pick a suit
    name: "In Light or No Armor Worn"
    tags: [query]
    steps:
      - count-cards-by-tags: medium-armor
      - count-cards-by-tags: heavy-armor
      - at-most: 1
      - multiply: -1
      - add: 1
  - id: query-no-shield # 1 with no shield worn, else 0
    name: "No Shield"
    tags: [query]
    steps:
      - count-cards-by-tags: shield
      - at-most: 1
      - multiply: -1
      - add: 1
---

## Equipment

### Armor

##### Armor Qualities

To wear heavier armor effectively, a character can select the Armor Proficiency feats, but most classes are automatically proficient with the armors that work best for them.

Armor and shields can take damage from some types of attacks.

Here is the format for armor entries (given as column headings on Table: Armor and Shields, below).

**Cost**: The cost of the armor for Small or Medium humanoid creatures. See Armor for Unusual Creatures, below, for armor prices for other creatures.

**Armor/Shield Bonus**: Each armor grants an armor bonus to AC, while shields grant a shield bonus to AC. The armor bonus from a suit of armor doesn’t stack with other effects or items that grant an armor bonus. Similarly, the shield bonus from a shield doesn’t stack with other effects that grant a shield bonus.

**Maximum Dex Bonus**: This number is the maximum Dexterity bonus to AC that this type of armor allows. Heavier armors limit mobility, reducing the wearer’s ability to dodge blows. This restriction doesn’t affect any other Dexterity-related abilities.

Even if a character’s Dexterity bonus to AC drops to 0 because of armor, this situation does not count as losing a Dexterity bonus to AC.

Your character’s encumbrance (the amount of gear he or she carries) may also restrict the maximum Dexterity bonus that can be applied to his or her Armor Class.

_Shields_: Shields do not affect a character’s maximum Dexterity bonus.

**Armor Check Penalty**: Any armor heavier than leather hurts a character’s ability to use some skills. An armor check penalty number is the penalty that applies to Acrobatics, Athletics, Escape Artist, Sleight of Hand, and Stealth checks by a character wearing a certain kind of armor. Double the normal armor check penalty is applied to Athletics checks to swim. A character’s encumbrance (the amount of gear carried, including armor) may also apply an armor check penalty.

_Shields_: If a character is wearing armor and using a shield, both armor check penalties apply.

_Nonproficient with Armor Worn_: A character who wears armor and/or uses a shield with which he or she is not proficient takes the armor’s (and/or shield’s) armor check penalty on attack rolls and on all Strength-based and Dexterity-based ability and skill checks. The penalty for nonproficiency with armor stacks with the penalty for nonproficiency with shields.

_Sleeping in Armor_: A character who sleeps in medium or heavy armor is automatically fatigued the next day. He or she takes a –2 penalty on Strength and Dexterity and can’t charge or run. Sleeping in light armor does not cause fatigue.

**Arcane Spell Failure**: Armor interferes with the gestures that a spellcaster must make to cast an arcane spell that has a somatic component. Arcane spellcasters face the possibility of arcane spell failure if they’re wearing armor. Bards can wear light armor without incurring any arcane spell failure chance for their bard spells. ^arcane-spell-failure

_Casting an Arcane Spell in Armor_: A character who casts an arcane spell while wearing armor must usually make an arcane spell failure roll. The number in the Arcane Spell Failure Chance column on Table: Armor and Shields is the chance that the spell fails and is ruined. If the spell lacks a somatic component, however, it can be cast with no chance of arcane spell failure.

_Shields_: If a character is wearing armor and using a shield, add the two numbers together to get a single arcane spell failure chance.

**Speed**: Medium or heavy armor slows the wearer down. The number on Table: Armor and Shields is the character’s speed while wearing the armor. Humans, elves, half-elves, and half-orcs have an unencumbered speed of 30 feet. They use the first column. Dwarves, gnomes, and halflings have an unencumbered speed of 20 feet. They use the second column. Remember, however, that a dwarf’s land speed remains 20 feet even in medium or heavy armor or when carrying a medium or heavy load.

_Shields_: Shields do not affect a character’s speed.

**Weight**: This column gives the weight of the armor sized for a Medium wearer. Armor fitted for Small characters weighs half as much, and armor for Large characters weighs twice as much.

**Table: Armor and Shields**

Each armor, shield and extra has its own note in the `armor` folder, linked from the table. The table and the descriptions below are built from those notes.

%% generated: armor table %%

| Armor                                                                                          | Cost      | Armor/Shield Bonus | Maximum Dex Bonus | Armor Check Penalty | Arcane Spell Failure Chance | Speed (30 ft.) | Speed (20 ft.) | Weight (1) |
| ---------------------------------------------------------------------------------------------- | --------- | ------------------ | ----------------- | ------------------- | --------------------------- | -------------- | -------------- | ---------- |
| Light armor                                                                                    |           |                    |                   |                     |                             |                |                |            |
| [[rangoric-srd/equipment/armor/Fetish Armor\|Fetish]]                                          | 25 gp     | 0                  | +8                | 0                   | —                           | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Silken Web\|Silken web]]                                        | 100 gp    | 0                  | +12               | 0                   | —                           | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Armored Robe\|Armored robe]]                                    | 2 gp      | +1                 | +8                | 0                   | 3%                          | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Haramaki\|Haramaki]]                                            | 3 gp      | +1                 | —                 | 0                   | 0%                          | 30 ft.         | 20 ft.         | 1 lb.      |
| [[rangoric-srd/equipment/armor/Padded Armor\|Padded]]                                          | 5 gp      | +1                 | +8                | 0                   | 5%                          | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Soft Leather Half Armor\|Soft leather half armor]]              | 5 gp      | +1                 | +8                | 0                   | 7%                          | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Quilled Aketon\|Aketon, quilled]]                               | 10 gp     | +1                 | +8                | 0                   | 9%                          | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Cleric's Vest\|Cleric's vest]]                                  | 10 gp     | +1                 | +8                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Woven Cord Armor\|Woven cord]]                                  | 10 gp     | +1                 | +7                | –1                  | 5%                          | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Holy Vestments\|Holy vestments]]                                | 15 gp     | +1                 | +8                | –1                  | 5%                          | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Reversible Bardic Doublet\|Doublet, reversible bardic]]         | 20 gp     | +1                 | +10               | 0                   | 7%                          | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Silken Ceremonial Armor\|Silken Ceremonial]]                    | 30 gp     | +1                 | —                 | 0                   | 0%                          | 30 ft.         | 20 ft.         | 4 lb.      |
| [[rangoric-srd/equipment/armor/Chainmail Corset\|Chainmail corset]]                            | 50 gp     | +1                 | +6                | –1                  | 10%                         | 30 ft.         | 20 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Shadow Doublet\|Doublet, shadow]]                               | 50 gp     | +1                 | +8                | –1                  | 12%                         | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Bishop's Mantle\|Bishop's mantle]]                              | 100 gp    | +1                 | +8                | –1                  | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Quilted Cloth Armor\|Quilted Cloth]]                            | 100 gp    | +1                 | +8                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Leather Armor\|Leather]]                                        | 10 gp     | +2                 | +6                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar Cuirass\|Lamellar Cuirass]]                            | 15 gp     | +2                 | +4                | 0                   | 5%                          | 30 ft.         | 20 ft.         | 8 lb.      |
| [[rangoric-srd/equipment/armor/Barkskin Armor\|Barkskin]]                                      | 20 gp     | +2                 | +6                | –1                  | 12%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Bardic Armor\|Bardic]]                                          | 25 gp     | +2                 | +8                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Beaded Armor\|Beaded]]                                          | 25 gp     | +2                 | +6                | –1                  | 15%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Reinforced Cleric's Robe\|Cleric's robe, reinforced]]           | 30 gp     | +2                 | +6                | –1                  | 10%                         | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Robe of Yew Leaves\|Robe of yew leaves]]                        | 50 gp     | +2                 | +6                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Fine Leather\|Fine leather]]                                    | 100 gp    | +2                 | +8                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Web Armor\|Web]]                                                | 100 gp    | +2                 | +8                | 0                   | 7%                          | 30 ft.         | 20 ft.         | 5 lb.      |
| [[rangoric-srd/equipment/armor/Elven Leafweave\|Elven leafweave]]                              | 1,350 gp  | +2                 | +6                | –2                  | 10%                         | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Buckskin Armor\|Buckskin]]                                      | 15 gp     | +3                 | +6                | 0                   | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Double Leather\|Double leather]]                                | 20 gp     | +3                 | +4                | –3                  | 20%                         | 30 ft.         | 20 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Wooden Armor\|Wooden]]                                          | 20 gp     | +3                 | +3                | –1                  | 15%                         | 30 ft.         | 20 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Parade Armor\|Parade]]                                          | 25 gp     | +3                 | +5                | –1                  | 15%                         | 30 ft.         | 20 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Studded Leather\|Studded leather]]                              | 25 gp     | +3                 | +5                | –1                  | 15%                         | 30 ft.         | 20 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Studded Web\|Studded web]]                                      | 200 gp    | +3                 | +7                | –1                  | 10%                         | 30 ft.         | 20 ft.         | 10 lb.     |
| [[rangoric-srd/equipment/armor/Bone Exoskeleton\|Bone exoskeleton]]                            | 1,300 gp  | +3                 | +6                | –2                  | 15%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Elven Chain\|Elven chain]]                                      | 4,150 gp  | +3                 | +4                | –2                  | 20%                         | 30 ft.         | 20 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar, Leather\|Lamellar, leather]]                          | 60 gp     | +4                 | +3                | –2                  | 20%                         | 30 ft.         | 20 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Chain Shirt\|Chain shirt]]                                      | 100 gp    | +4                 | +4                | –2                  | 20%                         | 30 ft.         | 20 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Plated Leather\|Plated leather]]                                | 200 gp    | +4                 | +5                | –1                  | 15%                         | 30 ft.         | 20 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Sap Hide\|Sap hide]]                                            | 450 gp    | +4                 | +6                | –1                  | 10%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Silver Spiderweave\|Spiderweave, silver]]                       | 1,500 gp  | +4                 | +4                | –2                  | 25%                         | 30 ft.         | 20 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Heartwood Shirt\|Heartwood shirt]]                              | 4,500 gp  | +4                 | +4                | –3                  | 25%                         | 30 ft.         | 20 ft.         | 25 lb.     |
| Medium armor                                                                                   |           |                    |                   |                     |                             |                |                |            |
| [[rangoric-srd/equipment/armor/Bone Plate\|Bone plate]]                                        | 15 gp     | +3                 | +4                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 22 lb.     |
| [[rangoric-srd/equipment/armor/Hide Armor\|Hide]]                                              | 15 gp     | +3                 | +4                | –3                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Clay Armor\|Clay armor]]                                        | 25 gp     | +3                 | +4                | –3                  | 22%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Slat Armor\|Slat armor]]                                        | 30 gp     | +3                 | +4                | –3                  | 25%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Crested Hide Mail\|Hide mail, crested]]                         | 50 gp     | +3                 | +5                | –3                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Fur-Lined Hide Mail\|Hide mail, fur-lined]]                     | 50 gp     | +3                 | +5                | –3                  | 23%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Hauberk\|Hauberk]]                                              | 125 gp    | +3                 | +4                | –2                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Glacier Beast Hide\|Hide, glacier beast]]                       | 500 gp    | +3                 | +6                | –3                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Armored Coat\|Armored Coat]]                                    | 50 gp     | +4                 | +3                | –2                  | 20%                         | 20 ft.         | 15 ft.         | 20 lb.     |
| [[rangoric-srd/equipment/armor/Oaken Tree Bark Armor\|Oaken tree bark armor]]                  | 50 gp     | +4                 | +3                | –4                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Scale Mail\|Scale mail]]                                        | 50 gp     | +4                 | +3                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Wooden Plate\|Wooden plate]]                                    | 50 gp     | +4                 | +3                | –4                  | 22%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Scaled Brigandine\|Brigandine, scaled]]                         | 100 gp    | +4                 | +3                | –4                  | 27%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Sculpted Scale Mail\|Sculpted scale mail]]                      | 150 gp    | +4                 | +4                | –3                  | 22%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Aeroglass Plate\|Aeroglass plate]]                              | 1,000 gp  | +4                 | +4                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Woodweave Coat\|Woodweave coat]]                                | 1,500 gp  | +4                 | +3                | –3                  | 25%                         | 20 ft.         | 15 ft.         | 15 lb.     |
| [[rangoric-srd/equipment/armor/Bone Mail\|Bone mail]]                                          | 100 gp    | +5                 | +2                | –5                  | 27%                         | 20 ft.         | 15 ft.         | 35 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar, Horn\|Lamellar, horn]]                                | 100 gp    | +5                 | +3                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Ringmail\|Ringmail]]                                            | 100 gp    | +5                 | +4                | –3                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Chainmail\|Chainmail]]                                          | 150 gp    | +5                 | +2                | –5                  | 30%                         | 20 ft.         | 15 ft.         | 40 lb.     |
| [[rangoric-srd/equipment/armor/Iron Mantle\|Iron mantle]]                                      | 150 gp    | +5                 | +2                | –5                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Breastplate\|Breastplate]]                                      | 200 gp    | +5                 | +3                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Do-Maru\|Do-Maru]]                                              | 200 gp    | +5                 | +4                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Shock Shell\|Shock shell]]                                      | 200 gp    | +5                 | +3                | –4                  | 35%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Kikko Armor\|Kikko]]                                            | 250 gp    | +5                 | +4                | –3                  | 20%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Traveler's Plate\|Traveler's plate]]                            | 350 gp    | +5                 | +4                | –4                  | 27%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Heraldic Coin Armor\|Heraldic coin armor]]                      | 1,500 gp  | +5                 | +3                | –4                  | 30%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| [[rangoric-srd/equipment/armor/Four-Mirror Armor\|Four-Mirror]]                                | 125 gp    | +6                 | +2                | –5                  | 30%                         | 20 ft.         | 15 ft.         | 45 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar, Steel\|Lamellar, steel]]                              | 150 gp    | +6                 | +3                | –5                  | 25%                         | 20 ft.         | 15 ft.         | 35 lb.     |
| [[rangoric-srd/equipment/armor/Mountain Pattern Armor\|Mountain Pattern]]                      | 250 gp    | +6                 | +3                | –4                  | 30%                         | 20 ft.         | 15 ft.         | 40 lb.     |
| [[rangoric-srd/equipment/armor/Rigid Breastplate\|Rigid breastplate]]                          | 350 gp    | +6                 | +3                | –5                  | 25%                         | 20 ft.         | 15 ft.         | 35 lb.     |
| [[rangoric-srd/equipment/armor/Agile Breastplate\|Agile Breastplate]]                          | 400 gp    | +6                 | +3                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Shalik Plate\|Shalik plate]]                                    | 4,000 gp  | +7                 | +3                | –4                  | 25%                         | 20 ft.         | 15 ft.         | 30 lb.     |
| Heavy armor                                                                                    |           |                    |                   |                     |                             |                |                |            |
| [[rangoric-srd/equipment/armor/Splint Mail\|Splint mail]]                                      | 200 gp    | +6                 | 0                 | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Banded Mail\|Banded mail]]                                      | 250 gp    | +6                 | +1                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 35 lb.     |
| [[rangoric-srd/equipment/armor/Taskmaster Armor\|Taskmaster armor]]                            | 400 gp    | +6                 | +1                | –5                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 40 lb.     |
| [[rangoric-srd/equipment/armor/Steelwood Splint\|Splint, steelwood]]                           | 500 gp    | +6                 | +2                | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 40 lb.     |
| [[rangoric-srd/equipment/armor/Gemstone Mail\|Gemstone mail]]                                  | 700 gp    | +6                 | 0                 | –7                  | 37%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar, Iron\|Lamellar, iron]]                                | 200 gp    | +7                 | 0                 | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/Kusari Gusoku\|Kusari Gusoku]]                                  | 350 gp    | +7                 | +1                | –7                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Plant Fiber Plate\|Plant fiber plate]]                          | 500 gp    | +7                 | +1                | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 40 lb.     |
| [[rangoric-srd/equipment/armor/Half-Plate\|Half-plate]]                                        | 600 gp    | +7                 | 0                 | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/Articulated Half-Plate\|Articulated half-plate]]                | 800 gp    | +7                 | +1                | –6                  | 40%                         | 20 ft.         | 15 ft.         | 45 lb.     |
| [[rangoric-srd/equipment/armor/Daggered Plate\|Daggered plate]]                                | 800 gp    | +7                 | 0                 | –7                  | 45%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/Gnarled Mail\|Gnarled mail]]                                    | 800 gp    | +7                 | 0                 | –7                  | 42%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/Tatami-Do\|Tatami-Do]]                                          | 1,000 gp  | +7                 | +3                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Blue Bone Mail\|Blue bone mail]]                                | 1,500 gp  | +7                 | +2                | –5                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 35 lb.     |
| [[rangoric-srd/equipment/armor/Lancer's Half-Plate\|Lancer's half-plate]]                      | 2,000 gp  | +7                 | +1                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/Lamellar, Stone\|Lamellar, stone]]                              | 500 gp    | +8                 | 0                 | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Stone Coat\|Stone Coat]]                                        | 500 gp    | +8                 | 0                 | –7                  | 40%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Agile Half-Plate\|Agile Half-Plate]]                            | 850 gp    | +8                 | 0                 | –7                  | 40%                         | 20 ft.         | 15 ft.         | 55 lb.     |
| [[rangoric-srd/equipment/armor/Full Plate\|Full plate]]                                        | 1,500 gp  | +8                 | +1                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 50 lb.     |
| [[rangoric-srd/equipment/armor/O-Yoroi\|O-Yoroi]]                                              | 1,700 gp  | +8                 | +2                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 45 lb.     |
| [[rangoric-srd/equipment/armor/Stoneplate\|Stoneplate]]                                        | 1,800 gp  | +9                 | +1                | –6                  | 35%                         | 15 ft. (2)     | 10 ft. (2)     | 75 lb.     |
| [[rangoric-srd/equipment/armor/Armor of the Beetle\|Armor of the beetle]]                      | 2,000 gp  | +9                 | 0                 | –8                  | 45%                         | 20 ft. (2)     | 15 ft. (2)     | 60 lb.     |
| [[rangoric-srd/equipment/armor/Dwarven Plate\|Dwarven plate]]                                  | 2,500 gp  | +10                | +2                | –6                  | 35%                         | 20 ft. (2)     | 15 ft. (2)     | 55 lb.     |
| [[rangoric-srd/equipment/armor/Double Plate\|Double plate]]                                    | 3,500 gp  | +12                | 0                 | –8                  | 50%                         | 15 ft. (2)     | 10 ft. (2)     | 100 lb.    |
| Shields                                                                                        |           |                    |                   |                     |                             |                |                |            |
| [[rangoric-srd/equipment/armor/Light Wooden Shield\|Shield, light wooden]]                     | 3 gp      | +1                 | —                 | –1                  | 5%                          | —              | —              | 5 lb.      |
| [[rangoric-srd/equipment/armor/Buckler\|Buckler]]                                              | 5 gp      | +1                 | —                 | –1                  | 5%                          | —              | —              | 5 lb.      |
| [[rangoric-srd/equipment/armor/Light Steel Shield\|Shield, light steel]]                       | 9 gp      | +1                 | —                 | –1                  | 5%                          | —              | —              | 6 lb.      |
| [[rangoric-srd/equipment/armor/Klar\|Klar]]                                                    | 12 gp     | +1                 | —                 | –1                  | 5%                          | —              | —              | 6 lb.      |
| [[rangoric-srd/equipment/armor/Targe\|Shield, targe]]                                          | 20 gp     | +1                 | —                 | –1                  | 5%                          | —              | —              | 5 lb.      |
| [[rangoric-srd/equipment/armor/Light Wooden Quickdraw Shield\|Shield, light wooden quickdraw]] | 53 gp     | +1                 | —                 | –2                  | 5%                          | —              | —              | 6 lb.      |
| [[rangoric-srd/equipment/armor/Light Steel Quickdraw Shield\|Shield, light steel quickdraw]]   | 59 gp     | +1                 | —                 | –2                  | 5%                          | —              | —              | 7 lb.      |
| [[rangoric-srd/equipment/armor/Lastthrow Shield\|Shield, lastthrow]]                           | 95 gp     | +1                 | —                 | –1                  | 15%                         | —              | —              | 4 lb.      |
| [[rangoric-srd/equipment/armor/Heavy Wooden Shield\|Shield, heavy wooden]]                     | 7 gp      | +2                 | —                 | –2                  | 15%                         | —              | —              | 10 lb.     |
| [[rangoric-srd/equipment/armor/Heavy Steel Shield\|Shield, heavy steel]]                       | 20 gp     | +2                 | —                 | –2                  | 15%                         | —              | —              | 15 lb.     |
| [[rangoric-srd/equipment/armor/Dust Shield\|Shield, dust]]                                     | 25 gp     | +2                 | —                 | –2                  | 15%                         | —              | —              | 15 lb.     |
| [[rangoric-srd/equipment/armor/Contoured Shield\|Shield, contoured]]                           | 75 gp     | +2                 | —                 | –2                  | 15%                         | —              | —              | 15 lb.     |
| [[rangoric-srd/equipment/armor/Crossbow Shield\|Shield, crossbow]]                             | 85 gp     | +2                 | —                 | –1                  | 15%                         | —              | —              | 6 lb.      |
| [[rangoric-srd/equipment/armor/Mountain Kite Shield\|Shield, mountain kite]]                   | 100 gp    | +3                 | —                 | –3                  | 25%                         | —              | —              | 20 lb.     |
| [[rangoric-srd/equipment/armor/Tower Shield\|Shield, tower]]                                   | 30 gp     | +4 (3)             | +2                | –10                 | 50%                         | —              | —              | 45 lb.     |
| Extras                                                                                         |           |                    |                   |                     |                             |                |                |            |
| [[rangoric-srd/equipment/armor/Armor Spikes\|Armor spikes]]                                    | +50 gp    | —                  | —                 | —                   | —                           | —              | —              | +10 lb.    |
| [[rangoric-srd/equipment/armor/Bardic Cloak\|Bardic cloak]]                                    | 100 gp    | —                  | —                 | —                   | —                           | —              | —              | 5 lb.      |
| [[rangoric-srd/equipment/armor/Bone Armor Spikes\|Bone armor spikes]]                          | +50 gp    | —                  | —                 | —                   | —                           | —              | —              | +7 lb.     |
| [[rangoric-srd/equipment/armor/Breakaway Carapace\|Breakaway carapace]]                        | 150 gp    | +4                 | —                 | –9                  | 85%                         | 15 ft.         | 10 ft.         | 25 lb.     |
| [[rangoric-srd/equipment/armor/Coward's Shield\|Coward's Shield]]                              | 25 gp     | +1                 | +5                | —                   | 20%                         | —              | —              | 5 lb.      |
| [[rangoric-srd/equipment/armor/Heavy Exoskeleton\|Exoskeleton, heavy]]                         | 27,000 gp | —                  | –1                | –2                  | 15%                         | —              | —              | 80 lb.     |
| [[rangoric-srd/equipment/armor/Light Exoskeleton\|Exoskeleton, light]]                         | 3,000 gp  | —                  | –1                | –2                  | 5%                          | —              | —              | 40 lb.     |
| [[rangoric-srd/equipment/armor/Medium Exoskeleton\|Exoskeleton, medium]]                       | 12,000 gp | —                  | –1                | –2                  | 10%                         | —              | —              | 60 lb.     |
| [[rangoric-srd/equipment/armor/Locked Gauntlet\|Gauntlet, locked]]                             | 8 gp      | —                  | —                 | Special             | (4)                         | —              | —              | +5 lb.     |
| [[rangoric-srd/equipment/armor/Gorget\|Gorget]]                                                | 30 gp     | —                  | —                 | —                   | —                           | —              | —              | 2 lb.      |
| [[rangoric-srd/equipment/weapons/Dwarven Boulder Helmet\|Helmet, dwarven boulder]]             | 20 gp     | —                  | —                 | —                   | +20%                        | —              | —              | +10 lb.    |
| [[rangoric-srd/equipment/armor/Shield Spikes\|Shield spikes]]                                  | +10 gp    | —                  | —                 | —                   | —                           | —              | —              | +5 lb.     |
| [[rangoric-srd/equipment/armor/Spaulders\|Spaulders]]                                          | 10 gp     | —                  | –2                | –1                  | 20%                         | —              | —              | 3 lb.      |
| [[rangoric-srd/equipment/armor/Tonlet\|Tonlet]]                                                | 50 gp     | +2                 | –4                | –3                  | 10%                         | —              | —              | 10 lb.     |
| [[rangoric-srd/equipment/armor/Short Tonlet\|Tonlet, Short]]                                   | 75 gp     | +1                 | –2                | –1                  | 5%                          | —              | —              | 7 lb.      |
| [[rangoric-srd/equipment/armor/Weapon Tether\|Weapon tether]]                                  | 25 gp     | —                  | —                 | —                   | —                           | —              | —              | 2 lb.      |

1 _Weight figures are for armor sized to fit Medium characters. Armor fitted for Small characters weighs half as much, and armor fitted for Large characters weighs twice as much._

2 _When running in heavy armor, you move only triple your speed, not quadruple._

3 _A tower shield can instead grant you cover. See the description._

4 _Hand not free to cast spells._

%% end generated %%

##### Armor Descriptions

Any special benefits or accessories to the types of armor found on Table: Armor and Shields are described below.

%% generated: armor descriptions %%

![[rangoric-srd/equipment/armor/Aeroglass Plate]]

![[rangoric-srd/equipment/armor/Agile Breastplate]]

![[rangoric-srd/equipment/armor/Agile Half-Plate]]

![[rangoric-srd/equipment/armor/Quilled Aketon]]

![[rangoric-srd/equipment/armor/Armor of the Beetle]]

![[rangoric-srd/equipment/armor/Armor Spikes]]

![[rangoric-srd/equipment/armor/Armored Coat]]

![[rangoric-srd/equipment/armor/Armored Robe]]

![[rangoric-srd/equipment/armor/Articulated Half-Plate]]

![[rangoric-srd/equipment/armor/Banded Mail]]

![[rangoric-srd/equipment/armor/Bardic Armor]]

![[rangoric-srd/equipment/armor/Bardic Cloak]]

![[rangoric-srd/equipment/armor/Barkskin Armor]]

![[rangoric-srd/equipment/armor/Beaded Armor]]

![[rangoric-srd/equipment/armor/Bishop's Mantle]]

![[rangoric-srd/equipment/armor/Blue Bone Mail]]

![[rangoric-srd/equipment/armor/Bone Armor Spikes]]

![[rangoric-srd/equipment/armor/Bone Exoskeleton]]

![[rangoric-srd/equipment/armor/Bone Mail]]

![[rangoric-srd/equipment/armor/Bone Plate]]

![[rangoric-srd/equipment/armor/Breakaway Carapace]]

![[rangoric-srd/equipment/armor/Breastplate]]

![[rangoric-srd/equipment/armor/Scaled Brigandine]]

![[rangoric-srd/equipment/armor/Buckler]]

![[rangoric-srd/equipment/armor/Buckskin Armor]]

![[rangoric-srd/equipment/armor/Chain Shirt]]

![[rangoric-srd/equipment/armor/Chainmail]]

![[rangoric-srd/equipment/armor/Chainmail Corset]]

![[rangoric-srd/equipment/armor/Clay Armor]]

![[rangoric-srd/equipment/armor/Reinforced Cleric's Robe]]

![[rangoric-srd/equipment/armor/Cleric's Vest]]

![[rangoric-srd/equipment/armor/Coward's Shield]]

![[rangoric-srd/equipment/armor/Daggered Plate]]

![[rangoric-srd/equipment/armor/Do-Maru]]

![[rangoric-srd/equipment/armor/Double Leather]]

![[rangoric-srd/equipment/armor/Double Plate]]

![[rangoric-srd/equipment/armor/Reversible Bardic Doublet]]

![[rangoric-srd/equipment/armor/Shadow Doublet]]

![[rangoric-srd/equipment/armor/Dwarven Plate]]

![[rangoric-srd/equipment/armor/Elven Leafweave]]

![[rangoric-srd/equipment/armor/Heavy Exoskeleton]]

![[rangoric-srd/equipment/armor/Light Exoskeleton]]

![[rangoric-srd/equipment/armor/Medium Exoskeleton]]

![[rangoric-srd/equipment/armor/Fetish Armor]]

![[rangoric-srd/equipment/armor/Fine Leather]]

![[rangoric-srd/equipment/armor/Four-Mirror Armor]]

![[rangoric-srd/equipment/armor/Full Plate]]

![[rangoric-srd/equipment/armor/Locked Gauntlet]]

![[rangoric-srd/equipment/armor/Gemstone Mail]]

![[rangoric-srd/equipment/armor/Gnarled Mail]]

![[rangoric-srd/equipment/armor/Gorget]]

![[rangoric-srd/equipment/armor/Half-Plate]]

![[rangoric-srd/equipment/armor/Haramaki]]

![[rangoric-srd/equipment/armor/Hauberk]]

![[rangoric-srd/equipment/armor/Heartwood Shirt]]

![[rangoric-srd/equipment/armor/Heraldic Coin Armor]]

![[rangoric-srd/equipment/armor/Crested Hide Mail]]

![[rangoric-srd/equipment/armor/Fur-Lined Hide Mail]]

![[rangoric-srd/equipment/armor/Glacier Beast Hide]]

![[rangoric-srd/equipment/armor/Holy Vestments]]

![[rangoric-srd/equipment/armor/Iron Mantle]]

![[rangoric-srd/equipment/armor/Kikko Armor]]

![[rangoric-srd/equipment/armor/Klar]]

![[rangoric-srd/equipment/armor/Kusari Gusoku]]

![[rangoric-srd/equipment/armor/Lamellar Cuirass]]

![[rangoric-srd/equipment/armor/Lamellar, Horn]]

![[rangoric-srd/equipment/armor/Lamellar, Iron]]

![[rangoric-srd/equipment/armor/Lamellar, Leather]]

![[rangoric-srd/equipment/armor/Lamellar, Steel]]

![[rangoric-srd/equipment/armor/Lamellar, Stone]]

![[rangoric-srd/equipment/armor/Lancer's Half-Plate]]

![[rangoric-srd/equipment/armor/Mountain Pattern Armor]]

![[rangoric-srd/equipment/armor/O-Yoroi]]

![[rangoric-srd/equipment/armor/Oaken Tree Bark Armor]]

![[rangoric-srd/equipment/armor/Parade Armor]]

![[rangoric-srd/equipment/armor/Plant Fiber Plate]]

![[rangoric-srd/equipment/armor/Plated Leather]]

![[rangoric-srd/equipment/armor/Quilted Cloth Armor]]

![[rangoric-srd/equipment/armor/Rigid Breastplate]]

![[rangoric-srd/equipment/armor/Ringmail]]

![[rangoric-srd/equipment/armor/Robe of Yew Leaves]]

![[rangoric-srd/equipment/armor/Sap Hide]]

![[rangoric-srd/equipment/armor/Scale Mail]]

![[rangoric-srd/equipment/armor/Sculpted Scale Mail]]

![[rangoric-srd/equipment/armor/Shalik Plate]]

![[rangoric-srd/equipment/armor/Shield Spikes]]

![[rangoric-srd/equipment/armor/Contoured Shield]]

![[rangoric-srd/equipment/armor/Crossbow Shield]]

![[rangoric-srd/equipment/armor/Dust Shield]]

![[rangoric-srd/equipment/armor/Heavy Steel Shield]]

![[rangoric-srd/equipment/armor/Heavy Wooden Shield]]

![[rangoric-srd/equipment/armor/Lastthrow Shield]]

![[rangoric-srd/equipment/armor/Light Steel Shield]]

![[rangoric-srd/equipment/armor/Light Steel Quickdraw Shield]]

![[rangoric-srd/equipment/armor/Light Wooden Shield]]

![[rangoric-srd/equipment/armor/Light Wooden Quickdraw Shield]]

![[rangoric-srd/equipment/armor/Mountain Kite Shield]]

![[rangoric-srd/equipment/armor/Targe]]

![[rangoric-srd/equipment/armor/Tower Shield]]

![[rangoric-srd/equipment/armor/Shock Shell]]

![[rangoric-srd/equipment/armor/Silken Ceremonial Armor]]

![[rangoric-srd/equipment/armor/Silken Web]]

![[rangoric-srd/equipment/armor/Slat Armor]]

![[rangoric-srd/equipment/armor/Soft Leather Half Armor]]

![[rangoric-srd/equipment/armor/Spaulders]]

![[rangoric-srd/equipment/armor/Silver Spiderweave]]

![[rangoric-srd/equipment/armor/Splint Mail]]

![[rangoric-srd/equipment/armor/Steelwood Splint]]

![[rangoric-srd/equipment/armor/Stone Coat]]

![[rangoric-srd/equipment/armor/Stoneplate]]

![[rangoric-srd/equipment/armor/Studded Leather]]

![[rangoric-srd/equipment/armor/Studded Web]]

![[rangoric-srd/equipment/armor/Taskmaster Armor]]

![[rangoric-srd/equipment/armor/Tatami-Do]]

![[rangoric-srd/equipment/armor/Tonlet]]

![[rangoric-srd/equipment/armor/Short Tonlet]]

![[rangoric-srd/equipment/armor/Traveler's Plate]]

![[rangoric-srd/equipment/armor/Weapon Tether]]

![[rangoric-srd/equipment/armor/Web Armor]]

![[rangoric-srd/equipment/armor/Wooden Armor]]

![[rangoric-srd/equipment/armor/Wooden Plate]]

![[rangoric-srd/equipment/armor/Woodweave Coat]]

![[rangoric-srd/equipment/armor/Woven Cord Armor]]

%% end generated %%

##### Masterwork Armor

Just as with weapons, you can purchase or craft masterwork versions of armor or shields. Such a well-made item functions like the normal version, except that its armor check penalty is lessened by 1.

A masterwork suit of armor or shield costs an extra 150 gp over and above the normal cost for that type of armor or shield.

The masterwork quality of a suit of armor or shield never provides a bonus on attack or damage rolls, even if the armor or shield is used as a weapon.

All magic armors and shields are automatically considered to be of masterwork quality.

You can’t add the masterwork quality to armor or a shield after it is created; it must be crafted as a masterwork item.

##### Durability

_Optional rule._ Armor and shields are constructed with thought to their service requirements. They are built to withstand rugged conditions, enduring extremes of stress and hard wear. Yet, a shield may be sundered, or worn armor may have its condition impaired by attacks of acid, fire, cold, spells or other effects that attack item hardness. In these and other circumstances that severely test the equipment, an adventurer’s very life may depend upon the basic durability of her arms and armor.

While all martial gear is considered to be sturdy and tough, it is possible for the adventurer to procure equipment of exceptional durability. Durable armor and shields handle stressful forces better than regular equipment. Gear of this sort typically has a longer lifespan than the norm: it is reinforced or constructed in a more rugged manner, generally gains one or more hardness points, and gains a bonus to its defenses. Durability does not provide a defensive armor bonus, but any item crafted specifically for durability gains a +1 inherent bonus to checks and defenses against damage or breakage due to cold, fire, acid, wear and tear, or any other circumstance the GM deems might ruin equipment.

All durable items are also masterwork creations. The attention to detail and best materials are a requirement to make items that are also more durable than items of normal manufacture. Table: Durability details the base costs and benefits for most kinds of armor and weapons.

**Crafting Durable Equipment**: An object must be built with durability as part of its design. This process adds a modest amount of material to the finished item, and thus increases the weight of the durable gear by an average of 10% over the weight of the original. While this is negligible in light equipment, it may be a consideration with heavier gear where encumbrance is a concern. As a general rule of thumb, items gain +10% to their hardness and +25% hit points (fractions rounded down) if constructed for durability.

**Table: Durability**

| Item                           | Additional Cost (1) | Hardness Bonus | HP Bonus |
| ------------------------------ | ------------------- | -------------- | -------- |
| _Armor_                        |                     |                |          |
| Light armor                    | x2                  | +1             | +5       |
| Medium armor                   | x3                  | +2             | +20      |
| Heavy armor                    | x4                  | +3             | +50      |
| Shields                        | x2                  | +2             | +10      |
| _Weapons_                      |                     |                |          |
| Light blade                    | x2                  | +1             | +1       |
| One-handed blade               | x2                  | +1             | +1       |
| Two-handed blade               | x2                  | +3             | +5       |
| Light metal-hafted-weapon      | x2                  | +2             | +2       |
| One-handed metal-hafted weapon | x2                  | +3             | +5       |
| Light hafted weapon            | x2                  | +1             | +2       |
| One-handed hafted weapon       | x2                  | +1             | +1       |
| Two-handed hafted weapon       | x2                  | +1             | +1       |
| Projectile weapon              | x3                  | +1             | +1       |
| General Equipment              | x2                  | +10%           | +25%     |

1 _The cost of creating a durable item is equal to the item’s masterwork creation cost times the multiplier in this table._

##### Shield Parries

_Optional rule._ A fighter with a shield is essentially no different from one with two weapons, only that one of the weapons is used to block blows instead of attack. Under this optional rule, a creature has the option of using a shield or parrying weapon to parry attacks. A shield used in this manner is treated just as if the wielder is fighting with two weapons, the off-hand weapon being light. A creature can make a number of shield parries each round equal to the number of attacks he would be able to make with an off-hand weapon.

A shield parry must be made on an opponent’s turn, and it must be declared before the die roll for the opponent’s attack is made. If the attacker gets multiple attacks, the defender gets to choose which attack he attempts to parry.

The value of a shield parry is calculated as follows: base attack bonus + Dexterity modifier + armor bonus of shield + enhancement bonus of shield.

If the value of the shield parry exceeds the attack roll of the attacker, the attack is blocked.

A blocked attack may still do damage, however, as a shield is only able to offer so much damage reduction. If the blocked attack roll is sufficient to hit the armor class of the defender, the attacker rolls damage normally and the total amount is subtracted from the DR of the shield used to parry that attack. Any damage remaining is suffered by the shield holder.

**Table: Shield Parry Damage Reduction**

| Shield Type     | Damage Reduction |
| --------------- | ---------------- |
| Parrying weapon | 10               |
| Buckler         | 10               |
| Light shield    | 15               |
| Heavy shield    | 20               |

The wielder of a shield can opt not to counterattack on any given round, instead simply holding the shield against his body as if it were armor. In this case, no penalties are applied for using two weapons, and the normal rules for shields should be used.

**Sunder**: An opponent may attempt to [[rangoric-srd/combat/Combat Maneuvers#Sunder|sunder]] a parrying weapon or shield, and doing so does not provoke an attack of opportunity when that item is used in a shield parry.

##### Armor for Unusual Creatures

Armor and shields for unusually big creatures, unusually little creatures, and nonhumanoid creatures have different costs and weights from those given on Table: Armor and Shields. Refer to the appropriate line on the table below and apply the multipliers to cost and weight for the armor type in question.

| Size                | Humanoid: Cost | Humanoid: Weight | Nonhumanoid: Cost | Nonhumanoid: Weight |
| ------------------- | -------------- | ---------------- | ----------------- | ------------------- |
| Tiny or smaller (1) | x1/2           | x1/10            | x1                | x1/10               |
| Small               | x1             | x1/2             | x2                | x1/2                |
| Medium              | x1             | x1               | x2                | x1                  |
| Large               | x2             | x2               | x4                | x2                  |
| Huge                | x4             | x5               | x8                | x5                  |
| Gargantuan          | x8             | x8               | x16               | x8                  |
| Colossal            | x16            | x12              | x32               | x12                 |

1 _Divide armor bonus by 2._

##### Getting into and Out of Armor

The time required to don armor depends on its type; see Table: Donning Armor.

**Don**: This column tells how long it takes a character to put the armor on. (One minute is 10 rounds.) Readying (strapping on) a shield is only a move action.

**Don Hastily**: This column tells how long it takes to put the armor on in a hurry. The armor check penalty and armor bonus for hastily donned armor are each 1 point worse than normal.

**Remove**: This column tells how long it takes to get the armor off. Loosing a shield (removing it from the arm and dropping it) is only a move action.

**Table: Donning Armor**

| Armor Type                                                      | Don           | Don Hastily   | Remove            |
| --------------------------------------------------------------- | ------------- | ------------- | ----------------- |
| Shield (any)                                                    | 1 move action | n/a           | 1 move action     |
| Padded, leather, hide, studded leather, or chain shirt          | 1 minute      | 5 rounds      | 1 minute (1)      |
| Breastplate, scale mail, chainmail, banded mail, or splint mail | 4 minutes (1) | 1 minute      | 1 minute (1)      |
| Half-plate or full plate                                        | 4 minutes (2) | 4 minutes (1) | 1d4+1 minutes (1) |

1 _If the character has some help, cut this time in half. A single character doing nothing else can help one or two adjacent characters. Two characters can’t help each other don armor at the same time._

2 _The wearer must have help to don this armor. Without help, it can be donned only hastily._
