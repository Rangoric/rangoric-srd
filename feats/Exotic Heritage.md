---
srd-type: "feat"
section: "Feats"
status: draft
pi-review: 2026-11-08
kind: "Feat"
summary: "Choose a skill. You gain a +3 bonus on all checks involving that skill. If you have 10 or more ranks in the chosen skill, this bonus increases to +6. This bonus does not stack with that granted by Skill Focus."
cssclasses: [srd-card, srd-feat]
cards:
  - id: exotic-heritage
    name: "Exotic Heritage"
    tags: [feat, unique]
    pick-tags: [skill-rank]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: exotic-heritage
        maximum: 0
    effects:
      - on: pick
        type: skill-focus
        magnitude: 3
      - on: pick
        type: skill-focus
        magnitude: 6
        conditional-when-card: pick
        conditional-minimum: 10
      - on: Skill Focus for Eldritch Heritage
        type: base
        magnitude: 1
        for: pick
---

# Exotic Heritage

_Feat_

Your blood carries hints of an extraplanar ancestor, granting you a talent for a certain skill.

**Benefit**: Choose a skill. You gain a +3 bonus on all checks involving that skill. If you have 10 or more ranks in the chosen skill, this bonus increases to +6. This bonus does not stack with that granted by [[rangoric-srd/feats/Skill Focus|Skill Focus]]. This feat counts as Skill Focus with the chosen skill for the purpose of meeting the prerequisites of the [[rangoric-srd/feats/Eldritch Heritage|Eldritch Heritage]] feat. When you select Eldritch Heritage, if you use this feat as a prerequisite, you can choose a [[rangoric-srd/class-options/bloodlines/Bloodlines#Mutated Bloodlines|mutated version]] of your chosen bloodline as though you were a sorcerer with the [[rangoric-srd/class-options/archetypes/sorcerer/Wildblooded (Archetype)|wildblooded]] archetype. All other restrictions and requirements of Eldritch Heritage still apply.
