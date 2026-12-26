# Desk shelf component plan

The design notes: what each part does, the reasons behind it, and the strength results. Nothing has been printed yet.

## Laptop and speaker parts (25 December 2026)

All estimates; nothing has been printed.

**Read this first.** The design tool was updated on 25 December 2026. It now rates a lasting load as a 10-year load, which is much harsher. The figures in this section were worked out with it. The tool was updated again after that, and on 26 December every printed part was stress tested again with it (see the next heading). All 30 saved tests pass their targets. Factors elsewhere in this file are from before the first update.

### Full stress test (26 December)

Changes, 83 g more filament in all (target 2):

| Part | Factor | Change |
|---|---|---|
| Laptop slide plate, hands on a slid-out laptop | 1.51 to 2.09 | braces run into the ring, taller ribs, 25% infill, 87 to 111 g |
| Corner top, three loads | 1.51-1.76 to at least 2.08 | 32% infill, 6 mm skin; 426 g at 90 degrees, 227 g at 45 |
| Space-saving corner, 7.5 kg for 10 years | 1.94 to 2.10 | hook 1 mm bigger |
| Drawer | open with a 2 kg hand 1.94 to 2.03 | stop tongue's slit raised 1.5 mm |

Cases that fall short:

| Case | Factor |
|---|---|
| Full drawer (3 kg), if the rails bear on the slot sides and not on their edges | 1.76 to 1.81 (rough). The saved test, on the edges, gives 2.02 |
| 5 kg hand on an open drawer | 0.98 to 1.13: it may break |
| Desk hook wound to 50 N and left for 10 years | 1.53 |
| End leg wedges at 40 kg per leg for 10 years | 1.86 (2.03 at 30 kg) |
| End riser at 30 kg for 10 years | 1.91 (about 2 at 28 kg) |
| Corner post at 40 kg | 1.44 (3.84 at 15 kg) |
| Space-saving corner at 10 kg for 10 years | 1.67 to 1.84 |
| Leg bracket, front post off the desk, all 2 kg on one spot | 1.08 to 2.08 |

With a post off the desk and half a laptop on each bracket, every case passes (2.56 to 5.07). The leg bracket was tested at slot heights 2, 3 and 4; with both posts down it gives at least 2.10.

The tool can't test the cable comb, the Gridfinity top and its clips, the fit test pieces, heat, repeated or sudden loads, metal screws, screw creep or print quality. The main assembly shows no clash at the eight pose extremes checked; the full build still warns of 0.58 mm key press-fit overlaps and a closed cavity in the end leg.

### Parts strengthened after the first tool update

Target 2:

| Part | Factor | Weight | Change |
|---|---|---|---|
| Hanging under-shelf bracket | 1.07 to 2.24 | 29 to 31 g | prints standing on one end, 20% infill |
| Dowel joiner | 1.07 to 2.09 | 112 to 153 g | taller, deeper, wider |
| End leg | 1.19 to 2.03 | 181 to 211 g | 5 walls, 22% infill, small hidden holes |
| Middle leg | 1.58 to 2.01 | 262 to 297 g | 17 walls, 36% infill |
| Hanging wall | 1.5 to 2.1 | 92 to 97 g | 3 walls, 5% infill |
| Full drawer (rough) | 1.7 to 2.06 | 164 g | wider webs between the holes |
| Top cover | 1.99 to 2.37 | 124 g | 2.1 mm skin |
| Tray | 2.14 to 2.52, sag 2.42 to 1.93 mm | 94 to 97 g | 7.6 mm thick, 20% infill |

The joiner wedges and middle-leg wedges changed shape too. Estimates for the legs and joiner swung by about 0.2 between similar settings, so margins near 2.0 are thin.

- **Laptop mount (54):** an open X platform turning on a sliding plate with a 10 degree wedge ring, screw clamps round the dowels and a thin desk hook. About 255 g of PLA, 100 mm of travel.
  - **Factors:** platform 2.68 resting, 6.31 with hands on it; slide plate 2.55 slid out, 2.09 with hands on it; desk hook 2.23; knobs 2.31.
