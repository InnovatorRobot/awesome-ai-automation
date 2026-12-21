"""Vacuum wash of a 96-well filter plate on an Opentrons Flex.

Adds wash buffer to the first N columns, then pulls it through the filter under a
gentle, closed-loop vacuum. Pressures and times are placeholders: use the values
from your filter plate's datasheet.
"""

from opentrons import protocol_api

metadata = {"protocolName": "Filter-plate vacuum wash"}
requirements = {"robotType": "Flex", "apiLevel": "2.31"}  # the Vacuum Module needs 2.31+


def add_parameters(parameters: protocol_api.ParameterContext) -> None:
    # Shown on the touchscreen, so scientists can change them without editing code.
    parameters.add_int("Columns", "columns", default=3, minimum=1, maximum=12)
    parameters.add_int("Wash volume", "wash_ul", default=200, minimum=50, maximum=250, unit="µL")
    parameters.add_int("Number of washes", "washes", default=2, minimum=1, maximum=5)
    # Positive number on screen; converted to negative gauge pressure below.
    parameters.add_int("Vacuum strength", "vacuum_mbar", default=300, minimum=50, maximum=800, unit="mbar")


def run(protocol: protocol_api.ProtocolContext) -> None:
    p = protocol.params

    # The module sits in A3; the dock beside it (A4) can hold a spare collar.
    vacuum = protocol.load_module("vacuumModuleV1", "A3")
    collar = vacuum.load_adapter("opentrons_vacuum_manifold_collar_short")
    filter_plate = collar.load_labware("millipore_96_wellplate_300ul_filter")

    reservoir = protocol.load_labware("nest_1_reservoir_195ml", "C2")
    tips = protocol.load_labware("opentrons_flex_96_filtertiprack_1000ul", "C1")
    protocol.load_trash_bin("D3")
    pipette = protocol.load_instrument("flex_8channel_1000", "left", tip_racks=[tips])

    wells = [column[0] for column in filter_plate.columns()[: p.columns]]

    for wash in range(p.washes):
        protocol.comment(f"Wash {wash + 1} of {p.washes}")
        # Dispense from the top of the well, so one set of tips never touches a sample.
        pipette.pick_up_tip()
        for well in wells:
            pipette.aspirate(p.wash_ul, reservoir["A1"])
            pipette.dispense(p.wash_ul, well.top())
        pipette.drop_tip()

        vacuum.close_vent()
        task = vacuum.start_set_vacuum_pressure(
            gauge_pressure_mbar=-p.vacuum_mbar,
            duration_s=60,
            timeout_s=30,           # fail if the plate doesn't seal and pressure isn't reached
            vent_after=True,
            equalize_timeout_s=60,  # wait for atmospheric pressure before anything moves
        )
        protocol.wait_for_tasks([task])
