"""USB-C single-cell Li-ion charger + 3.3V regulator.

Single-board solution: plug a USB-C cable in, charge a 14500 / 18650 /
LiPo cell at 500 mA via TP4056, and tap a clean 3.3 V LDO output for
microcontrollers, sensors, or breakouts. Status LEDs show charging
(red) and standby/done (blue).

PCBA-1 test project for the circuit_toolkit v2/v3 toolchain — exercises
the new tp4056_charger block, jst_ph_battery connector, and the v3
hierarchical schematic with five blocks (charger, ldo, led, header,
battery_connector + glue mounting holes).
"""
from circuit_toolkit import Board
from circuit_toolkit.blocks import (
    usbc_power, tp4056_charger, ams1117_ldo, led_indicator,
    pin_header, jst_ph_battery, m2_mounting_hole,
)


def build() -> Board:
    board = Board("usbc-charger", size=(60, 40))

    # USB-C input (J1, R1, R2)
    vbus, gnd, _, _ = usbc_power(board, ref="J1", cc_pulldowns="5.1k")

    # Battery JST connector (J2)
    bat = board.net("BAT")
    jst_ph_battery(board, ref="J2", battery_pos=bat, gnd=gnd)

    # TP4056 charger (U1) — 500 mA charge current with both status LEDs
    tp4056_charger(
        board, ref="U1",
        vbus=vbus, gnd=gnd, battery_pos=bat,
        charge_current_ma=500,
        prog_resistor_ref="R10",
        in_cap_ref="C10", bat_cap_ref="C11",
        chrg_led=True, stdby_led=True,
        chrg_led_ref="D10",  chrg_led_resistor_ref="R11",
        stdby_led_ref="D11", stdby_led_resistor_ref="R12",
    )

    # 3.3V LDO (U2) — runs from battery, outputs +3V3 to the user header
    v3v3 = ams1117_ldo(
        board, ref="U2",
        vin=bat, gnd=gnd, output_voltage=3.3,
        in_caps=["10uF/0805"],
        out_caps=["10uF/0805", "100nF/0402"],
        cap_ref_prefix="C",  # caps will be C1, C2, C3 (separate from C10, C11)
    )

    # Power-good LED on +3V3 (D1, R3)
    led_indicator(
        board, ref_led="D1", ref_resistor="R3",
        vin=v3v3, gnd=gnd, color="green", current_ma=1.3,
        supply_voltage=3.3,
    )

    # 3V3 output header (J3) — 2-pin, 3V3 + GND
    pin_header(board, ref="J3", pins=2, label="3V3_OUT", nets=[v3v3, gnd])

    # Four M2 mounting holes in the corners
    for ref in ("H1", "H2", "H3", "H4"):
        m2_mounting_hole(board, ref=ref)

    return board


if __name__ == "__main__":
    print(build())
    for c in build().components:
        print(f"  {c.ref:<5} {c.value:<25}  {c.block_id}")