- **Speaker stand (35):** a thick frame (227 g) turning on a clipped-in base (46 g), tipped back 10 degrees. Factor 5.9, against its target of 4. About 7 N at the top, front to back, tips it (rough hand calculation).
- **Under-shelf, leg clamped (55):** clamped to the legs with a screw, and standing on the desk on two posts under the laptop's feet, so the leg slots only locate it. Estimates, with 2 kg on one bracket:

| Case | 340 mm laptop | 311 mm laptop |
|---|---|---|
| All 2 kg on one spot mid-ledge, 10 years | 2.21 | 2.2 |
| Screw done up hard | 2.01 | 2.09 |

  With the laptop on both its feet, the 311 mm bracket gives 3.98. The posts have to touch the desk: if one misses, the slots take the weight again, and with all 2 kg on one spot that is below target (see above). The mid-ledge case is saved in `design/`.
- **Run on a copy, not among the 30 saved:** a monitor foot on the cover 5.32, leaning on the end of the cover 2.22, a leg stopping the drawer 4.14, lifting a riser peg 2.59, tray post 3.9, wall bar 4.41, joiner wedge 5.35 over 10 years, small holders and cable clips 4.8 or more.
- **Charger dock (56):** set aside. The square tray was drawn without seeing the charger and doesn't fit it.
- **Drawer (6):** honeycomb sides, 164 g.

## Lightened parts (25 December 2026)

This section replaces older weights, print settings and strength figures below. Current settings are in [`docs/PARTS.md`](docs/PARTS.md). Nothing has been printed, so all of these are estimates.

- **Filament:** the whole display went from about 9.9 kg to 8.35 kg, and a one-bay shelf (two end legs, two end covers, top cover, tray, drawer) from 1,059 g to 841 g.
- **New shapes:** the tray is 7 mm tall with 20 mm cells and a thin skin; the drawer has 1.6 mm walls and a 3.4 mm floor; the end cover is hollowed on its hidden side; the back plate is thinner. Everything else changed only in walls and infill.
- **Strength:** all 24 tests still reach the target of 2. The lowest are the dowel joiner over months 2.06, a tug on a chained shelf 2.07, a shove on the legs 2.10, the 45 degree corner 2.10 and the space-saving corner 2.16. A poorly printed end leg could break at about 0.7 times the tug load.
- **Not strength-tested:** the stands, holders, back plates, tray post, corner post, grid top and cable duct.
- **Tipping, by hand calculation:** the rubber feet moved from 75 to 95 mm off centre. With nothing on top, a single 6 in bay could still tip with about 2 kg in the open drawer, and the full display with 5 kg.

## Designed so far (24 December 2026)

