# RC Ferry on a Bambu Lab X2D

> Checked on the computer only. Nothing here has been sliced or printed yet.

The hull prints in **4 pieces instead of 5**. Files: [`models/rc-ferry-rev-A-print-parts-x2d.zip`](../models/rc-ferry-rev-A-print-parts-x2d.zip).

| | 220 mm printer | X2D |
|---|---|---|
| Hull pieces | 5 | 4 |
| Print files | 39 | 34 |
| Tallest hull piece | 200 mm | 248 mm |
| Estimated weight | 4.20 kg | 4.19 kg |
| Trim at rest | level within 0.1 degree | 0.3 degree bow down |

![Hull sections, cabin and roof](view-exploded-x2d.png)

## What changed

- Joints sit 232, 472 and 720 mm from the stern.
- Joint ring 1 is one piece instead of four. There are three inner rings plus the stern ring.
- The batteries sit 31 mm further forward and the shaft bulkhead 13 mm further forward, to clear the new ring.
- Everything else matches the standard version. Do not mix hull pieces, rings, battery trays, bulkhead or electronics tray between the two sets.

Hull pieces stand on end. They are tall and narrow at the base, so use a brim. The widest is 207 mm.

Checked: no collisions, every file is a sealed solid and fits, and it still rights itself from 5 to 75 degrees of roll.

## Printing on the X2D

- Start from Bambu Studio's own profile for your exact filament. We have not tested any settings, so we list none.
- Use the heated chamber for ASA and ABS. Leave it off for PLA and LW-PLA, and follow the filament maker for PETG.
- The full 256 x 256 x 260 mm is for the main nozzle on its own. With both nozzles the width drops to about 235 mm.

## Build it yourself

```
cd cad
PRINTER=x2d python build.py
PRINTER=x2d python check.py hit
PRINTER=x2d python export.py
```

Without `PRINTER=x2d` you get the standard 220 mm version, unchanged.
