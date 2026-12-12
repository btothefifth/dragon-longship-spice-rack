# Building the Shenron edition

Start in the repository root with the original Longship directory present. The build uses its studio scene, gauge and joiner. Run each step in its own Python process to isolate the Blender and mesh processing libraries. The commands replace generated files under Shenron and cache intermediate meshes in work/fine.

```sh
uv venv --python 3.11 .venv
uv pip install -r src/requirements.txt
.venv/bin/python src/shenron_print.py --fresh
.venv/bin/python src/shenron_scene.py --save Shields Shenron Head Profile Front Jars Assembly
.venv/bin/python src/shenron_pack.py
.venv/bin/python src/check_shenron.py
```

## Models

[shenron.py](shenron.py) builds the head and neck. Its sculpture function enables denser curve sampling across the entire ship for this edition only. The shield rims have 144 segments per revolution and the metal centers have 96. The original Longship assets stay unchanged.

[shenron_print.py](shenron_print.py) fuses the carving on a 0.125 mm grid with a 0.032 mm simplification tolerance. It adds the ribbed deck or circular wells and cuts both kits along the original joint planes. It checks all eight new ship meshes, including flat bases, pin clearance on the split sections and vertical container paths. The original fit gauge and hexagonal joiner are reused. Mesh simplification can give slightly different triangulations across runs.

[shenron_scene.py](shenron_scene.py) rebuilds the painted pieces in the original studio, installs the fused print meshes and writes a self-contained Shenron-standalone.blend in the project root. This local file exceeds the GitHub file size limit. For a fast preview without saving, use `.venv/bin/python src/shenron_scene.py --draft Shenron Shields Head`. Draft renders go to work/fine. The shield palette is in `paint_shields()`. The dragon's greens are in `PALETTE` in shenron.py.

[shenron_pack.py](shenron_pack.py) creates the three Blender files stored in the repository. The main scene contains the editable painted model, lights, cameras, gauge and joiner. Only the eight fused ship meshes use linked libraries, one file per deck. Keep both libraries beside Shenron.blend. For a single portable file from this checkout, open Shenron.blend and use **File → External Data → Pack Linked Libraries**, then save a copy.

## Verification

[check_shenron.py](check_shenron.py) reopens the standalone and linked scenes. It checks the relative library paths, painted geometry, shield colors and center materials, eyes, green finish, nine view layers and the exact triangles of all ten STLs. Update the expected swatches when intentionally changing colors.

The [verification records](checks/shenron) include the mesh and scene checks and the bounds of the supported toolpaths from a separate PrusaSlicer 2.9.4 run. See the [printing guide](../Shenron/Start-here.md) for settings and dimensions.