All in the [3D design](https://claude.ai/artifact/V7AaEAKfXrHrZLTSQmBT8z), not in `src/` or `exports/`, which are now out of date.

- **Legs (1, 2):** 115.5 mm tall, 85 mm clear, 17 mm end sockets (dowels go in 16), 7 tray slots 4 mm deep and 10.2 mm apart (the lowest is 4 mm above the desk), seats for two 10 mm rubber feet. Three pockets underneath take the riser pegs.
- **End legs' outside:** a flat joint with three dovetail grooves. It takes either another end leg or an end cover. Turned down: arch lines, flutes, plain with dowel ends showing, open frame, one long fold.
- **End cover (50):** a plain 2.4 mm panel, about 57 g. Its rails slide into the two long grooves from the back until a bump drops into the short one. To take it off, pull its front edge out a little and slide it back. Left and right are mirrored prints. A setting makes it reach down over 1 to 4 risers.
- **Join key (51):** chains two shelves with their end legs back to back. Two 90 mm keys slide in from the back edge and one 50 mm key goes up from the foot. Each now clicks into notches at the end of its groove, and lies unbent once home. To take one out, turn a flat screwdriver in the wide spot of its slit, then pull. On a raised shelf, put the short key in before the risers.
- **Top cover (3):** a 2 mm skin level with the legs, on eight ribs that rest on all six dowels. 18 springy fingers squeeze every dowel. Print it top face down with 4 walls and 10% infill: about 125 g, down from 307 g. The old one was nearly solid at 60% infill, sized for 50 kg on a small spot with a dowel giving no support at all. To lift it off, push a flat screwdriver into the notches at its ends. Don't lift the shelf by a cover.
- **Tray (4):** clicks into the leg slots, so it needs no loose stops.
- **Drawer (30):** 48 mm high, in the lowest slot, so its floor glides 4 mm above the desk. It clicks shut, and now stops 150 mm out: a springy tongue in each side has a nub that runs in a lane in the leg. To take it out, squeeze both tongues inward. It needs a leg on both sides, so it can't go beside the hanging wall. On risers, keep an even number of slot steps, or the lanes don't line up.
- **Twist key:** replaces the snap-on TOP base. It drops between two dowels and turns 90 degrees to hook under both. Snap fingers looked too weak for tall stands by hand estimate.
- **Leg riser (9):** 20.4 mm each, which is two slot steps, with the same tray slots, so the drawer can still sit 4 mm above the desk on a raised shelf. End and middle legs have their own version. Three loose pegs join each riser to the part above it.
- **Cable clip (46), end cap (8):** one end cap design, for two dowels. It has a leg's own sockets and wedge, so it is also the wedge test print. A small pad tests the twist key.
- **Back plate (7):** full height, ending 2 mm above the desk. It snaps up between the two rearmost dowels and hangs flush at the back, 0.5 mm from the legs beside it. 151.4 mm fits a 6 in bay or the hanging wall's bay; two shorter ones fill the open left bay. A shorter drop is still a setting. For each riser, one 20.4 mm strip slides into the groove along the plate's lower edge. Under the hanging wall a 19 mm wide opening is left, which can pass cables. A twist key can't share the rear gap.
- **Test prints:** leg fit piece (46: one dowel socket, tray slot, drawer lane, riser pocket, join groove) and what goes in it (48: a riser peg, a 60 mm piece of drawer edge with both its clicks, a 50 mm join key). Also the cover fit piece, dowel size plate (45), twist key pad, and the end cap with its wedge.
- **Hanging wall (6):** now has 5 real tray slots per side, level with the legs'. Five solid fingers pass up between the dowels, and a wedge bar pushed in from the front rests on all six dowels and holds the wall. This replaced snap fingers that could have let go at around 2 kg.
- **On the twist key:** can holder (40), coaster (41), glasses stand (42), watch stand (18), phone and tablet holder (15), speaker stand (26). One key each.
- **Gridfinity top (36):** an open 4.5 mm grid for 3 x 4 bins. It lies on a normal top cover and is held by four small clips, so there is no separate Gridfinity cover any more. The bins stand on the cover itself.
- **Other add-ons:** tray post (5), cable organizer (45, four slots), cable duct (47).
- **Device holders, at typical sizes until yours are known:** phone and tablet holder (15), speaker stand (26).
- **Mounts:** dowel clamp (38), desk clamp (10). Bolts to buy: a 1/4-20 hex bolt for 38; an M6 x 40 thumb screw and M6 nut for 10.
- **Dowel locking:** printed wedges pressed in from the top of the leg, each between two dowels, with fine ridges. Each wedge pushes its two dowels into seats in the sockets, so dowels from 21.5 to 22.5 mm all hold; see "Dowels that differ" below. Take one out with a flat screwdriver, prying from the top or pushing up through the opening on the leg's inner face. Two end legs and one middle leg need 6 long wedges (12.2 mm) and 6 short ones (6 mm). Also used on the corners and the end cap (a three-dowel cap has two wedges on its middle dowel).
- **Print settings that matter:** end leg 4 walls, 30% infill; middle leg 6 walls, 50%; end cap 4 walls, 40%; risers 4 walls, 40%. With 3 walls and 20%, an end leg on three risers fell just short of the strength target.
- **Corners:** all three are shown put together in the design. The corner top (11), 90 and 45 degrees there and adjustable from 30, has pegs that slide into two middle legs, whose wedges lock them. Its post now locks with a quarter turn, right under the rounded outer corner, so weight there shouldn't tip the shelf. Print the top with 4 walls and 40% infill. The space-saving corner (12) hooks under the second dowel, swings down over the front one and starts six new dowels. Its cut follows the leg's rounded front corner with an even 0.5 mm gap. The file fits the shelf's left end; mirror it in the slicer for the right end. About 215 g.
- **Simpler than first planned:** the speaker stand doesn't swivel.
- **Hot drinks:** PLA softens with heat, so use the coaster with a 90 mm, 3 mm thick cork disc.
- **Print bed:** everything fits 256 mm. The 90 degree corner top (226 x 226 mm) doesn't lie square on a 220 mm bed.
- **Checked on the computer:** no parts overlap at rest, the space-saving corner swings on without touching, and the legs slide onto the corner tops' pegs. A raised, chained shelf with wedges, riser pegs, back plate and strip fits too. Joined parts were also checked for gaps.
- **Cover fit, worked out:** the ribs touch the top of every dowel. Each inner finger pushes about 3 to 4 N, so the cover should take very roughly 100 N (10 kg) to press on in one go, less one side at a time, and 50 N (5 kg) to pull off. The fit simulator gave no usable force for these thin fingers, so print the cover fit test piece first.
- **Strength, simulated (2 or more is the target):** 24 tests, all at 2 or more; see the test tabs in the design. Joints pulled on directly: riser peg with full drawers hanging 2.5, long join key 3.1, short key 2.9, drawer yanked onto one stop 2.7 (100 N), its lane in the leg 4.2, open drawer 4.5, 5 kg on a tray for weeks 6.6, hanging wall 4.8. Chained legs: hanging off the joint 3.7, tugged and pushed sideways 2.3. A shove on an end leg on risers 2.4, on the riser itself 2.8. Covers 2.2 to 9.9, corners 2.7 to 3.3. Wedges pushing 150 N on every dowel for weeks: end leg 2.9, middle leg 2.1. Dowel joiner with the thickest dowels: 10 kg leaned on one joint 3.4, a 20 kg shelf for weeks with twice the even share on one joint 2.1. The end cap and the space-saving corner's holes have no wedge test of their own.
- **Not checked:** real prints. The click forces are simulated or worked out by hand, and can be off by half.
- **Still open:** your device sizes, and test prints.
- **Dowels:** the short ones are now cut to 176.9 mm; the 18 in ones stay uncut. Overall length is 647 mm (25.5 in) with both end covers.

## Joints between printed parts (24 December 2026)

Rule: a click lies unbent once home, because bent PLA relaxes. Sliding gaps are about 0.2 mm a side. Forces are for a usual printer; a tight one can jam, so try the test prints first.

| Joint | Held by | Click, in / out | Plastic stretch |
|---|---|---|---|
| Tray in leg slots | slots; click front to back. It pulls out on purpose, with no hard stop | about 3 to 5 N, by hand estimate | 0.5% |
| Drawer in leg slots | slots; the same click, plus the stop at 150 mm | stop: about 20 N to squeeze a tongue, by hand estimate | about 0.5% |
| Tray post | the trays' own clicks, one from each side | as the tray | 0.5% |
| Riser on leg | three pegs, a click at each end | 6 / 14 N a peg | 0.8% |
| Join keys | dovetail; click at the end | 31 / 100 N | 1.0% |
| End cover | dovetail rails; bump, freed by hand | 10 N / doesn't pull back out | 0.5% |
| Back plate on dowels | snap heads, 0.65 mm of play | not simulated | - |
| Back strip | legs on both sides. Under the hanging wall it can slide 19 mm but not drop | no click needed | - |
| Gridfinity clips | hook under the cover | about 8 N each | 1% |
| Cable duct in slots | hooks; click near the front, light | 1.1 / 1.3 N | small |
| Corner post | quarter turn; carries only its own weight when lifted | - | - |
| Corner pegs, end cap, legs on dowels, hanging wall | wedges. A click would be wrong: it can't take up real dowel sizes, a wedge can | friction | - |
| Clamp pad | must turn freely | - | - |

Take full drawers out before lifting a raised shelf: hung from its pegs it holds by a small margin (about 42 N against 33 N at a middle leg).

## Dowels that differ (24 December 2026)

Real dowels vary after sanding, and in length. The legs now take **21.5 to 22.5 mm, slightly oval ends included**, and up to **10 mm difference in length**, with no extra parts. All of this is worked out and simulated, not printed yet.

**Thickness.** Each socket is 22.9 mm wide, with two flats on the side away from the wedge. The wedge can slide sideways, so it settles between a thin and a thick dowel and presses both equally, into those flats. It stops 4.3 mm higher between two 22.5 mm dowels and 4.3 mm lower between two 21.5 mm ones.

| Option | Verdict |
|---|---|
| **Roomier socket with a seat, one wedge per pair** | Chosen: no extra pieces |
| One wedge per dowel, or two-part wedges | Twice the loose pieces for the same grip |
| Wedges in several sizes | Sorting and spares; one longer wedge covers the range |
| Printed sleeve on thin dowels | Six more pieces, and no help with thick dowels |

**How hard a leg is to pull off.** By hand calculation, with sanded wood on PLA gripping at 0.2 and each wedge pushed in with 10 kg:

| | Fresh | After months (grip down to a third) |
|---|---|---|
| Pulling a leg straight off, all six dowels | about 43 kg | about 14 kg |
| Knock along the dowels at the leg's foot before it starts to rock | about 7 kg | about 2.3 kg |

It is the same for thin, normal and thick dowels, since the wedge just travels further. With a 6 kg push it is about 26 and 9 kg. Beyond the knock figure the leg should only rock a few degrees in its sockets. The wedges are shallow enough to stay put (friction needs 0.14, we count on 0.2). Press them again after a few weeks.

**Length.** An end leg holds a dowel that is up to 10 mm shorter than the longest: it still goes in 7 mm, with about 3.6 mm of that against its wedge. A middle leg takes only about 1.5 mm. Left out: a thicker middle leg, spacers and a saw guide. Hiding the difference in the end legs does the same with no parts.

**Routine:**
1. Sort the dowels with the size plate (45). Good: goes into 22.6 but not into 21.4. Sand one that is too thick.
2. Stand the dowels on end on a table. If one is over 10 mm longer than the shortest, mark it at the shortest one's height and saw it.
3. Push every dowel fully into the middle leg and press its wedges in.
4. Push the end leg on until the longest dowel stops it, then press its wedges in.
5. A bay between two middle legs needs dowels within 1.5 mm, so trim those.

**What else changed**
- Dowel tops now sit within 0.35 mm of the drawn height. The cover's hollows are flatter, so it lies on the highest dowels. Under a cover, keep neighbours within 0.8 mm of each other.
- The hanging wall's cradles, the back plate, the space-saving corner and the dowel joiner have room for 22.5 mm. With thick dowels the wall's wedge bar stops up to 28 mm sooner; print it 0.3 mm thinner then.
- Put two ordinary dowels at the back. Between two thin ones a back plate hangs 2 to 3 mm lower and may rest on the desk; its "Snap head half width" goes up to 6.8.
- A twist key fits about 0.2 mm either side of 22. Its "Squeeze" setting covers the rest: -0.25 for 22.5 mm dowels, 0.75 for 21.5 mm.
- The card "Dowels that differ" shows it all in one leg.

## Joining dowels (24 December 2026)

**Use a middle leg wherever one can stand.** Join dowels only where the desk must stay open.

- **Dowel joiner (52) and joiner wedge (53):** a 160 mm sleeve, 32 mm wide, solid, about 110 g, printed upside down. Each dowel goes in 79 mm, to a middle wall, then a wedge pushed in below it takes out the play. No screws. It takes dowels from 21.5 to 22.5 mm. Six fit side by side, 1 mm apart. Six with wedges take about 720 g of PLA; one middle leg takes about 290 g plus its wedges.
- **What can't go over it:** top cover, Gridfinity top, back plate, hanging wall, twist keys (so nothing that stands on them) and dowel clips, for about 180 mm along the dowels (200 mm with the thickest) counting the wedges. Trays and drawers still pass below, with 4 mm to spare.

| 20 kg spread over a 762 mm (30 in) span, for months | Sag, estimate |
|---|---|
| Six unbroken dowels (not sold in your lengths) | 2.9 mm |
| Every dowel joined 12 + 18 in | 3.9 mm (3.4 to 5) |
| The same, wedges loose | about 5 mm more (scaled by hand for the roomier sleeve) |
| Middle leg at the joint | under 0.5 mm |

- **Staggering** (12 + 18 beside 18 + 12) hardly changes the sag, since every line still has a joint. It keeps the joints from being one weak line across, but leaves about 335 mm bare of covers in place of 180 mm.
- **Longest I'd accept:** a 762 mm (30 in) span with 10 kg spread out, about 2 mm of sag. Up to 15 kg on 600 mm. Don't join 18 + 18 in, and don't put a monitor or anyone's weight on it.
- **Assumed:** pine-like wood (stiffness 9 GPa, 1.6 times the sag over months), plus joint stiffness from the strength test, cut to a third over months. Not tested: creep of the wedges, knots in the dowel, knocks.

## For later (set aside 24 December 2026)

Not needed now, so they are out of the 3D preview, the labels and Try it. Their part files stay in the design, so any of them can come back. Nothing that stays depends on them.

| Part | File | When it comes back |
|---|---|---|
| Headphone stand (27/28) | `headphone_stand` | Its strength test was removed with it, so set that up again |
| Pencil cup (32) | `pencil_cup` | |
| Bookend (31) | `bookend` | |
| Sticky note tray (33) | `note_tray` | |
| Document holder (34/35) | `document_holder` | |
| Cup holder (39) | `cup_holder` | Shares `drink_body` with the can holder and coaster |
| Photo holder (44) | `photo_holder` | |
| LED light mount (43) | `light_mount` | |
| Camera thread mount (37) | `thread_mount`, `hex_bolt` | Needs a 1/4-20 hex bolt |
| Accessory rail and hook (16) | `accessory_rail`, `rail_hook` | Light things only, about 1 kg |
| Phone charger stand (13) and watch charger (14) | `charger_stand` | One file, two sizes. Measure your chargers |
| Earbud rest (17) | `earbud_rest` | Redesign for your own earbuds |
| Laptop wedges (19/20) | `wedge_stand` | Same file as the speaker stand, which stays |
| Upright laptop stand (21/22) | `laptop_dock` | |
| Front laptop rests with ties (23) | `front_rest`, `front_tie` | Stands on the desk, tied to the front dowel. Needs about 29 cm of desk in front, and doesn't work with the leg risers |
| Laptop bracket, hanging (24) | `laptop_hanger` | |
| Laptop bracket, leg (25) | `laptop_ledge` | |
| Controller stand (29) | `controller_stand` | Redesign |

Those that stand on the dowels need one or two twist keys each.

## Our shelf, the numbers every add-on depends on

| What | Size |
|---|---|
| Dowels | six, 22 mm diameter, 33 mm centre to centre |
| Gap between neighbouring dowels | 11 mm |
| Leg depth x thickness | 208.3 x 19.05 mm (8.2 x 0.75 in) |
| Leg height | 115.5 mm |
| Clear height under the dowels | 85 mm |
| Dowel tops below the leg tops | 8 mm |
| Cover bay | 152.4 mm (6 in) |
| Tray slots | 7 heights, 10.2 mm apart, 4 mm deep, from 4 mm above the desk |

## Five ways to attach things

Every part below uses one of these. We design and test each connection once, then reuse it.

| Code | Connection | Status |
|---|---|---|
| **TOP** | Twist key that hooks under 2 dowels (the cover just rests on them) | Designed, not printed |
| **HANG** | Split finger pushed up through the 11 mm gap | Back plate only, in the rear gap; the hanging wall now uses a wedge bar. Not printed |
| **SLOT** | Tab sliding into a leg's height slots, with a click | Designed (tray, drawer), not printed |
| **CLIP** | C-shaped clip around one dowel | Designed (cable clip), not printed |
| **DESK** | Touches or grips the desk itself | New |

## Components

Sizes marked * depend on something you own, so measure it before we model the part.

### Structure

| # | Part | Job | Look | Ours to start | Attach | Status |
|---|---|---|---|---|---|---|
| 1 | End leg | Holds the dowel ends | Rounded slab with horizontal grooves | 208.3 x 19.05 mm; 115.5 high; sockets 17 mm deep | - | Designed |
| 2 | Middle leg | Supports or joins dowels mid-span | Same slab; dowels run right through | Same; one version joins 12 and 18 in dowels, one lets them pass through | - | Built |
| 3 | Top cover | Flat surface over the dowels | Smooth plate, curved front and back edges, flush with legs | 152 mm wide | TOP | Built |
| 4 | Sub-shelf | Storage under the dowels | Thin ribbed tray | 152 mm bay, 202 deep, 8 thick; add a stop at each corner | SLOT | Built |
| 5 | Sub-shelf support | Joins two trays and props the seam | Slim round post under the tray | 16 mm post, cut to the slot height | DESK | New |
| 6 | Hanging wall | Holds a tray where there is no leg | Shorter leg hung from the dowels | 208.3 x 19.05 x 73.7 mm drop | HANG | Built |
| 7 | Back cover | Hides cables behind the shelf | Plain panel below the rear dowel | 151.4 x 94.4 x 2.4 mm, plus a 20.4 mm strip per riser | HANG | Designed |
| 8 | End cap | Finishes dowels cut short for a monitor arm | Short rounded bar across just the cut ends | 19.05 mm thick, 17 mm sockets, for 2 to 4 dowels | Push-on + wedge | Designed |
| 9 | Leg riser | Lifts the shelf | Slice of the leg's own shape under each leg | 20.4 mm each, stackable, with tray slots | Loose pegs | Designed |
| 10 | Desk clamp | Stops the shelf sliding | C-clamp with thumbscrew, side or rear | Jaw = desk thickness* + 10 mm | DESK | New |
| 11 | Corner system | Turns the shelf along an L-shaped desk | Wedge-shaped top between two legs | 45 and 90 first; likely split in two to print | Legs | New |
| 12 | Space-saving corner | Tight 90 degree turn | Flat plate; new dowels start at the front two | Grips 2 dowels, holds 6 | TOP | New |

A **dowel gap** for a monitor arm is a layout, not a part: cut the back two or three dowels, cap the cut ends (8), and keep every cut piece on two legs.

### Tech and charging

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 13 | Wireless charger mount | Holds a phone on a magnetic charger | Tilting disc on the front dowel | Pocket = charger diameter* + 0.4 mm; tilt 0-60 degrees | CLIP |
| 14 | Watch charger mount | Charges a watch | Low bridge with a raised puck | Pocket = puck* + 0.3 mm | TOP |
| 15 | Phone and tablet holder | Props a screen at an angle | Slotted plate on a wedge base | 14 mm lip gap; 70 mm (phone), 115 mm (tablet) wide | TOP |
| 16 | Accessory rail | Takes slide-on mounts | Flat bar under the front dowels | Our own rail, 100 mm long | HANG |
| 17 | Earbud charger | Rests an earbud case on a watch puck | Low saddle with a round pad | Pocket = your case* + 0.5 mm | TOP |
| 18 | Watch stand | Displays a watch | Small angled loop | 50 mm bar, 60 mm tall | TOP |

### Laptop

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 19 | Laptop stand, large | Raises an open laptop, turns | Four-armed platform on a turntable | Sized to your laptop*, arms print separately | TOP |
| 20 | Laptop stand, compact | Same, smaller laptops | Three-armed platform | Merge with 19: same hub, shorter arms | TOP |
| 21 | Vertical stand, front-facing | Stores a closed laptop upright | Row of rounded walls | Slot = laptop thickness* + 3 mm; 75 mm walls | TOP |
| 22 | Vertical stand, side-facing | Same, turned 90 degrees | Same | Merge with 21: one body, two bases | TOP |
| 23 | Front laptop stand | Holds a laptop low, in front | Open X-shaped platform reaching forward | Needs a desk clamp (10): it can tip the shelf | TOP |
| 24 | Laptop bracket, hanging | Stores a laptop under the dowels | L-shaped wall with a ledge; used in pairs | 40 mm ledge | HANG |
| 25 | Laptop bracket, leg | Other half of 24 | Ledge that slides into the leg | 40 mm ledge, any of our 6 heights | SLOT |

### Audio and gaming

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 26 | Speaker stand | Aims a small speaker | Tilted plate with a front lip, swivels | Speaker base* + 5 mm | TOP |
| 27 | Headphone stand, front | Hangs headphones facing you | Slim post with a curved saddle | 230 mm tall, 45 mm saddle | TOP |
| 28 | Headphone stand, side | Same, turned 90 degrees | Same | Merge with 27: one post, two bases | TOP |
| 29 | Controller mount | Holds 1 or 2 game controllers | Post with angled cradles | Cradle shaped to your controller* | TOP |

### Storage

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 30 | Drawers | Hidden storage under the dowels | Box with 1-3 drawers and small pulls | One drawer: 149 x 202 x 48 mm in the 6 in bay | SLOT |
| 31 | Bookend | Keeps books upright | Tapered open loop | 25 mm wide, 130 mm tall | TOP |
| 32 | Pencil cup | Holds pens | Plain round cup | 70 mm inside, 100 mm tall | TOP |
| 33 | Sticky note tray | Holds a notepad | Shallow square tray | 79 mm square pocket | TOP |
| 34 | Document holder, front | Sorts papers | Stepped, tilted dividers | 150 mm wide, 5 slots | TOP |
| 35 | Document holder, side | Same, turned 90 degrees | Same, level | Merge with 34: one body, two bases | TOP |
| 36 | Gridfinity top | Takes standard Gridfinity bins | Open grid that clips onto a normal top cover | 126 x 168 mm grid (3 x 4 of the open 42 mm standard) | Clips to 3 |

### Universal mounts

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 37 | Camera-thread mount | Takes a webcam arm or light | Small saddle with an upright screw | 1/4-20 nut trap | TOP |
| 38 | Pivoting thread mount | Same, turns around the dowel | Clamp on one dowel | 1/4-20, with a pinch screw | CLIP |

### Comfort

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 39 | Cup holder | Stops a mug tipping | Low open cup | 95 mm inside*, 45 mm tall, gap for the handle | TOP |
| 40 | Can holder | Holds a drink can | Narrow cup | 69 mm inside | TOP |
| 41 | Coaster | Protects the wood | Slotted disc | 95 mm, with a drip tray | TOP |
| 42 | Glasses stand | Rests glasses | Angled wedge for the nose bridge | 25 mm wide, 45 mm tall | TOP |
| 43 | Light mount | Aims a small LED puck | Tilted ring | Pocket = light diameter* + 0.4 mm | CLIP |
| 44 | Photo holder | Displays an instant photo | Small block with a slot | 2 mm slot, 15 degree lean | TOP |

### Cables

| # | Part | Job | Look | Ours to start | Attach |
|---|---|---|---|---|---|
| 45 | Cable organizer | Keeps charging plugs in reach | Comb hanging under the front dowel | 3 or 5 slots, 4.5 mm each | CLIP |
| 46 | Cable clip | Routes a cable along a dowel | Small open hook | 12 mm wide, 8 mm hook | CLIP |
| 47 | Cable duct | Hides cables along a leg | Slim covered channel | 20 x 15 mm channel | SLOT |

## Make it ours: what I'd improve

1. **One base, many tops.** Use the shared twist key for 14, 17, 18, 27-29, 31-33 and 37-44. One key design then fits every top.
2. **Lock the dowels in.** Deepen the end-leg sockets from 8.5 to 16 mm, leaving a 3 mm outer wall. Printed wedges lock them, with no screws.
3. **Drawers without a box.** Let a drawer slide straight into the legs' height slots. That saves the whole outer cubby's plastic and the drawer can sit at any height.
4. **Merge the twins.** 19+20, 21+22, 27+28 and 34+35 become one part each with a choice of base. That turns 47 parts into 43.
5. **Our own look.** New leg outline, groove pattern, front edge and tray pattern. This changes parts 1-7.
6. **Any length from short dowels.** Keep our joining middle leg; it suits 12 and 18 in dowels.
7. **Sizes as settings.** Bay width, height, dowel size and device size stay adjustable, so one file replaces a folder of sizes.

## Suggested build order

1. **Test prints:** the dowel-fit pieces, plus one TOP and one CLIP sample. Everything else depends on these fits.
2. **Structure:** our own look for 1-7, taller legs with deeper sockets, tray stops, rubber-foot recesses, and end cap (8).
3. **Quick wins on the shared base:** pencil cup (32), headphone stand (27), cable clip (46).
4. **Drawers** (30).
5. **Parts that fit your devices:** charger (13), phone holder (15), laptop stand (19 or 21).
6. **Only if you need them:** corners (11, 12), front laptop stand (23), accessory rail (16).
7. **Locking the dowels:** designed. Print the two-dowel test piece and one long wedge before any leg.

## What I need from you

- Which printer you have. The legs are 208 mm long, so a 256 mm bed fits every part.
- Which parts you want, by number.
- The look you like: keep the grooves, or something different?
- For the parts you pick: the size of your laptop, phone, charger, speaker or mug, and your desk's thickness.
