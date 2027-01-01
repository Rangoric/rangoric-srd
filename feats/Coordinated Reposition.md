---
srd-type: "feat"
section: "Feats"
prerequisites: "Step Up."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "Whenever an ally with this feat who is threatening a creature you are threatening takes a 5-foot step, you can move 5 feet as an immediate action. This movement does not provoke attacks of opportunity."
cssclasses: [srd-card, srd-feat]
cards:
  - id: coordinated-reposition
    name: "Coordinated Reposition"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: step-up
        count: 1
        as-of: levels
---

# Coordinated Reposition

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/feats/Step Up|Step Up]]

You are skilled in coordinating combat positioning with your allies.

**Benefit**: Whenever an ally with this feat who is threatening a creature you are threatening takes a [[rangoric-srd/combat/Combat Actions#Take 5-Foot Step|5-foot step]], you can move 5 feet as an immediate action. This movement does not provoke [[rangoric-srd/combat/Combat Initiative and Attacks of Opportunity#Attacks of Opportunity|attacks of opportunity]].
