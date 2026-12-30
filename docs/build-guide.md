# Triple-motor RC ferry, rev A

Original 3D-printable design in the style of the RC Boat Batam three-motor ferry. The shape and layout follow what the videos show. All dimensions are mine, because the videos give none. **Concept: checked on the computer, not yet sliced, printed or floated.**

## Size and float estimates

| | Rev A |
|---|---|
| Length | 960 mm overall, 900 mm hull |
| Width | 207 mm |
| Weight ready to run | about 4.2 kg (estimate) |
| Depth in water | about 45 mm at the keel, leaving about 47 mm of side above water |
| Resting trim | level within 0.1 degree |
| Roll | self-rights in every angle checked, 5 to 75 degrees, while no water gets in |

The cabin windows are open, so fit clear plastic behind them. Without it the boat will flood if it rolls.

## Print settings (Flashforge Adventurer 5M, 0.4 mm nozzle)

File names start with the filament to use. Every file is already turned the right way up.

| Parts | Filament | Estimate | Settings |
|---|---|---|---|
| Hull, transom, stern deck | Haze grey PETG | 1.3 kg | 3 walls, 15% infill, 0.2 mm layers |
| Mounts, rings, rudders, trays, stand, mast | Copper PETG | 0.4 kg | 3 walls, 40% infill |
| Cabins, wheelhouse, roofs | Haze grey LW-PLA | 0.25 kg | 2 walls, 15% infill |

- Do not use LW-PLA for the hull. Foamed plastic is weaker and can soak up water.
- Use a brim on the five hull pieces. The widest is 207 mm on a 220 mm bed, so keep the brim at 5 mm or less.
- Check the slicer preview for bridges at the windows, battery tray ends and stern deck slots.
- Print `motor_mount_port` first and check it against a real motor.

## Parts to buy

| Qty | Part | Needs to match |
|---|---|---|
| 3 | 550 brushed motors | 36 mm can, 57 mm long, 3.17 mm shaft, M3 holes 25 mm apart, 18 turns or more on 3S |
| 3 | Hobbywing QuicRun 1060 speed controllers | one per motor |
| 2 | 4 mm shafts, 290 mm, with 8 mm x 240 mm tubes | outer motors |
| 1 | 4 mm shaft, 350 mm, with 8 mm x 300 mm tube | centre motor |
| 3 | 3.17 mm to 4 mm couplers | up to 19 mm diameter, 25 mm long |
| 3 | 36 mm three-blade propellers for 4 mm shaft | one opposite-hand for the port side |
| 3 | Copper cooling coils for 36 mm motors | up to 42 mm outside diameter |
| 1 | Standard-size waterproof servo | about 41 x 20 mm body |
| 2 | 3S LiPo packs | no larger than 139 x 24 x 44 mm each |
| 1 | FlySky FS-i6 and FS-iA6B receiver | same radio family as the video |
| 2 | 4 mm rudder rods, 86 mm, with 6 mm x 4 mm tubes | |
| - | 2 mm pushrods, M3 screws, silicone hose, epoxy, marine grease, foam | |

## Assembly order

1. Dry-fit the five hull pieces with the joint rings. Glue with epoxy, clamp straight, and let it cure.
2. Coat the inside with thin epoxy, adding light glass cloth over the joints. This is what makes it reliably watertight.
3. Slide in the shaft tubes and line up the motors with the shafts **before** gluing the mounts. A bent line eats couplers and power.
4. Glue in the shaft bulkhead, rudder blocks, servo mount, battery trays and electronics tray.
5. Glue on the transom. Screw the stern deck down with six M3 screws so you can still reach the rudders.
6. Glue the cabin set into one lift-off lid. Four M3 side screws hold it over the raised edge.
7. Pack about 2 litres of closed-cell foam into the empty front bay and sides so a swamped boat should stay afloat. This is an estimate, so test it in shallow water.
8. Drill the cooling water inlets and outlets to suit your hoses. They are not modelled.

## Wiring

- Battery packs in parallel: same model, same charge level before connecting. Put a fuse on each pack.
- One throttle channel through a Y-lead to all three speed controllers. Leave the red wire connected on **one** controller only.
- Steering servo on a second channel.
- The video runs two motors from one controller. One each is the safer choice, because Hobbywing publishes no two-motor rating that I found.
- Set the radio so throttle goes to stop if the signal is lost, then test it on the stand.

## First tests

1. Float it in a bath without electronics and look for leaks for 30 minutes.
2. Add the electronics and slide or shim weight until it sits level.
3. Run each motor briefly on the stand. Keep hands clear of the propellers.
4. Do short runs, then check motor and mount heat. PETG softens at around 80 C, so switch to metal 550 mounts if they get hot.

## Checks done

- 0 collisions between the printed parts and the modelled motors, shafts, batteries and electronics.
- All 39 print files are sealed solids and fit a 220 mm bed.
- Not checked: strength, slicing, leaks, cooling, speed, run time, handling.

## Sources (checked 29 December 2026)

- Reference build: https://www.youtube.com/shorts/3jlhBS-gbN0
- What appears to be the same boat with its cabin on: https://www.youtube.com/shorts/9MMcHsf0pVo
- Speed controller limits: http://www.hobbywing.com/en/products/quicrun-wp-1060-brushed55
- 290 mm shaft and 240 mm tube (search summary only): https://www.tecnimodel.com/en/sealed-shafts/1967-o4mm-recut-shaft-290mm-and-o8mm-tube-240mm-sealed-and-maintenance-free.html
- 550 motor size (search summary only): https://www.walmart.com/ip/5584052425
- Receiver size (search summary only): https://originhobbies.com/wp-content/uploads/2025/11/FS-iA6B-User-manual-20240327.pdf
