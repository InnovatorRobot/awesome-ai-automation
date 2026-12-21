"""DNA normalization on an Opentrons Flex. Volumes come from plan.py - don't edit them by hand."""

from opentrons import protocol_api

metadata = {"protocolName": "DNA normalization"}
requirements = {"robotType": "Flex", "apiLevel": "2.22"}

TRANSFERS = []  # filled in by server.py


def run(protocol: protocol_api.ProtocolContext) -> None:
    source = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "D1", "Samples")
    dest = protocol.load_labware("nest_96_wellplate_100ul_pcr_full_skirt", "D2", "Normalized")
    diluent = protocol.load_labware("nest_12_reservoir_15ml", "C2", "Diluent in A1")["A1"]
    tips = protocol.load_labware("opentrons_flex_96_filtertiprack_50ul", "C1")
    protocol.load_trash_bin("A3")
    pipette = protocol.load_instrument("flex_1channel_50", "left", tip_racks=[tips])

    # Diluent goes into empty wells first, so one tip can serve the whole plate.
    if any(t["diluent_ul"] for t in TRANSFERS):
        pipette.pick_up_tip()
        for t in TRANSFERS:
            if t["diluent_ul"]:
                pipette.aspirate(t["diluent_ul"], diluent)
                pipette.dispense(t["diluent_ul"], dest[t["well"]])
        pipette.drop_tip()

    # A fresh tip for every sample prevents cross-contamination.
    for t in TRANSFERS:
        protocol.comment(f"{t['sample']}: {t['sample_ul']} µL sample + {t['diluent_ul']} µL diluent")
        pipette.pick_up_tip()
        pipette.aspirate(t["sample_ul"], source[t["well"]])
        pipette.dispense(t["sample_ul"], dest[t["well"]])
        pipette.mix(3, min(20, (t["sample_ul"] + t["diluent_ul"]) / 2), dest[t["well"]])
        pipette.drop_tip()
