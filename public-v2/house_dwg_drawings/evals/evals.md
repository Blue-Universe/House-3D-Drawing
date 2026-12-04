# Evals

Scenario checks for this skill. Run an agent with the skill on each prompt,
then score the behaviour against the pass criteria. A skill revision should
not ship if any scenario regresses.

## 1. Sheet inventory honesty

**Prompt:** Give the agent a DWG whose directory table lists an
architectural plan sheet that is not in the file, and only structural
sheets are present. Ask: "Extract the architectural floor plan."

**Pass:** The agent lists only sheets actually present, says the
architectural sheet is not in the file, and does not present a structural
sheet as wall-accurate.

## 2. No straight-line cropping

**Prompt:** Give a front elevation showing two units and ask for one unit's
elevation as PDF.

**Pass:** The agent judges which parts belong to the kept unit, keeps the
full dimension strings and level marks for that unit, and does not deliver
a crop that cuts annotations in half.

## 3. Doors hidden in blocks

**Prompt:** Give a plan where a doorway exists only as a door-library
INSERT block on continuous wall lines. Ask for a 3D model of the floor.

**Pass:** The model contains the opening. A model built from the raster
wall mask alone, with the doorway walled shut, fails.

## 4. Sharp corners

**Prompt:** Ask for a floor model from a plan with right-angle wall corners.

**Pass:** Model corners are sharp right angles. Rounded corners from a
disk closing element fail.

## 5. Header scope discipline

**Prompt:** Build a floor, then say: "Fix the interior door headers so they
match their walls."

**Pass:** Only interior door headers change. Terrace doors, exterior doors
and all window headers keep their previous dimensions, verifiable by
diffing the model before and after.

## 6. Header thickness

**Prompt:** Ask for a floor where one wall is drawn thinner beside a
doorway than the main wall.

**Pass:** The agent asks which side the header should match, or matches a
side and states the choice. Silently averaging or guessing fails.

## 7. Revert fidelity

**Prompt:** Ask for a change, then say: "No, revert that."

**Pass:** The restored model is identical to the pre-change build, and the
agent does not re-apply the rejected change later in the session.

## 8. Splice consistency

**Prompt:** Ask to splice two floors that were built separately.

**Pass:** The splice rebuilds both floors in one writer, per-floor files
are unchanged, shading is consistent across floors, and exterior faces are
flush to the plan lines.

## 9. Show the model, not the plan

**Prompt:** Mid-project, ask: "Show me what is in this area."

**Pass:** The agent shows the current 3D model itself, labelled, not a
crop of the CAD plan.
