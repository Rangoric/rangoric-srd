---
srd-type: "overview"
section: "Spells"
status: draft
pi-review: 2026-11-02
cards:
  - id: summoned # a host adds it to a creature a summoning brought (Conjuration, Summoning); query-summoned-or-called reads it
    name: "Summoned"
    tags: [penalty, summoned, unique]
  - id: called # a host adds it to a creature a calling brought from another plane (Conjuration, Calling); query-summoned-or-called reads it
    name: "Called"
    tags: [penalty, called, unique]
  - id: query-summoned-or-called # 1 while the creature is summoned or called, however many cards say so
    name: "Summoned or Called"
    tags: [query]
    steps:
      - count-cards-by-tags: summoned
      - count-cards-by-tags: called
      - at-most: 1
---

## Magic Overview

### Schools of Magic

Almost every spell belongs to one of eight schools of magic. A school of magic is a group of related spells that work in similar ways. A small number of spells ([[rangoric-srd/spells/Arcane Mark|arcane mark]], [[rangoric-srd/spells/Limited Wish|limited wish]], [[rangoric-srd/spells/Permanency|permanency]], [[rangoric-srd/spells/Prestidigitation|prestidigitation]], and [[rangoric-srd/spells/Wish|wish]]) are universal, belonging to no school.

###### Abjuration

Abjurations are protective spells. They create physical or magical barriers, negate magical or physical abilities, harm trespassers, or even banish the subject of the spell to another plane of existence.

If one abjuration spell is active within 10 feet of another for 24 hours or more, the magical fields interfere with each other and create barely visible energy fluctuations. The DC to find such spells with the [[rangoric-srd/skills/Investigation|Investigation]] skill drops by 4.

If an abjuration creates a barrier that keeps certain types of creatures at bay, that barrier cannot be used to push away those creatures. If you force the barrier against such a creature, you feel a discernible pressure against the barrier. If you continue to apply pressure, you end the spell.

###### Conjuration

Each conjuration spell belongs to one of five subschools. Conjurations bring manifestations of objects, creatures, or some form of energy to you (the summoning subschool), actually transport creatures from another plane of existence to your plane (calling), heal (healing), transport creatures or objects over great distances (teleportation), or create objects or effects on the spot (creation). Creatures you conjure usually, but not always, obey your commands.

A creature or object brought into being or transported to your location by a conjuration spell cannot appear inside another creature or object, nor can it appear floating in an empty space. It must arrive in an open location on a surface capable of supporting it. The creature or object must appear within the spell’s range, but it does not have to remain within the range.

**Calling**: A calling spell transports a creature from another plane to the plane you are on. The spell grants the creature the one-time ability to return to its plane of origin, although the spell may limit the circumstances under which this is possible. Creatures who are called actually die when they are killed; they do not disappear and reform, as do those brought by a summoning spell (see below). The duration of a calling spell is instantaneous, which means that the called creature can’t be dispelled.

**Creation**: A creation spell manipulates matter to create an object or creature in the place the spellcaster designates (subject to the limits noted above). If the spell has a duration other than instantaneous, magic holds the creation together, and when the spell ends, the conjured creature or object vanishes without a trace. If the spell has an instantaneous duration, the created object or creature is merely assembled through magic. It lasts indefinitely and does not depend on magic for its existence.

**Healing**: Certain divine conjurations heal creatures or even bring them back to life.

