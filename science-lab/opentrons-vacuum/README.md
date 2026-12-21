# Opentrons Vacuum Module (Python API)

> The Opentrons Python API can control the Flex Vacuum Module, so filter-plate steps such as washes and clean-ups run without moving the plate by hand to a vacuum manifold.

| Level | Best for | Maturity | Cost | Setup time |
|---|---|---|---|---|
| 🔴 Advanced | 🧬 Biotech | Production-ready (new module) | Free software · paid hardware | 20 min to simulate |

## Why use it

Filter-plate workflows often stop at the vacuum step: someone carries the plate to a manifold, watches it and brings it back. With the module on the deck, the protocol sets the pressure, waits, vents and carries on.

Use case (🧬): a lab running plate-based clean-ups washes 24 samples twice under the same pressure and timing every time, and keeps the script as a record of what was done.

You can write and **simulate** the whole protocol on a laptop before buying or touching any hardware.

## Requirements

- Python 3.10+ and the package pinned in `requirements.txt`
- To run it for real: an Opentrons Flex with robot software 10.2+ and a Vacuum Module, an 8-channel 1000 µL pipette, and a compatible filter plate

## Run it

```bash
pip install -r requirements.txt
opentrons_simulate vacuum_wash.py     # prints every step; no robot needed
```

To run on a Flex, import `vacuum_wash.py` in the Opentrons App and set the run parameters there.

## How it works

- `apiLevel` is `2.31`, the first version with the Vacuum Module.
- `add_parameters` exposes columns, wash volume, number of washes and vacuum strength, so scientists can adjust a run without editing code.
- `start_set_vacuum_pressure()` takes **negative** gauge pressure (0 to −800 mbar) and returns a task. The protocol continues until `wait_for_tasks()` is called.
- `timeout_s` fails the run if the target pressure isn't reached – usually a plate that doesn't seal, or uncovered empty wells.
- `vent_after` with `equalize_timeout_s` waits for atmospheric pressure. Labware can't be moved to or from the module under vacuum.

## ⚠️ Notes

- **Pressure, time and volumes are placeholders.** Take them from your filter plate's datasheet; too much vacuum can damage a membrane.
- A simulation checks the logic, not the liquid. Do a water run first.
- Seal unused wells, or the module may never reach pressure.
- Check that the waste container has room for the total wash volume, and that your solvents are compatible with the module.

## Links

- Release notes: <https://github.com/Opentrons/opentrons/blob/edge/api/release-notes.md>
- Python API docs: <https://docs.opentrons.com>
- Package: <https://pypi.org/project/opentrons/10.2.0/>
