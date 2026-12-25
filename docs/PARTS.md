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
| 35 | Speaker stand, one per speaker | `speaker_stand` | 2 | 10% |
| 39 | Dowel clamp, two halves | `dowel_clamp` | 6 | 60% |
| 40 | Desk clamp, and its pad | `desk_clamp`, `clamp_pad` | 6, 5 | 50%, 100% |
| 42 | Cable clip | `cable_clip` | 5 | 100% |
| 43 | Cable organizer | `cable_comb` | 5 | 60% |
| 44 | Cable duct | `cable_duct` | 3 | 10% |

## Laptop parts

Weights are PLA per piece, plus any supports.

**Laptop mount on the shelf (54)**

| Part | File | Walls | Infill | About |
|---|---|---|---|---|
| Platform, an open X (prints top face down) | `laptop_platform` | 3 | 25% | 63 g |
| Front lips (two), glued into the platform's slots | `laptop_lip` | 3 | 25% | 1 g each |
| Head under the platform, sets the 22 degree slope | `laptop_head` | 2 | 10% | 34 g |
| Sliding plate with a turntable top | `laptop_slide` | 3 | 12% | 42 g |
| Short clamp bars under the dowels (two) | `laptop_bar` | 3 | 20% | 6 g each |
| Knobs (four) | `laptop_knob` | 3 | 25% | 2 g each |
| Desk hook at the back, and its pad | `laptop_hold`, `clamp_pad` (18 mm across) | 5 | 40%, 100% | 36 g, 3 g |

![Laptop mount from four sides](../pictures/laptop_stand.png)

- **Weight:** about 200 g of PLA for the whole mount, down from 705 g.
- **Made for:** a 2 kg laptop resting on it, plus typing and resting hands, about 5 kg in all for an hour. **Don't lean on it.** The platform is only just at the safety target with the laptop resting for years, and only when the laptop sits centred on all four arms.
- **How it holds:** the sliding plate lies on top of four dowels, and two short bars clamp up under them. Nothing reaches down to the desk at the front.
- **Desk hook:** it stops the back of the shelf lifting when someone leans on the laptop. Turn its knob until the pad touches the desk, then a quarter turn more. Wound hard and left for months, the plastic would slowly give. It is drawn for a 25 mm desk: set `desk` in `laptop_hold` to yours.
- **Moves:** it slides 40 mm and turns on a turntable. Loosen the two slide knobs to slide it, and the middle knob to turn it. Snug the slide knobs now and then. The slope is fixed at 22 degrees.
- **Sizes:** one mount suits a 311 x 220 mm and a 340 x 238 mm laptop.

**Speaker stand (35)**

![Speaker stand](../pictures/speaker_stand.png)
![Speaker stand without the speaker](../pictures/speaker_stand_bare.png)

- One piece per speaker, about 181 g: a honeycomb inside, a closed sloped deck under the whole speaker, and hexagon windows in the walls. It prints standing as used.
- It tips the speaker back 10 degrees so the tweeter points at your ears. The tilt and the pads are what help the sound; don't expect the honeycomb to change it.
- The speaker's front sits level with the stand's front, so the stand's top doesn't bounce sound. Leave about 10 cm behind a rear bass port.
- `speaker_deep` is 197.5 mm, for the active Edifier MR4. Print the passive one's stand with 184 mm. `back_h` raises the speaker.

**Under the shelf (55): two ways to hold a closed laptop**

| Part | File | Walls | Infill | About |
|---|---|---|---|---|
| Hanging bracket (two, with four twist keys) | `laptop_hanger` | 3 | 15% | 29 g each |
| Leg-clamped bracket (two, one mirrored, with two knobs) | `laptop_leg_clamp` | 4 | 30% | 114 g each |

![Leg-clamped brackets](../pictures/laptop_leg_brackets.png)

- **Hanging brackets** slide along the dowels to fit either laptop.
- **Leg brackets** hook into the legs' tray slots, which carry the weight, and a screw holds each one on. They are drawn for a 340 mm laptop: set `laptop_wide` to 311 mm before printing for the smaller one, and read the strength note in [`COMPONENT_PLAN.md`](../COMPONENT_PLAN.md). They use tray slots 2 to 4.
- Both need an 18 in section with no drawer, tray, hanging wall or back plate in it.

- `laptop`, `laptop_closed` and `speaker` are stand-ins for the picture. Don't print them.

## Shopping list

| Item | Amount | For |
|---|---|---|
| 22 mm wooden dowel, 18 in (457 mm) | 6 | The long section, uncut |
| 22 mm wooden dowel, 12 in (305 mm) | 6 | The short section, cut to 176.9 mm |
| PLA filament | about 0.9 kg for the legs, wedges and end covers; more for covers, trays and drawers | |
| 10 mm stick-on rubber feet | 2 per leg, 4 per laptop mount, 2 per laptop bracket | Stops sliding |
| M6 hex bolts | two 40 mm, one 35 mm, one 20 mm | Laptop mount and its desk hook |
| M6 nuts and washers | 4 nuts, 3 washers | Laptop mount |
| 3 x 16 mm countersunk screws | 4 | Laptop platform to its head |
| Glue | a few drops | Laptop front lips |
| M6 x 30 hex bolts and nuts | 2 each | Leg-clamped brackets only |
| 20 mm soft pads, and 2 mm cork or foam strips 10 mm wide | 4 pads and 2 strips per speaker stand | Speaker stand |
| M6 x 40 thumb screw and M6 nut | 1 each | Desk clamp only |
| 1/4-20 hex bolts | 2 per clamp, one long enough for what you mount | Dowel clamp only |
| Cork disc, 90 mm across, 3 mm thick | 1 | Coaster; PLA softens under hot drinks |

**Tools:** a hand saw, a flat screwdriver for lifting out wedges and keys, sandpaper, and a 3D printer. A 256 mm bed fits every part. The 90 degree corner top doesn't lie square on a 220 mm bed.
