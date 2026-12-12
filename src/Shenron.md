# Building the Shenron edition

Start from the repository root with the original Longship directory present. The build reads its Blender file and ten STLs. Run each step in its own Python process to isolate the Blender and mesh processing libraries. The commands replace generated files under Shenron and cache intermediate meshes in work/shenron.

```sh
uv venv --python 3.11 .venv
uv pip install -r src/requirements.txt
.venv/bin/python src/shenron_print.py --fresh
.venv/bin/python src/shenron_scene.py --save Shenron Head Front Profile Jars Assembly
.venv/bin/python src/check_shenron.py
```

The head and neck are defined in [shenron.py](shenron.py). [shenron_print.py](shenron_print.py) joins the replacement to the original bow at 90.317 mm, preserving the deck and pin holes. It rebuilds the two full ships and their two bow sections, then copies the six shared STLs. The mesh checks cover the four new outputs, pin clearance and vertical container paths. Mesh simplification can produce slightly different triangulations across runs.

[shenron_scene.py](shenron_scene.py) replaces the four figurehead collections and updates the shield materials in a copy of the original scene. The painted head is editable. The print layers use meshes from the preceding step. Change the three swatches in `paint_shields()` to try another shield palette. For a fast preview without saving the scene, run `.venv/bin/python src/shenron_scene.py --draft Shenron Profile`. Preview renders go to work/shenron.

[check_shenron.py](check_shenron.py) reopens both scenes and checks shared geometry, transforms, shield colors, eye materials, view layers, STL correspondence and the small-bed envelopes. Update the expected colors in that check when intentionally changing the palette. See the [verification records](checks/shenron) and [slicer settings](../Shenron/Start-here.md). The slicer logs are from a separate PrusaSlicer 2.9.4 run.
