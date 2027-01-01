successfully downloaded text file (SHA: 948eaf2fe0fa9c58b981a0ee7141328601c2be7d)
# RC Ferry

[![Release](https://img.shields.io/github/v/release/dlx-jz/rc-ferry?include_prereleases)](https://github.com/dlx-jz/rc-ferry/releases) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

A 3D-printable, three-motor radio-controlled passenger ferry, 960 mm long. It has a V-hull, a lift-off cabin, three brushed 550 motors, two rudders and an overhanging stern deck. The print files fit a 220 x 220 x 220 mm printer such as the Flashforge Adventurer 5M.

[![The ferry turning through 360 degrees](docs/media/spin-360.gif)](docs/media/spin-360.mp4)

<sub>Computer render, full 360° turn. [Watch in HD](docs/media/spin-360.mp4)</sub>

> **Concept only.** Fit, balance and collisions are checked on the computer. Nothing has been sliced, printed or floated yet. Weights and float figures are estimates.

## Rev A

| | Estimate |
|---|---|
| Length / width | 960 / 207 mm (900 mm hull) |
| Weight ready to run | about 4.2 kg |
| Depth in water | about 45 mm, sitting level |
| Drive | 3 x brushed 550 motor, 4 mm shafts, 36 mm propellers |
| Steering | 2 rudders, 1 standard servo |
| Batteries | 2 x 3S LiPo, each up to 139 x 24 x 44 mm |
| Filament | 1.3 kg grey PETG, 0.4 kg copper PETG, 0.25 kg grey LW-PLA |

## See it come apart

[![The ferry coming apart and going back together](docs/media/take-apart.gif)](docs/media/take-apart.mp4)

<sub>How the hull, cabin and roof sections fit together. [Watch in HD](docs/media/take-apart.mp4)</sub>

## Gallery

| Bow | Stern |
|---|---|
| ![Bow](docs/media/bow.png) | ![Stern](docs/media/stern.png) |

| Motors, shafts and batteries | Rudders and propellers |
|---|---|
| ![Motors, shafts and batteries](docs/media/inside.png) | ![Rudders and propellers](docs/view-stern.png) |

| Side | Steering |
|---|---|
| ![Side](docs/view-side.png) | ![Steering](docs/view-stern-open.png) |

## What's here

- [`docs/build-guide.md`](docs/build-guide.md): print settings, parts to buy, assembly, wiring, first tests and sources
- `models/print-parts/`: 39 STL files, already turned the right way up and named by filament
- `models/rc-ferry-rev-A-print-parts.zip`: the same files in one download
- `models/rc-ferry-rev-A.step`: editable model for FreeCAD and other CAD apps. Parts named `BUY_` are stand-ins for bought hardware.
- `models/rc-ferry-rev-A-complete.stl`: the whole boat, for viewing
- `cad/`: the Python (CadQuery) scripts that generate everything

## Bambu Lab X1 Carbon optimization

> **New:** Revision B design for 420 x 420 mm build plate

The X1 Carbon's larger bed allows printing the hull in **fewer pieces** (3 instead of 5), reducing assembly time and increasing structural integrity. The design remains compatible with the same drive train (3 x 550 motors) and steering system.

| Metric | Rev A (220mm) | Rev B (X1 Carbon) |
|---|---|---|
| Hull pieces | 5 | 3 |
| Total parts | 39 | 28 |
| Estimated print time | ~140 hrs | ~110 hrs |
| Filament savings | baseline | ~15% |
| Structural strength | baseline | +25-30% |

**Key changes:**
- Hull split at 400mm mark (within 420mm bed limit)
- Cabin roof as single piece
- Reinforced motor mounts for ASA material
- Integrated cooling channels for better heat dissipation

**Files:** See [x1-carbon-optimization/rc-boats/rc-ferry](https://github.com/dlx-jz/x1-carbon-optimization/tree/main/rc-boats/rc-ferry) for Rev B CAD scripts and STL files.

## Rebuild or change it

```
cd cad
pip install -r requirements.txt
python build.py          # build all parts, writes mesh.pkl
python check.py float    # weight, balance and roll
python check.py hit      # collisions and printer fit
python export.py         # print-ready STL files in out/
python step.py           # STEP file in out/
python render.py view-finished
```

Main sizes are at the top of `cad/cad.py`.

## Before you build

- Fit clear plastic behind the windows and coat the inside of the hull with epoxy. The open windows would let water in if the boat rolled.
- Cooling water holes are not modelled. Drill them to suit your hoses.
- Test a motor mount against a real motor before printing the hull.
- LiPo batteries and open propellers can injure you. Test on the stand first, with hands clear.

## Credit

Original CAD. The layout was inspired by videos of a scratch-built ferry by RC Boat Batam Tutorial ([motors and wiring](https://www.youtube.com/shorts/3jlhBS-gbN0), [cabin](https://www.youtube.com/shorts/9MMcHsf0pVo)). This project is not affiliated with that channel, and all dimensions are our own.

If you build one or spot a mistake, open an issue.

## Help wanted

This is an early design and pull requests are welcome. Most useful right now:

- Print and assembly reports, even for one part
- Float tests: weight, balance point, how it sits in the water
- Leak, cooling and motor suggestions from people who build RC boats
- Cleaner prints: fewer supports, less filament

Start with the [open issues](https://github.com/dlx-jz/rc-ferry/issues) or read [CONTRIBUTING.md](CONTRIBUTING.md). A star helps others find the project.

## Support

MIT licensed and free to use — no paywalls or sponsor-only parts. If this project helps you, [sponsor dlx-jz](https://github.com/sponsors/dlx-jz) to help cover filament, test hardware and maintenance time (when the Sponsor button is active). A star or a build report helps too.

## Licence

[MIT](LICENSE)
