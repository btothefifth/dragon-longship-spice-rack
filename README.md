# Dragon longship spice rack

A printable longship reconstructed in Blender from five photographs. Both editions have fourteen shields and oars, a curled stern, a wave base and two deck options.

## Original dragon

The original ship measures **351.4 × 140.6 × 175.5 mm**. It has a purple dragon with gold horns and alternating red and lilac shields. [Blender file](Longship/Longship.blend) · [Print guide](Longship/Start-here.md)

![Painted dragon longship with its ribbed deck](Longship/Longship.png)

## Shenron

The second edition measures **367.1 × 140.8 × 177.1 mm**. Shenron has a muted green finish, braced whiskers, branching antlers and red eyes. Dark turquoise rims frame the deep purple shields. All fourteen shields have blackened brass centers. The hull, shields, dragon and waves have finer curves in both the painted scene and the print files. [Print guide and paint colors](Shenron/Start-here.md) · [Shield detail](Shenron/Shields.png)

![Shenron longship with purple and orange shields](Shenron/Shenron.png)

Open [Shenron.blend](Shenron/Shenron.blend) in Blender 4.5 LTS. Keep [Jar-meshes.blend](Shenron/Jar-meshes.blend) and [Vial-meshes.blend](Shenron/Vial-meshes.blend) beside it for the print layers. Cloning the repository or extracting the full GitHub ZIP preserves this layout.

## Choose a deck

| Deck | Containers | Original dragon | Shenron |
| --- | --- | --- | --- |
| Ribbed, closest to the photos | Up to 14 round vials, 21 mm diameter | [Vial STLs](Longship/Print/Vial) | [Vial STLs](Shenron/Print/Vial) |
| Round wells | Five round jars, 40 mm diameter | [Jar STLs](Longship/Print/Jar) | [Jar STLs](Shenron/Print/Jar) |

Start with the [fit gauge](Longship/Print/Fit-check.stl) and check the widest part of each container, including the lid. Keep spices in sealed containers.

For a 180 mm cube printer, print the three sections from **one** deck’s `Small-bed` folder and six [joiners](Longship/Print/Joiner-print-six.stl). Use all three pieces from the same edition so the contours match at the seams. The joiner and fit gauge are shared. For a larger printer, use the matching `Full` STL. Check the guide for the supported dimensions of your edition.

![Three sections with six alignment pins](Longship/Assembly.png)

## Edit or rebuild

Use the View Layer selector to switch between the painted models and the print meshes. Edits to the painted pieces do not update the fused print meshes automatically. STL files contain geometry only.

The build instructions cover the [original dragon](src/Build.md) and [Shenron](src/Shenron.md). The [verification records](src/checks) include mesh checks and PrusaSlicer results. Both editions have been digitally checked and sliced. Physical fit and load capacity remain untested.
