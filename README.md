# usbc-charger

USB-C → TP4056 single-cell Li-ion charger → AMS1117-3.3 → 3.3 V output board.

PCBA-1 test project for the [kicad-claude-toolkit](https://github.com/nickleassdimebutt/kicad-claude-toolkit)
v3 toolchain. Exercises the `tp4056_charger` and `jst_ph_battery` blocks
(both new in v3), the v2 hierarchical schematic, pcbdraw, and the SPICE
pre-flight on a moderately complex board (23 components, 12 nets).

## Layout status — known issue

This commit is **positions-only**: every component is placed at a
hand-calculated grid coordinate, but the routing layer is empty. DRC
reports:

- 26 unconnected items (every non-GND signal — expected without tracks)
- 6 starved-thermal warnings (zone spokes that would resolve once a
  pad's other connections route in)
- 2 silk-edge clearance warnings (mounting-hole reference text near the
  board edge)

The board is **topologically correct** (`circuit.py` builds, `build.py`
emits a valid `.kicad_pcb`, the BOM and schematic SVG are clean) but
needs hand-routing in the KiCad GUI to clear the unconnected items
before fabrication. The `extract_layout` round-trip then captures those
tracks back into `layout.py`.

This is the realistic limit of code-only PCB design without GUI
feedback for boards above ~15 components: routing decisions are
fundamentally spatial and benefit from the visual loop.

## Build

```powershell
& "C:\Program Files\KiCad\10.0\bin\python.exe" build.py --datasheet --sim
```

Generates the same artefact set as usbc-3v3:

- `usbc-charger.kicad_pcb`
- `output/docs/schematic.svg` + per-block hierarchical sheets
- `output/docs/datasheet.pdf` (LT-style PDF, all sections)
- `output/render/render_top.png` + pcbdraw stylized views
- `output/sim/*.png` (six SPICE analyses)
- `output/fab/bom/*.csv`

## Topology summary

| Block | Components | Function |
|-------|------------|----------|
| `usbc_power` | J1 + R1, R2 | USB-C 5 V input + CC pulldowns |
| `charger` | U1 (TP4056) + R10, C10, C11, D10, R11, D11, R12 | Single-cell Li-ion linear charge @ 500 mA, dual-LED status |
| `battery_connector` | J2 (JST PH 2-pin) | Battery cell connector |
| `ldo` | U2 (AMS1117-3.3) + C1, C2, C3 | Battery → 3.3 V regulator |
| `led` | D1 (green) + R3 | 3.3 V power-good indicator |
| `header` | J3 | 3.3 V output to user load |
| `mounting` | H1–H4 | M2 corner holes |

23 components, 12 nets, 60 × 40 mm.
