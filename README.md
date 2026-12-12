# Dragon longship spice rack

A printable longship reconstructed in Blender from five photographs. The finished rack measures approximately **351 × 141 × 176 mm**. The model includes a dragon figurehead, fourteen shields and oars, a curled stern and a wave base.

![Painted dragon longship with its ribbed deck](Longship/Longship.png)

## Choose a deck

| Deck | Containers | Print files |
| --- | --- | --- |
| Ribbed, closest to the original | Up to 14 round vials, 21 mm diameter | [Vial STLs](Longship/Print/Vial) |
| Round wells | Five round jars, 40 mm diameter | [Jar STLs](Longship/Print/Jar) |

Start with the [fit gauge](Longship/Print/Fit-check.stl) and check the widest part of each container, including the lid. Keep spices in sealed containers.

For a 180 mm cube printer, print the three sections from **one** deck’s `Small-bed` folder and six [joiners](Longship/Print/Joiner-print-six.stl). For a larger printer, use the matching `Full` STL. The [printing and assembly guide](Longship/Start-here.md) covers orientation, supports, settings and assembly.

![Three sections with six alignment pins](Longship/Assembly.png)

## Edit or rebuild

Open [Longship.blend](Longship/Longship.blend) in Blender 4.5 LTS. Use the View Layer selector to switch between the painted models and the print meshes. Edits to the painted pieces do not update the fused print meshes automatically.

The [build instructions](src/Build.md) explain how to regenerate the models from Python. The [verification records](src/checks) include mesh checks and PrusaSlicer results. The model has been digitally checked and sliced. Physical fit and load capacity remain untested.
