---
srd-type: "overview"
section: "Actions"
status: draft
pi-review: 2026-10-31
cards:
  - id: query-first-aid # a First Aid check's bonus: the better of Fieldcraft and Medicine, as either can make it
    name: "First Aid"
    tags: [query]
    steps:
      - add-query: query-skill-medicine
      - subtract-query: query-skill-fieldcraft
      - at-least: 0
      - add-query: query-skill-fieldcraft
  - id: action-stop-bleeding # "Bleeding can be stopped by a DC 15 Fieldcraft or Medicine check" (rules/conditions/Bleed (Condition))
    name: "Stop Bleeding"
    tags: [action, provokes]
    action-type: standard
    target-prerequisites:
      - query: query-bleed-damage
        minimum: 1
    do:
      - id: first-aid
        check: query-first-aid
        dc: 15
    apply:
      - remove-card: bleeding
        made-by: anyone
        on-success: first-aid
---

# First Aid

The First Aid actions (tag _first-aid_) keep people alive and help them recover. Either [[rangoric-srd/skills/Fieldcraft|Fieldcraft]] or [[rangoric-srd/skills/Medicine|Medicine]] can make the check, so a ranger and a doctor can both stop someone bleeding out. Fieldcraft checks use Wisdom and Medicine checks use Intelligence.

| Action                                                            | Takes                                                         | DC                                  |
| ----------------------------------------------------------------- | ------------------------------------------------------------- | ----------------------------------- |
| [[rangoric-srd/actions/Stabilize (Action)\|Stabilize]]            | Standard action                                               | 15                                  |
| [[rangoric-srd/actions/Long-Term Care\|Long-Term Care]]           | 8 hours of light activity                                     | 15                                  |
| [[rangoric-srd/actions/Treat Deadly Wounds\|Treat Deadly Wounds]] | 1 hour                                                        | 20                                  |
| [[rangoric-srd/actions/Treat Wound\|Treat Wound]]                 | Standard action (10 minutes for spike growth or spike stones) | 15 or 10 + the spell’s attack bonus |
| [[rangoric-srd/actions/Treat Poison\|Treat Poison]]               | Standard action                                               | 10 + the poison’s attack bonus      |
| [[rangoric-srd/actions/Treat Disease\|Treat Disease]]             | 10 minutes                                                    | 10 + the disease’s attack bonus     |
| [[rangoric-srd/actions/Quicken Recovery\|Quicken Recovery]]       | 1 hour                                                        | 50                                  |
| [[rangoric-srd/actions/Perfect Recovery\|Perfect Recovery]]       | 1 hour                                                        | 100                                 |

**Try Again**: Varies. Generally, you can’t try again without proof that the first check failed. You can always try again to stabilize someone who is still alive.

**Tools**: A [[rangoric-srd/equipment/gear/Healer's Kit|healer’s kit]] gives a +2 circumstance bonus on First Aid checks.

Medicine has more uses of its own, such as restoring hit points and surgery; see the skill.
