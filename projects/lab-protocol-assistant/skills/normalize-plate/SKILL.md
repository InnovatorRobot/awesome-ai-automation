---
name: normalize-plate
description: Normalize DNA or library concentrations across a plate on an Opentrons Flex. Use when someone shares concentrations (Qubit, PicoGreen, plate reader) and wants every well at the same ng/µL.
---

# Normalize a plate

1. Get three things: the concentration table, the target ng/µL and the final volume in µL. Ask for whatever is missing; never assume a target.
2. Convert the table to CSV with the columns `well,sample,ng_per_ul`. Copy the numbers exactly.
3. Call `plan_normalization` and show the volumes as a table.
4. If there are problems, list each one with its options (lower the target, pre-dilute, or drop the sample) and **stop**. The scientist decides. Never remove a sample or change the target yourself.
5. When the plan is clean and the scientist agrees, call `build_and_simulate`.
6. Report the protocol file, the number of samples and the tips used. State that it was **simulated only**, and that deck layout, labware and volumes need a human check before the run.