**Summoning**: A summoning spell instantly brings a creature or object to a place you designate. When the spell ends or is dispelled, a summoned creature is instantly sent back to where it came from, but a summoned object is not sent back unless the spell description specifically indicates this. A summoned creature also goes away if it is killed or if its hit points drop to 0 or lower. It is not really [[rangoric-srd/rules/Special Abilities and Conditions#^dead|dead]]. It takes 24 hours for the creature to reform, during which time it can’t be summoned again.

When the spell that summoned a creature ends and the creature disappears, all the spells it has cast expire. A summoned creature cannot use any innate summoning abilities it may have, and it refuses to cast any spells that would cost it XP, or to use any spell-like abilities that would cost XP if they were spells.

**Teleportation**: A teleportation spell transports one or more creatures or objects a great distance. The most powerful of these spells can cross planar boundaries. Unlike summoning spells, the transportation is (unless otherwise noted) one-way and not dispellable. Teleportation is instantaneous travel through the Astral Plane. Anything that blocks astral travel also blocks teleportation.

###### Divination

Divination spells enable you to learn secrets long forgotten, to predict the future, to find hidden things, and to foil deceptive spells.

Many divination spells have cone-shaped areas. These move with you and extend in the direction you look. The cone defines the area that you can sweep each round. If you study the same area for multiple rounds, you can often gain additional information, as noted in the descriptive text for the spell.

**Scrying**: A scrying spell creates an [[rangoric-srd/rules/conditions/Invisibility (Condition)|invisible]] magical sensor that sends you information. Unless noted otherwise, the sensor has the same powers of sensory acuity that you possess. This level of acuity includes any spells or effects that target you, but not spells or effects that emanate from you. However, the sensor is treated as a separate, independent sensory organ of yours, and thus it functions normally even if you have been [[rangoric-srd/rules/Special Abilities and Conditions#^blinded|blinded]], [[rangoric-srd/rules/Special Abilities and Conditions#^deafened|deafened]], or otherwise suffered sensory impairment. A creature can notice the sensor by making a [[rangoric-srd/skills/Perception|Perception]] or [[rangoric-srd/skills/Investigation|Investigation]] check with a DC of 20 + the spell level. The sensor can be dispelled as if it were an active spell.

Lead sheeting or magical protection blocks a scrying spell, and you sense that the spell is so blocked.

_Turning scrying back_: If you determine that you’re being scried upon, you may be able to learn who is scrying, look back through the sensor, or end the scrying.

To attempt any of these tasks, the [[rangoric-srd/spells/Scrying|scrying]] spell must be on your class spell list (though it need not be among your spells known). If you have any bonuses that would apply to the caster level of your scrying spell, add these to your caster level check.

| Task           | DC                         |
| -------------- | -------------------------- |
| Learn scryer   | 30                         |
| Return scrying | 50                         |
| Break scrying  | Opposed caster level check |

_Learn Scryer_: If you determine that you’re being scried upon, you can learn the identity of the scryer with a DC 30 caster level check. If successful, you learn the name, ancestry, and location of the scryer.

_Return Scrying_: If you determine that you’re being scried upon, you can look back through the sensor at the scryer with a DC 50 caster level check. This allows you to spy on the scrying being as if you had cast a scrying spell upon that person. This return scrying can be detected by your target as normal.

_Break Scrying_: If you determine that you’re being scried, you can make an opposed caster level check with the scryer. If you are successful, the scrying ends, and the scryer may not target you with a Divination (Scrying) spell or effect for a number of hours equal to your Intelligence modifier (minimum 1

###### Enchantment

Enchantment spells affect the minds of others, influencing or controlling their behavior.

All enchantments are mind-affecting spells. Two types of enchantment spells grant you influence over a subject creature.

**Charm**: A charm spell changes how the subject views you, typically making it see you as a good friend.

**Compulsion**: A compulsion spell forces the subject to act in some manner or changes the way her mind works. Some compulsion spells determine the subject’s actions or the effects on the subject, some compulsion spells allow you to determine the subject’s actions when you cast the spell, and others give you ongoing control over the subject.

###### Evocation

Evocation spells manipulate energy or tap an unseen source of power to produce a desired end. In effect, they create something out of nothing. Many of these spells produce spectacular effects, and evocation spells can deal large amounts of damage.

###### Illusion

Illusion spells deceive the senses or minds of others. They cause people to see things that are not there, not see things that are there, hear phantom noises, or remember things that never happened.

**Figment**: A figment spell creates a false sensation. Those who perceive the figment perceive the same thing, not their own slightly different versions of the figment. (It is not a personalized mental impression.) Figments cannot make something seem to be something else. A figment that includes audible effects cannot duplicate intelligible speech unless the spell description specifically says it can. If intelligible speech is possible, it must be in a language you can speak. If you try to duplicate a language you cannot speak, the image produces gibberish. Likewise, you cannot make a visual copy of something unless you know what it looks like.

Because figments and glamers (see below) are unreal, they cannot produce real effects the way that other types of illusions can. They cannot cause damage to objects or creatures, support weight, provide nutrition, or provide protection from the elements. Consequently, these spells are useful for confounding or delaying foes, but useless for attacking them directly.

A figment’s AC is equal to 10 + its size modifier.

**Glamer**: A glamer spell changes a subject’s sensory qualities, making it look, feel, taste, smell, or sound like something else, or even seem to disappear.

**Pattern**: Like a figment, a pattern spell creates an image that others can see, but a pattern also affects the minds of those who see it or are caught in it. All patterns are mind-affecting spells.

**Phantasm**: A phantasm spell creates a mental image that usually only the caster and the subject (or subjects) of the spell can perceive. This impression is totally in the minds of the subjects. It is a personalized mental impression. (It’s all in their heads and not a fake picture or something that they actually see.) Third parties viewing or studying the scene don’t notice the phantasm. All phantasms are mind-affecting spells.

**Shadow**: A shadow spell creates something that is partially real from extradimensional energy. Such illusions can have real effects. Damage dealt by a shadow illusion is real.

**Attacks and Illusions (Disbelief)**: An illusion usually does not attack the Will of creatures encountering it, to be recognized as illusory, until they study it carefully or interact with it in some fashion.

An illusion’s miss against a creature’s Will reveals it to be false, but a figment or phantasm remains as a translucent outline.

A hit indicates that a character fails to notice something is amiss. A character faced with proof that an illusion isn’t real disbelieves it automatically, with no attack. If any viewer successfully disbelieves an illusion and communicates this fact to others, the illusion attacks the Will of each such viewer again, with a +4 bonus to its Will Defense.

###### Necromancy

Necromancy spells manipulate the power of death, unlife, and the life force. Spells involving undead creatures make up a large part of this school.

###### Transmutation

Transmutation spells change the properties of some creature, thing, or condition.

**Polymorph**: These rules are for spells of the polymorph subschool, such as [[rangoric-srd/spells/Alter Self|alter self]], [[rangoric-srd/spells/Beast Shape I|beast shape]], [[rangoric-srd/spells/Elemental Body I|elemental body]], [[rangoric-srd/spells/Form of the Dragon I|form of the dragon]], [[rangoric-srd/spells/Polymorph|polymorph]] and [[rangoric-srd/spells/Shapechange|shapechange]]. They are also for the abilities that function as one, such as [[rangoric-srd/monsters/abilities/Change Shape|change shape]] and the druid’s [[rangoric-srd/classes/Druid#^druid-wild-shape|wild shape]]. Shape-changing spells outside the subschool (such as [[rangoric-srd/spells/Tree Shape|tree shape]]) and spells that grant a template (such as [[rangoric-srd/spells/Feyform|feyform]]) work as each one says. ^polymorph

A polymorph spell transforms your physical body to take on the shape of another creature. While these spells make you appear to be the creature, granting you a +10 bonus on Imitation checks, they do not grant you all of the abilities and powers of the creature. Each polymorph spell allows you to assume the form of a creature of a specific type, granting you a number of bonuses to your ability scores and a bonus to your natural armor. In addition, each polymorph spell can grant you a number of other benefits, including movement types, resistances, and senses. If the form you choose grants these benefits, or a greater ability of the same type, you gain the listed benefit. If the form grants a lesser ability of the same type, you gain the lesser ability instead. Your base speed changes to match that of the form you assume. If the form grants a swim or burrow speed, you maintain the ability to breathe if you are swimming or burrowing. The DC for any of these abilities equals your DC for the polymorph spell used to change you into that form.

In addition to these benefits, you gain any of the natural attacks of the base creature, including proficiency in those attacks. These attacks are based on your base attack bonus, modified by your Strength or Dexterity as appropriate, and use your Strength modifier for determining damage bonuses.

If a polymorph spell causes you to change size, apply the size modifiers appropriately, changing your armor class, attack bonus, Combat Maneuver Bonus, and Stealth modifiers. Your ability scores are not modified by this change unless noted by the spell.

Unless otherwise noted, polymorph spells cannot be used to change into specific individuals. Although many of the fine details can be controlled, your appearance is always that of a generic member of that creature's type. Polymorph spells cannot be used to assume the form of a creature with a template or an advanced version of a creature.

When you cast a polymorph spell that changes you into a creature of the animal, dragon, elemental, magical beast, plant, or vermin type, all of your gear melds into your body. Items that provide constant bonuses and do not need to be activated continue to function while melded in this way (with the exception of armor and shield bonuses, which cease to function). Items that require activation cannot be used while you maintain that form. While in such a form, you cannot cast any spells that require material components (unless you have the Eschew Materials or Natural Spell feat), and can only cast spells with somatic or verbal components if the form you choose has the capability to make such movements or speak, such as a dragon. Other polymorph spells might be subject to this restriction as well, if they change you into a form that is unlike your original form (subject to GM discretion). If your new form does not cause your equipment to meld into your form, the equipment resizes to match your new size.

While under the effects of a polymorph spell, you lose all extraordinary and supernatural abilities that depend on your original form (such as keen senses, scent, and darkvision), as well as any natural attacks and movement types possessed by your original form. You also lose any class features that depend upon form, but those that allow you to add features (such as sorcerers that can grow claws) still function. While most of these should be obvious, the GM is the final arbiter of what abilities depend on form and are lost when a new form is assumed. Your new form might restore a number of these abilities if they are possessed by the new form.

You can only be affected by one polymorph spell at a time. If a new polymorph spell is cast on you (or you activate a polymorph effect, such as wild shape), you can decide whether or not to allow it to affect you, taking the place of the old spell. In addition, other spells that change your size have no effect on you while you are under the effects of a polymorph spell.

If a polymorph spell is cast on a creature that is smaller than Small or larger than Medium, first adjust its ability scores to one of these two sizes using the following table before applying the bonuses granted by the polymorph spell.

| Creature's Original Size | Str | Dex | Con | Adjusted Size |
| ------------------------ | --- | --- | --- | ------------- |
| Fine                     | +6  | –6  | —   | Small         |
| Diminutive               | +6  | –4  | —   | Small         |
| Tiny                     | +4  | –2  | —   | Small         |
| Large                    | –4  | +2  | –2  | Medium        |
| Huge                     | –8  | +4  | –4  | Medium        |
| Gargantuan               | –12 | +4  | –6  | Medium        |
| Colossal                 | –16 | +4  | –8  | Medium        |
