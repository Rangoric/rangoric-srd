---
srd-type: "class-option"
section: "Class Options"
option-type: "investigator-talent"
class: ["Investigator"]
studied: false
tags: [option-type/investigator-talent]
status: draft
pi-review: 2026-11-10
cards:
  - id: investigator-talent-perceptive-tracking
    name: "Perceptive Tracking"
    tags: [option-type/investigator-talent, unique]
    prerequisites:
      - query: query-skill-perception-trained
        minimum: 1
    effects:
      - override: query-perceptive-tracking-follow-tracks
  - id: query-perceptive-tracking-follow-tracks
    name: "Fieldcraft to follow tracks by Perception"
    tags: [query]
    overrides: query-skill-fieldcraft-follow-tracks
    steps:
      - add-query: query-skill-perception
---

# Perceptive Tracking

_An [[rangoric-srd/classes/Investigator#^investigator-investigator-talent|investigator talent]] (Ex)._

The investigator can use [[rangoric-srd/skills/Perception|Perception]] instead of [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] to both find and follow tracks, using the same DCs listed under the Fieldcraft skill. An investigator must be trained in Perception to select this talent.
