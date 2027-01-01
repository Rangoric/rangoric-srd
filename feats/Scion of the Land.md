---
srd-type: "feat"
section: "Feats"
prerequisites: "Fieldcraft 1 rank."
status: draft
pi-review: 2026-11-09
tags: [teamwork]
kind: "Teamwork feat"
summary: "When traveling through terrain in which you can leave no trail and be impossible to track (as a result of favored terrain, trackless step, or a similar class feature), you grant that ability to allies within 60 feet who also have this feat."
cssclasses: [srd-card, srd-feat]
cards:
  - id: scion-of-the-land
    name: "Scion of the Land"
    tags: [feat, teamwork, unique]
    prerequisites:
      - query: query-skill-ranks
        query-params:
          skill: Fieldcraft
        minimum: 1
        as-of: levels
---

# Scion of the Land

_Teamwork feat_

- **Prerequisites** [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] 1 rank

You are strongly linked to natural terrain and to others who share your link.

**Benefit**: When traveling through terrain in which you can leave no trail and be impossible to track (as a result of [[rangoric-srd/classes/Ranger#^ranger-favored-terrain|favored terrain]], [[rangoric-srd/classes/Druid#^druid-trackless-step|trackless step]], or a similar class feature), you grant that ability to allies within 60 feet who also have this feat.

If an ally within 60 feet who has this feat is also able to move normally through the current terrain without leaving tracks, you gain a +1 bonus on [[rangoric-srd/skills/Nature|Nature]], [[rangoric-srd/skills/Perception|Perception]], and [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] checks while in that terrain.
