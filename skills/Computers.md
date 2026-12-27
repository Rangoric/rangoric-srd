---
srd-type: "skill"
section: "Skills"
key-ability: "Int"
status: draft
pi-review: 2026-10-31
tags: [core]
cards:
  - id: computers-rank
    name: "Computers Rank"
    tags: [skill-rank, no-skill-unlocks]
    prerequisites:
      - query: query-skill-rank-room
        query-params:
          rank: computers-rank
        minimum: 1
    on: Computers
    type: ranks
    magnitude: 1
  - id: query-skill-computers-trained
    name: "Computers Trained"
    tags: [query]
    steps:
      - add-value: Computers
        sum-of: [ranks]
      - at-most: 1
  - id: query-skill-computers-class-bonus
    name: "Computers Class Skill Bonus"
    tags: [query]
    steps:
      - add-query: query-skill-computers-trained
      - multiply-value: Computers
        best-of: [class-skill]
      - multiply: 3
  - id: query-skill-computers-ability
    name: "Computers Ability Modifier"
    tags: [query]
    steps:
      - add-query: query-intelligence-modifier
  - id: query-skill-computers
    name: "Computers"
    tags: [query]
    steps:
      - add-value: Computers
        best-of: [competence, insight, skill-focus, trait]
        sum-of: [ranks, ancestry, circumstance, untyped, penalty]
      - add-query: query-skill-computers-ability
      - add-query: query-skill-computers-class-bonus
      - add-query: query-negative-level-penalty
      - add-query: query-condition-penalty
  - id: class-skill-computers
    name: "Class Skill: Computers"
    short-name: "Computers"
    tags: [class-skill]
    on: Computers
    type: class-skill
    magnitude: 1
---

# Computers

Computers covers using, programming and breaking into computers and networks, and knowing technology in general: what a device does, and how robots and starships are built. It only comes up in settings that have computers.

Most ordinary computer use needs no check. Finding public information is research, which is [[rangoric-srd/skills/Investigation#Research|Investigation]]. Forging a document, on paper or not, is [[rangoric-srd/skills/Imitation|Imitation]]. Building and repairing the machine itself is [[rangoric-srd/skills/Engineering|Engineering]].

## Finding Files

**Check**: You can find files or data on a private system you don’t know. The DC and the time depend on the size of the system.

| Size of System            | DC  | Time       |
| ------------------------- | --- | ---------- |
| Personal computer         | 10  | 1 round    |
| Small office network      | 15  | 2 rounds   |
| Large office network      | 20  | 1 minute   |
| Massive corporate network | 25  | 10 minutes |

## Defeating Security

See the [[rangoric-srd/actions/Defeat Security|Defeat Security]] action.

## Defending a System

**Check**: If you’re a system’s administrator (even of your own computer) and it alerts you to an intruder, you can make an opposed Computers check to cut off the intruder’s session (a full action), or another opposed check to learn where the intruder is working from (1 minute, and the intruder must stay connected the whole time). Shutting the system down also stops them, if you can.

## Degrading Programming

See the [[rangoric-srd/actions/Degrade Programming|Degrade Programming]] action.

## Writing Programs

See the [[rangoric-srd/actions/Write a Program|Write a Program]] action.

## Operating Remote Devices

**Check**: With access to the computer that runs cameras, locks, alarms and other remote devices, you can shut them off or change how they work. If you fail by 5 or more, the system alerts its administrator.

| Operation                                           | DC  | Time                |
| --------------------------------------------------- | --- | ------------------- |
| Shut down a passive device (camera, door lock)      | 20  | 1 round per device  |
| Shut down an active device (motion detector, alarm) | 25  | 1 round per device  |
| Reset its settings                                  | 30  | 1 minute per device |
| Change passcodes                                    | 25  | 1 minute            |
| Hide that anything was changed                      | +10 | 1 minute            |
| Minimum security                                    | –5  | —                   |
| Exceptional security                                | +10 | —                   |
| Maximum security                                    | +15 | —                   |

## Identifying Technology

**Check**: You can identify a starship by type, a robot by frame, or a vehicle by model (DC 10), work out what a mechanical system or cybernetic implant does (DC 15), or recall the standard design of a kind of starship, robot or vehicle (DC 20).

Faced with an unfamiliar device, you can work out its main purpose. This doesn’t let you use it or make you proficient with it.

**Identifying Creatures**: Computers identifies technological constructs, such as robots; see [[rangoric-srd/skills/Identifying Creatures|Identifying Creatures]].

| Unfamiliar Item                                   | DC  |
| ------------------------------------------------- | --- |
| Basic tool or instrument                          | 10  |
| Robotic or vehicle part                           | 15  |
| Cybernetic implant                                | 20  |
| Alien weapon or nanotechnology                    | 25  |
| Alien artifact                                    | 30  |
| Each step of technology older or newer than yours | +5  |

## For Every Use

**Action**: At least a full action. Times for longer tasks are given above and in its actions.

**Try Again**: Usually. You can take 10, and you can take 20 except when failing has a cost, such as defeating or defending security.
