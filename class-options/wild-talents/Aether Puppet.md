---
srd-type: "class-option"
section: "Class Options"
option-type: "wild-talent"
class: ["Kineticist"]
element: ["aether"]
talent-type: "utility"
talent-level: 5
burn: "0"
tags: [option-type/wild-talent]
status: draft
pi-review: 2026-11-16
cards:
  - id: wild-talent-aether-puppet
    name: "Aether Puppet"
    tags: [option-type/wild-talent, wild-talent-type/utility, wild-talent-level/5, unique]
    prerequisites:
      - query: query-kinetic-elements-1
        query-params:
          first: kinetic-element/aether
        minimum: 1
        as-of: levels
---

# Aether Puppet

_A [[rangoric-srd/class-options/wild-talents/Wild Talents#Utility Wild Talents|utility wild talent]] of the [[rangoric-srd/classes/Kineticist|kineticist]]._

- **Element**: [[rangoric-srd/class-options/elements/Aether Element|aether]]
- **Type**: utility (Sp)
- **Level**: 5
- **Burn**: 0

You use strands of aether to animate an object. You can animate a Medium or smaller object as an [[rangoric-srd/monsters/animated-objects/Animated Object|animated object]] with no [[rangoric-srd/monsters/animated-objects/Animated Object#Construction Points|Construction Point]] abilities (except for [[rangoric-srd/monsters/animated-objects/Animated Object#Stone (Ex, 1 CP)|stone]] or [[rangoric-srd/monsters/animated-objects/Animated Object#Metal (Ex, 2 CP)|metal]] \[common\], if the object is constructed of one of those materials). Each round on your turn, you must take a move action to guide the object, or it reverts to its inanimate state. By accepting 1 point of [[rangoric-srd/classes/Kineticist#^kineticist-burn|burn]], you can pour a bit of your own sentience into the aether puppet, allowing the effect to persist for 1 round per kineticist level without requiring additional actions. At 12th level, you can animate a Large or smaller object, which gains all the abilities of the Medium animated object plus the [[rangoric-srd/monsters/animated-objects/Animated Object#Additional Attack (Ex, 1 CP)|additional attack]] ability. At 14th level, you can animate a Huge or smaller object, which gains all the abilities of the Large animated object. At 16th level, you can animate a Gargantuan or smaller object, which gains all the abilities of the Huge animated object, as well as the [[rangoric-srd/monsters/animated-objects/Animated Object#Metal (Ex, 2 CP)|metal]] (mithral) ability if the object is made of mithral. At 18th level, you can animate a Colossal or smaller object, which gains all the abilities of the Gargantuan animated object, plus the [[rangoric-srd/monsters/animated-objects/Animated Object#Metal (Ex, 2 CP)|metal]] (adamantine) ability if the object is made of adamantine.
