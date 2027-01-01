---
srd-type: "feat"
section: "Feats"
prerequisites: "Kinetic blast class feature."
status: draft
pi-review: 2026-11-16
tags: [fighter-bonus, teamwork]
kind: "Fighter bonus, teamwork feat"
summary: "Whenever you are within 15 feet of another character who has this feat, you can ready an action to activate a simple blast of your choice."
cssclasses: [srd-card, srd-feat]
cards:
  - id: interweave-composite-blast
    name: "Interweave Composite Blast"
    tags: [feat, fighter-bonus, magus-bonus, teamwork, unique]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: kineticist-kinetic-blast
        count: 1
        as-of: levels
---

# Interweave Composite Blast

_Fighter bonus, teamwork feat_

- **Prerequisites** [[rangoric-srd/classes/Kineticist#^kineticist-kinetic-blast|Kinetic blast]] class feature

You can combine your blasts with those of another kineticist.

**Benefit**: Whenever you are within 15 feet of another character who has this feat, you can ready an action to activate a [[rangoric-srd/class-options/wild-talents/Wild Talents#^simple-blasts|simple blast]] of your choice. When that character unleashes a simple blast, yours is triggered, creating a [[rangoric-srd/class-options/wild-talents/Wild Talents#^composite-blasts|composite blast]] for which the two simple blasts meet the prerequisites. The composite blast’s caster level is equal to the average of the caster levels of both participants and deals damage as the appropriate composite blast created by a kineticist of that level (for example, if a 10th-level pyrokineticist and a 6th-level hydrokineticist worked together to create a steam blast, its base damage would be 4d6+4 points of fire damage and 4d6+4 points of bludgeoning damage).

One participant can provide a form infusion appropriate for the composite blast, and the other can provide an appropriate substance infusion. Each participant accepts the [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]] cost for the infusion she provided. The participant who didn’t take the special ready action can apply a [[rangoric-srd/classes/Kineticist#^kineticist-metakinesis|metakinesis]] to the blast, and she is the only one who can [[rangoric-srd/classes/Kineticist#^kineticist-gather-power|gather power]] to reduce the blast’s cost (since only she has a move action to take prior to the blast). However, whatever metakinesis she applies affects the entire composite blast.

If the two participants aren’t adjacent to each other, the origin point of cones, lines, and other effects that normally originate from a character’s square instead originate from a point in the square located halfway between the two participants in a straight line (where the two simple blasts meet and form the composite blast).

The blast uses the Constitution modifier of whoever provided the substance infusion and the Dexterity modifier of whoever provided the form infusion. If the blast includes only one infusion, the blast uses the Constitution or Dexterity modifier of the kineticist who supplied that infusion, as appropriate for the infusion provided. If no infusions are used, the two kineticists choose one of them to provide the Dexterity modifier, and the other provides the Constitution modifier.
