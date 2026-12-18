---
srd-type: "gear"
section: "Equipment"
gear-type: "adventuring gear"
price: "2 gp"
weight: "2 lb."
status: draft
pi-review: 2026-11-17
tags: [item]
cards:
  - id: backpack
    name: "Backpack"
    tags: [item, gear]
    applies-to-parent: false
    settable-values: [size]
    weight: 20
    cost: 200
    decks:
      - id: inventory
        name: "Inventory"
        capacity:
          - tag: item
            value: query-container-room
            query-params:
              room: 10
            about: holder
---

# Backpack

This leather knapsack has one large pocket that closes with a buckled strap and holds about 2 cubic feet of material. Some may have one or more smaller pockets on the sides.

Price 2 gp; Weight 2 lb. (empty; [[rangoric-srd/equipment/Equipment Goods and Services#Weights|less for Small characters]]).
