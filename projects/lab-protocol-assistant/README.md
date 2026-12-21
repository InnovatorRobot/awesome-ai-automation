# Lab protocol assistant

> Turn a table of DNA concentrations into a checked, simulated Opentrons Flex protocol by asking an AI assistant – with the arithmetic done by code and the final decision left to a scientist.

| Level | Best for | Time | Tools used |
|---|---|---|---|
| 🔴 Advanced | 🧬 Biotech | ~30 min | [MCP skills server](../../mcp/mcp-skills-server/), [Opentrons Python API](../../science-lab/opentrons-vacuum/) |

## What you'll build

Normalizing a plate – bringing every sample to the same concentration – is routine, and easy to get wrong in a spreadsheet. You'll build an MCP server that gives an assistant:

| Part | What it does |
|---|---|
| `plan_normalization` tool | Calculates sample and diluent volumes, and reports every sample that can't be done |
| `build_and_simulate` tool | Writes the robot protocol and simulates it; refuses if the plan has any problem |
| `normalize-plate` skill | Tells the assistant how to work: never drop a sample, never change the target, always stop for the scientist |

The server **has no way to start a robot**. A person loads the protocol and presses start.

## Prerequisites

- Python 3.11+ (macOS or Linux commands shown)
- No robot and no API key for steps 1–3
- Optional: Claude Code or another MCP client for step 4, and an Opentrons Flex with a 1-channel 50 µL pipette for step 5

## Step by step

### 1. Install (5 min)

The MCP SDK and the Opentrons package need different versions of the same library, so each gets its own environment:

```bash
cd projects/lab-protocol-assistant
python3 -m venv .venv-mcp && .venv-mcp/bin/pip install -r requirements-server.txt
python3 -m venv .venv-sim && .venv-sim/bin/pip install -r requirements-simulator.txt
```

If the simulator lives somewhere else, set `OPENTRONS_SIMULATE` to the full path of `opentrons_simulate`.

### 2. Run the whole flow without AI (5 min)

```bash
.venv-mcp/bin/python try_it.py
```

[`samples.csv`](samples.csv) contains two awkward samples on purpose. The first attempt is refused:

```text
- E1 S05: 9.1 ng/µL is already below the target
- F1 S06: needs 1.3 µL of sample, below 2 µL; pre-dilute it
```

The script then applies a decision a scientist might make, prints the volumes, and writes and simulates the protocol. You should see `"ok": true`, 7 samples and 8 tips.

### 3. Read what it made (5 min)

Open the newest `.py` and `.log` in `output/`. Check one well by hand: S01 at 48.2 ng/µL needs 10 × 40 ÷ 48.2 = 8.3 µL of sample, plus 31.7 µL of diluent.

### 4. Connect an assistant (10 min)

```bash
claude mcp add lab-protocol-assistant -- "$PWD/.venv-mcp/bin/python" "$PWD/server.py"
```

Then ask: *"Normalize the plate in samples.csv to 10 ng/µL in 40 µL."* A good answer shows the two problems, offers options and **waits**. If the client doesn't load skills from MCP servers, paste the text of [`SKILL.md`](skills/normalize-plate/SKILL.md) into the chat.

### 5. Before a real run (5 min)

- Check that the deck layout, labware and pipette in [`protocol_template.py`](protocol_template.py) match yours.
- Set `MIN_UL` in [`plan.py`](plan.py) to the smallest volume your own pipette checks support.
- Run it with water first, then measure a few wells of a real plate afterwards.

## How it works

- [`plan.py`](plan.py) does the maths (C1 × V1 = C2 × V2) in plain Python. The model never calculates a volume.
- [`server.py`](server.py) recalculates the plan inside `build_and_simulate`, so an assistant can't pass in volumes of its own. Only validated numbers and well names reach the generated file.
- [`protocol_template.py`](protocol_template.py) adds diluent first with one tip, then each sample with a fresh one.

## ⚠️ Notes

- A simulation catches logic and labware errors. It can't see an empty reservoir, a wrong plate or a mislabelled tube.
- Research use only. For regulated work, validate the process and keep the protocol, log and sample table together under your own quality system.
- The assistant sees the sample names you give it. Use codes, not patient identifiers.

## Next steps

- Read concentrations straight from the plate reader's export.
- Attach the simulation log to a pull request with [GitHub PR artifacts](../../dev-workflows/github-pr-artifacts/) when the template changes.
