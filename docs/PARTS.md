# Parts, print settings and shopping list

Numbers match the labels in the 3D design. Files are in [`design/`](../design), each ending in `.part.txt`. Everything is PLA at a 0.2 mm layer height. Weights are slicer-style estimates.

## Print these first

| # | Test piece | File | What it tells you |
|---|---|---|---|
| 45 | Dowel size plate | `calibration_plate` | Which dowels are in range |
| 46 | Leg fit test piece | `socket_coupon` | Dowel socket, tray slot, drawer lane, riser pocket and key groove |
| 48 | Riser peg, drawer edge, short join key | `riser_peg`, `fit_tester`, `join_key` | The clicks, tried in 46 |
| 47 | Twist key test pad | `key_test` | The twist key's hold |
| 49 | Cover fit test piece | `cover_test` | How tightly a top cover grips |
| 11 | End cap with its wedge | `end_cap`, `dowel_wedge` | The wedge's grip |

## The shelf

| # | Part | File | Walls | Infill | About |
|---|---|---|---|---|---|
| 1 | End leg | `end_leg` | 4 | 20% | 181 g |
| 2 | Middle leg | `middle_leg` | 9 | 34% | 262 g |
| 3 | Locking wedge, 12.2 mm (end leg) or 6 mm (middle leg) | `dowel_wedge` | 5 | 100% | 3 g or less |
| 4 | Top cover | `cover` | 4 | 10% | 124 g |
| 5 | Sliding tray | `tray` | 3 | 30% | 94 g |
| 6 | Drawer | `drawer` | 3 | 15% | 164 g |
| 7 | Hanging wall, and its wedge bar | `hanging_wall`, `wall_bar` | 2, 5 | 8%, 100% | 92 g, 12 g |
| 8 | Back plate, 151.4 mm | `back_plate` | 3 | 15% | 83 g |
| 8 | Back plate strip, one per riser | `back_strip` | 3 | 15% | |
| 9 | Tray post | `tray_post` | 3 | 10% | 40 g |
| 10 | Leg riser, end or middle | `leg_riser`, `middle_riser` | 2 | 10% | 30 g, 32 g |
| 10 | Riser peg, three per riser | `riser_peg` | 6 | 100% | |
| 11 | End cap | `end_cap` | 2 | 10% | 14 g |
| 50 | End cover (left and right are mirrored) | `end_cover` | 2 | 15% | 47 g |
| 51 | Join key, 90 mm (two) and 50 mm (one) per joint | `join_key` | 5 | 100% | |

**For the basic shelf:** 2 end legs, 1 middle leg, 6 long wedges, 6 short wedges, 2 end covers, and the covers, trays, drawers and back plates you want.

## Corners and joining dowels

| # | Part | File | Walls | Infill |
|---|---|---|---|---|
| 13 | Corner top, 30 to 90 degrees | `corner_top` | 4 | 22% |
| 13 | Corner post | `corner_post` | 4 | 20% |
| 14 | Space-saving corner (mirror it for a right end) | `tight_corner` | 3 | 18% |
| 52 | Dowel joiner | `dowel_joiner` | 5 | 100% |
| 53 | Joiner wedge, two per joiner | `joiner_wedge` | 5 | 100% |

Use a middle leg to join dowels wherever one can stand. The joiner is only for places that must stay open, with no more than 10 kg spread over 762 mm.

## Add-ons

| # | Part | File | Walls | Infill |
|---|---|---|---|---|
| 12 | Twist key, holds most add-ons on the dowels | `twist_key` | 5 | 100% |
| 21 | Can holder | `can_holder`, `drink_body` | 3 | 10% |
| 22 | Coaster | `coaster`, `drink_body` | 3 | 10% |
| 23 | Glasses stand | `glasses_stand` | 3 | 10% |
| 25 | Watch stand | `watch_stand` | 3 | 10% |
| 26 | Gridfinity top, and four clips | `grid_top`, `grid_clip` | 3, 4 | 15%, 100% |
| 27 | Phone and tablet holder | `phone_holder` | 3 | 10% |
| 35 | Speaker rail, two per speaker | `speaker_rail` | 2 | 10% |
| 56 | Wireless charger dock | `charger_dock` | 2 | 10% |
| 39 | Dowel clamp, two halves | `dowel_clamp` | 6 | 60% |
| 40 | Desk clamp, and its pad | `desk_clamp`, `clamp_pad` | 6, 5 | 50%, 100% |
| 42 | Cable clip | `cable_clip` | 5 | 100% |
| 43 | Cable organizer | `cable_comb` | 5 | 60% |
| 44 | Cable duct | `cable_duct` | 3 | 10% |

## Laptop parts

| # | Part | File | Walls | Infill | About |
|---|---|---|---|---|---|
| 54 | Laptop stand: platform | `laptop_platform` | 3 | 15% | 107 g |
| 54 | Arm (two) | `laptop_arm` | 6 | 40% | 102 g each |
| 54 | Pin (two) | `laptop_pin` | 5 | 100% | 5 g each |
| 54 | Foot (two) | `laptop_foot` | 3 | 20% | 16 g each |
| 55 | Under-shelf bracket (two, with four twist keys) | `laptop_hanger` | 3 | 15% | 29 g each |

![Laptop stand from above and below](../pictures/laptop_stand.png)

- **Sizes:** one stand suits a 311 x 220 mm and a 340 x 238 mm laptop.
- **Keep both feet on** unless the shelf is clamped to the desk. By hand calculation, a light shelf without them could tip from about 1 kg pressed on the laptop's front edge. On risers, set `lift` in `laptop_foot`.
- **Brackets** need an 18 in section with no drawer, tray, hanging wall or back plate in it.
- **Charger dock:** measure the charger's foot and set `foot_w` and `foot_d` before printing.
- `laptop`, `laptop_closed` and `speaker` are stand-ins for the picture. Don't print them.

## Shopping list

| Item | Amount | For |
|---|---|---|
| 22 mm wooden dowel, 18 in (457 mm) | 6 | The long section, uncut |
| 22 mm wooden dowel, 12 in (305 mm) | 6 | The short section, cut to 176.9 mm |
| PLA filament | about 0.9 kg for the legs, wedges and end covers; more for covers, trays and drawers | |
| 10 mm stick-on rubber feet | 2 per leg, 4 per laptop stand, 2 per speaker rail, 2 per laptop bracket | Stops sliding |
| M6 x 40 thumb screw and M6 nut | 1 each | Desk clamp only |
| 1/4-20 hex bolts | 2 per clamp, one long enough for what you mount | Dowel clamp only |
| Cork disc, 90 mm across, 3 mm thick | 1 | Coaster; PLA softens under hot drinks |

**Tools:** a hand saw, a flat screwdriver for lifting out wedges and keys, sandpaper, and a 3D printer. A 256 mm bed fits every part. The 90 degree corner top doesn't lie square on a 220 mm bed.
