# Rebuilding the longship

Use Python 3.11 in a virtual environment. The pinned packages include Blender 4.5 LTS as a Python module. Run one process per step from the parent of this directory. The print tools and Blender load different native libraries.

```sh
uv venv --python 3.11 .venv
uv pip install -r src/requirements.txt
.venv/bin/python src/print_model.py --fresh
.venv/bin/python src/gauge.py
.venv/bin/python src/studio.py --save
.venv/bin/python src/studio.py Longship Profile Dragon
.venv/bin/python src/studio.py Assembly
.venv/bin/python src/studio.py Jars
```

Run this in a new directory with a copy of src to preserve the delivered files. Output goes into Longship and intermediate mesh data goes into work. A rebuild replaces existing output files with the same names.

The hull and oars are in ship.py, the dragon in dragon.py and the sea and knots in sea.py. The print script fuses the artwork, rebuilds its surface on a 0.15 mm grid, adds the precision deck features and creates two keyed cuts. It checks both print formats. The Blender script imports those checked print meshes and separately generates the painted pieces. Mesh cleanup may produce slight differences between runs. Recheck the slicer preview after changes.
