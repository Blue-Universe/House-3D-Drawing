# House 3D Drawing — `house_dwg_drawings`

> Skill: build verified 3D block models from house DWG drawings, floor by floor and spliced, with PDF, HTML, GLB and DXF deliverables.

A reusable agent skill for turning a house DWG drawing set into:

- a clean, single-unit drawing set cut from a shared multi-unit DWG, and
- a verified 3D block model built floor by floor, then spliced into a whole-house model.

It was distilled from a real project — extracting one unit of a two-unit house from a shared architectural DWG, modelling the basement, first floor and second floor one at a time, and splicing them together with stairs — including every correction that project taught along the way. Project-specific details were then removed; what remains is the general method.

## Repository layout

```
.
├── README.md
├── LICENSE
├── CHANGELOG.md
└── house_dwg_drawings/
    ├── SKILL.md            # Core workflow, with YAML frontmatter (name + description)
    ├── skill.yaml          # Skill metadata for hosts that read a separate descriptor
    ├── references/         # Detailed rules, loaded only when a step needs them
    │   ├── 01-sheet-inventory-and-cutting.md
    │   ├── 02-annotation-and-layers.md
    │   ├── 03-floor-modelling.md
    │   ├── 04-openings-headers-railings.md
    │   ├── 05-splice-stairs-facades.md
    │   └── 06-verification-checklist.md
    ├── scripts/            # Tested command-line utilities used by the workflow
    │   ├── inventory_dxf.py    # List a DXF file's layers, entities, blocks and texts
    │   ├── boxes_to_dxf.py     # Box model JSON -> layered 3DFACE DXF
    │   ├── probe_openings.py   # Verify openings are open, with headers in place
    │   └── glb_info.py         # Report a GLB's meshes, triangles and bounding box
    ├── assets/
    │   └── project_record_template.md   # Levels, overrides, keep decisions, reverts
    ├── examples/
    │   ├── example_prompts.md
    │   └── boxes_sample.json
    └── evals/
        └── evals.md        # Scenario checks with pass criteria
```

The design follows progressive disclosure: `SKILL.md` stays short enough to load on every run, and the detailed rules live in `references/`, read only when the current step needs them.

## What the skill does

- **Inventories the DWG first.** Lists only the sheets the file actually holds, from their title blocks. A sheet named in the drawing directory is a pointer, not proof it exists, and a structural sheet is never presented as wall-accurate.
- **Cuts one sample sheet first.** Finds the party wall or paired axes between units, cuts at the midpoint, and keeps the chosen unit's axes, labels, stairs and walls complete — for checking before the rest are cut.
- **Judges elevations and sections individually.** Never crops with one straight line. Keeps every dimension string, level mark and title that belongs to the kept unit, removes fragments of the far unit, and drops sheets whose main subject is the other unit.
- **Annotates before modelling.** Marks walls and openings on a selected-layer image and confirms the annotation before the model changes. Labels and leaders are read before any drawn band is interpreted as a building part.
- **Builds one floor at a time.** Each floor is an open dollhouse of walls, windows and columns, split by finished slab levels — never by the lowest point on a plan. Sunken courtyards and bathrooms stay local ground inside their own floor.
- **Places openings by rule.** Where plan and elevation disagree, position follows the plan and height follows the elevation. Openings are measured on opening and frame layers, never on moulding lines, and elevation windows go only on exterior walls.
- **Splices floors safely.** Splice-only edits never touch the per-floor files. The splice is rebuilt in one writer for consistent colour and normals, stairs are built in the shared stairwell with slab openings cut, and exterior faces are trimmed flush to the plan wall lines.

## Deliverables

For drawings:

- **PDF** for viewing — DXF/DWG stay the working and source files, never the viewing format.
- Cut sheets keep all original dimension chains and level annotations.

For each floor's 3D model, three files with fixed names:

- a self-contained **HTML viewer** with the plan's own room labels, openable with no extra software,
- a **GLB** model file,
- a **3DFACE DXF** layered `WALL` / `SLAB` / `RAIL`, for import into tools such as SketchUp.

If the full viewer is too large to open in-app, the skill also produces a slim viewer with duplicate vertices merged — same triangles, much smaller file.

## Scripts

The scripts are small utilities that support the workflow's checks; the modelling itself is agent-guided, following `SKILL.md` and the references.

```bash
pip install ezdxf   # only needed for inventory_dxf.py

python3 house_dwg_drawings/scripts/inventory_dxf.py drawing.dxf
python3 house_dwg_drawings/scripts/probe_openings.py house_dwg_drawings/examples/boxes_sample.json
python3 house_dwg_drawings/scripts/boxes_to_dxf.py boxes.json model.dxf
python3 house_dwg_drawings/scripts/glb_info.py model.glb
```

All four scripts are tested: `probe_openings.py`, `boxes_to_dxf.py` and `glb_info.py` run on the bundled sample data with the standard library alone, and `inventory_dxf.py` runs on the generated sample DXF with ezdxf installed.

## Usage

1. Copy the `house_dwg_drawings/` folder into your agent's custom skills directory, keeping its contents together.
2. Start a conversation and provide a house DWG, for example:

   > Here is our house DWG. Extract the right-hand unit, then build a 3D model of the first floor.

3. Check the sample sheet and each floor as they are delivered — the workflow is sample-first and floor-by-floor by design.

See `house_dwg_drawings/examples/example_prompts.md` for more prompts and the expected behaviour for each, and `house_dwg_drawings/evals/evals.md` for scenario checks you can run to validate an agent using this skill.

## Limitations

- The model is a block-level space model, not a construction model. Simplifications such as unmodelled dormers, stairs or door leaves are stated at delivery.
- DWG conversion can drop or approximate proprietary objects; the skill requires reporting what was lost and how it limits the result, and asking for a CAD-exported PDF when conversion drops too much detail.
- Places where plans and elevations disagree beyond the standing rule are flagged as unverified rather than silently resolved.

## 中文说明

这是一个技能，用于把住宅 DWG 图纸先按户切分、再逐层建 3D 块体模型并拼接成整栋模型。核心规矩：先清点图纸、样张先行；立面不许一刀直裁，尺寸标注全保留；建模前先做标注确认；按完成面标高分层；洞口位置跟平面、高度跟立面；门头窗头与墙同厚；拼接只改拼接文件。交付格式为图纸 PDF（源文件 DXF/DWG），每层模型 HTML 查看器 + GLB + DXF 三件套。本仓库按公开版结构组织：SKILL.md 只放核心流程，详细规矩拆到 references/，另附可运行的检查脚本、项目记录模板、示例和评测场景。

## License

MIT — see `LICENSE`.
