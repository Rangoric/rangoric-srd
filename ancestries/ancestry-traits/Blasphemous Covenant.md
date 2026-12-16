---
srd-type: "ancestry-trait"
section: "Ancestries"
ancestry: "[[rangoric-srd/ancestries/Drow|Drow]]"
replaces: "keen senses and poison use"
status: draft
pi-review: 2026-11-10
cards:
  - id: drow-blasphemous-covenant
    name: "Blasphemous Covenant"
    tags: [ancestry-slot/poison-use, ancestry-slot/drow-keen-senses]
    prerequisites:
      - query: query-card-by-id
        query-params:
          id: drow
        minimum: 1
---

# Blasphemous Covenant

**Ancestry**: [[rangoric-srd/ancestries/Drow|Drow]]. **Replaces**: keen senses and poison use.

Since their twisted beginnings, the drow have consorted with demons. Some drow have strong ties with these creatures and may call upon ancient and obscene associations to sway demonic cooperation. Drow with this ancestry trait gain a +2 bonus on [[rangoric-srd/skills/Persuasion|Persuasion]] checks made against unbound creatures with the [[rangoric-srd/monsters/demons/Demon|demon]] subtype. Furthermore, demons conjured with any _summon_ spell gain +2 hit points per Hit Die. Lastly, the cost of bribes or offerings for any _[[rangoric-srd/spells/Planar Ally|planar ally]]_ spell cast by these drow to summon a demon is reduced by 20%.
