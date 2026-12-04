# House 3D Drawing — `house_dwg_drawings`

> Skill: build verified 3D block models from house DWG drawings, floor by floor and spliced, with PDF, HTML, GLB and DXF deliverables.

A reusable skill for turning a house DWG drawing set into:

- a clean, single-unit drawing set cut from a shared multi-unit DWG, and
- a verified 3D block model built floor by floor, then spliced into a whole-house model.

It was distilled from a real project — extracting the right-hand unit of a two-unit house from a shared architectural DWG, modelling the basement, first floor and second floor one at a time, and splicing them together with stairs — including every correction that project taught along the way.

## What this skill does

- **Inventories the DWG first.** Lists only the sheets the file actually holds, from their title blocks. A sheet named in the drawing directory is a pointer, not proof it exists, and a structural sheet is never presented as wall-accurate.
- **Cuts one sample sheet first.** Finds the party wall or paired axes between units, cuts at the midpoint, and keeps the chosen unit's axes, labels, stairs and walls complete — for checking before the rest are cut.
- **Judges elevations and sections individually.** Never crops with one straight line. Keeps every dimension string, level mark and title that belongs to the kept unit, removes fragments of the far unit, and drops sheets whose main subject is the other unit.
- **Annotates before modelling.** Marks walls and openings on a selected-layer image and confirms the annotation with the user before the model changes. Labels and leaders are read before any drawn band is interpreted as a building part.
- **Builds one floor at a time.** Each floor is an open dollhouse of walls, windows and columns, split by finished slab levels — never by the lowest point on a plan. Sunken courtyards and bathrooms stay local ground inside their own floor.
- **Places openings by rule.** Where plan and elevation disagree, position follows the plan and height follows the elevation. Openings are measured on opening and frame layers, never on moulding lines, and elevation windows go only on exterior walls.
- **Splices floors safely.** Splice-only edits never touch the per-floor files. The splice is rebuilt in one writer for consistent colour and normals, stairs are built in the shared stairwell with slab openings cut, and exterior faces are trimmed flush to the plan wall lines.

## Files

| File | Purpose |
| --- | --- |
| `SKILL.md` | The full skill: workflow, rules and checks, in the order the work is done. |
| `skill.yaml` | Skill metadata: name, title, description and prompt inclusion. |
| `README.md` | This overview. |

## Deliverables the skill produces

For drawings:

- **PDF** for viewing — DXF/DWG stay the working and source files, never the viewing format.
- Cut sheets keep all original dimension chains and level annotations.

For each floor's 3D model, three files with fixed names:

- a self-contained **HTML viewer** with the plan's own room labels, openable with no extra software,
- a **GLB** model file,
- a **3DFACE DXF** layered `WALL` / `SLAB` / `RAIL`, for import into tools such as SketchUp.

If the full viewer is too large to open in-app, the skill also produces a slim viewer with duplicate vertices merged — same triangles, much smaller file.

## Key rules worth knowing

- Square closing, never a disk, when rasterising wall bands — so right-angle corners stay sharp.
- Expand INSERT blocks, including mirrored ones: stairs, windows, doors and railing profiles hide inside them, and door-library blocks sit on continuous wall lines that a raster mask alone misses.
- Insulation patterns, finish skins and pattern tiles are not walls, and never extend a wall beyond its drawn face lines.
- Door and window headers are exactly the thickness of their own wall, flush on both faces.
- No glass panes until each window's position and height has been verified one by one.
- Change only the scope the user named — an instruction about interior doors never changes terrace doors or windows.
- A revert restores the earlier build exactly. A rejected change is never re-applied in a new form.
- When the user asks what is in an area, show the current 3D model itself, not a crop of the CAD plan.

## Usage

1. Copy this folder into your custom skills directory as `house_dwg_drawings/`, keeping `SKILL.md` and `skill.yaml` together.
2. Start a conversation and provide a house DWG, for example:

   > Here is our house DWG. Extract the right-hand unit, then build a 3D model of the first floor.

3. Check the sample sheet and each floor as they are delivered — the workflow is sample-first and floor-by-floor by design.

## Limitations

- The model is a block-level space model, not a construction model. Simplifications such as unmodelled dormers, stairs or door leaves are stated at delivery.
- DWG conversion can drop or approximate proprietary objects; the skill requires reporting what was lost and how it limits the result, and asking for a CAD-exported PDF when conversion drops too much detail.
- Side-elevation windows and other weak spots where plans and elevations disagree are flagged as unverified rather than silently resolved.

## 中文说明

这是一个技能，用于把住宅 DWG 图纸先按户切分、再逐层建 3D 块体模型并拼接成整栋模型。核心规矩：先清点图纸、样张先行；立面不许一刀直裁，尺寸标注全保留；建模前先做标注确认；按完成面标高分层；洞口位置跟平面、高度跟立面；门头窗头与墙同厚；拼接只改拼接文件。交付格式为图纸 PDF（源文件 DXF/DWG），每层模型 HTML 查看器 + GLB + DXF 三件套。
