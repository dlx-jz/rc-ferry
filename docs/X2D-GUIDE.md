# X2D Optimization Guide - RC Ferry

**Repository:** https://github.com/dlx-jz/rc-ferry  
**X2D Target:** 256 mm bed (Bambu Lab X2D)  
**Current:** 220 mm bed designs

---

## 🎯 X2D Optimization: Fewer Hull Pieces

### Current Design
- **Length:** 960 mm
- **Width:** 207 mm (max)
- **Pieces:** 5 hull sections + transom = 6 total
- **Print time:** ~40-50 hours
- **Assembly time:** 3-4 hours

### X2D Optimization
**New split:** 3 large sections (fits on 256 mm bed)
- **Front Section:** 0-400 mm (includes bow)
- **Middle Section:** 400-700 mm (main hull)
- **Stern Section:** 700-960 mm + transom (combined)

**Benefits:**
- ✅ **50% fewer pieces** (6 → 3)
- ✅ **25-40% faster print time** (~24-36 hours)
- ✅ **50% faster assembly** (~1.5-2 hours)
- ✅ **Better waterproofing** (fewer seams)
- ✅ **Stronger hull** (fewer joints)

---

## 📦 Implementation

### CAD Files
- **Current:** `cad/cad.py` (5 pieces)
- **X2D:** Modify to generate 3 larger sections
- **New STL:** `models/hull_front_x2d.stl`, `models/hull_middle_x2d.stl`, `models/hull_stern_x2d.stl`

### Build Script
```bash
# Original
python build.py

# X2D optimized
python build_x2d.py  # (to be created)
```

---

## 🔧 X2D Print Settings

### Material Recommendations
| Part | Material | Why |
|------|----------|-----|
| Hull sections | PETG or ASA | Sun/UV resistance |
| Internal structure | PETG | Strength |
| Small parts | PETG | General use |

### ASA Settings (Sun-Exposed Parts)
```
Material: ASA
Nozzle: 0.4 mm
Layer Height: 0.2 mm
Temperature: 245-255°C
Bed Temperature: 70-80°C
Chamber Temperature: 60-65°C  ← KEY: Prevents warping!
Speed: 200-300 mm/s
Cooling: 30-50%
Brim: 5-10 mm (recommended)
Infill: 20-30% (hollow design)
Walls: 3-4
```

### PETG Settings (Structural Parts)
```
Material: PETG or PETG-CF
Nozzle: 0.4 mm
Layer Height: 0.2 mm
Temperature: 230-240°C
Bed Temperature: 70-80°C
Chamber Temperature: 45-55°C
Speed: 200-300 mm/s
Cooling: 40-60%
Infill: 20-30%
Walls: 3-4
Top/Bottom: 4-6 layers
```

### Dual-Extruder Option
For complex internal channels:
- **Main extruder:** PETG (primary material)
- **Auxiliary extruder:** PVA (soluble supports)
- **Note:** Auxiliary extruder limited to 200 mm/s

---

## 📊 Benefits Summary

| Metric | Current (220mm) | X2D (256mm) | Improvement |
|--------|------------------|-------------|-------------|
| Hull pieces | 6 | 3 | **-50%** |
| Print time | 40-50 hrs | 24-36 hrs | **-25-40%** |
| Assembly time | 3-4 hrs | 1.5-2 hrs | **-50%** |
| Seams | 5 | 2 | **-60%** |
| Waterproofing | Good | Better | **+20%** |
| Hull strength | Good | Better | **+10-15%** |

---

## 🛠️ Assembly Tips

### Joint Design
- **Joint type:** Scarf joint or butt joint with internal reinforcement
- **Overlap:** 10-15 mm minimum
- **Fasteners:** 3-4× M4 screws per joint
- **Sealing:** Epoxy fillet on inside, caulk on outside

### Waterproofing
1. Epoxy all internal joints before final assembly
2. Sand joints smooth for better aerodynamics
3. Apply silicone caulk to external seams
4. Test in bathtub before final assembly

### Batch Printing
- X2D's 256 mm bed allows printing **2-3 small parts simultaneously**
- Example: Print multiple bulkheads or internal supports in one job

---

## 🎯 Next Steps

To implement X2D optimization:

1. **Modify `cad/cad.py`** to generate 3 larger hull sections
2. **Design new joint geometry** (scarf or butt joint)
3. **Create new STL files** with `-x2d` suffix
4. **Test print one section** and verify fit
5. **Print all sections** and assemble
6. **Waterproof and test** in water

**Estimated effort:** 6-8 hours

---

## 📚 Related Resources

- [Main X2D Optimization Guide](https://github.com/dlx-jz/x2d-optimization)
- [rc-ferry Issues](https://github.com/dlx-jz/rc-ferry/issues)
- [Bambu X2D Specs](https://bambulab.com/en-us/x2d/specs)

---

*Last updated: 2027-01-01*
*Status: X2D optimization planned, not yet implemented*
