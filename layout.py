"""Physical layout for usbc-charger — positions + power-rail routing.

Components are placed by hand-calculated grid (no GUI feedback in this
session). Routing focuses on the main power rails (VBUS, BAT, +3V3) and
LED indicator nets; all GND connections rely on the F.Cu fill zone with
thermal pad relief.
"""

# === manually placed (no extract_layout round-trip yet) ===
positions = {
    # USB-C input — left edge, vertical orientation (rotation 270°)
    "J1":  (6, 20, 270),
    "R1":  (10, 11, 0),     # CC1 pulldown
    "R2":  (10, 29, 0),     # CC2 pulldown

    # TP4056 charger — center-left
    "U1":  (22, 14, 0),
    "C10": (16, 9, 0),      # VBUS bypass (input)
    "C11": (28, 9, 0),      # BAT bypass
    "R10": (22, 8, 0),      # PROG (charge-current set)

    # Charger status LEDs — top centre row
    "D10": (16, 18, 90),    # CHRG (red)
    "R11": (16, 22, 90),
    "D11": (28, 18, 90),    # STDBY (blue)
    "R12": (28, 22, 90),

    # 3.3V LDO — center-right
    "U2":  (40, 14, 0),
    "C1":  (35, 9, 0),      # LDO input bypass (10uF)
    "C2":  (45, 9, 0),      # LDO output bypass (10uF)
    "C3":  (45, 19, 0),     # LDO output bypass (100nF)

    # Power-good LED on +3V3
    "D1":  (40, 26, 0),
    "R3":  (45, 26, 0),

    # Right-edge connectors
    "J2":  (54, 12, 0),     # JST PH battery
    "J3":  (54, 28, 0),     # 3V3 output header (2-pin 2.54mm)

    # Mounting holes — corners
    "H1":  (3, 3, 0),
    "H2":  (57, 3, 0),
    "H3":  (3, 37, 0),
    "H4":  (57, 37, 0),
}

ref_text_overrides = {}
pad_zone_full = []

# Tracks: deferred — board ships as positions-only and leaves routing to
# the KiCad GUI / KiBot autorouter / future extract_layout iteration.
# DRC will report unconnected items until tracks are added; this is a
# known-issue commit (see README.md for the routing TODO).
tracks = []

# Vias
vias = []

# GND zone — fills the body of the board with a thermal-relief pour.
zones = [
    {
        "net": "GND",
        "layer": "F.Cu",
        "polygon": [(1, 1), (59, 1), (59, 39), (1, 39)],
        "min_thickness": 0.25,
        "pad_connection": "thermal",
    },
    {
        "net": "GND",
        "layer": "B.Cu",
        "polygon": [(1, 1), (59, 1), (59, 39), (1, 39)],
        "min_thickness": 0.25,
        "pad_connection": "thermal",
    },
]

# Board outline
outline = {"shape": "rect", "x": 0.0, "y": 0.0, "w": 60.0, "h": 40.0}
