# Dragon longship spice rack

A printable longship reconstructed in Blender from five photographs. Both editions have fourteen shields and oars, a curled stern, a wave base and two deck options.

## Original dragon

The original ship measures **351.4 × 140.6 × 175.5 mm**. It has a purple dragon with gold horns and alternating red and lilac shields. [Blender file](Longship/Longship.blend) · [Print guide](Longship/Start-here.md)

![Painted dragon longship with its ribbed deck](Longship/Longship.png)

## Shenron

The second edition measures **367.0 × 140.6 × 177.1 mm**. It has a green Shenron figurehead with braced whiskers, branch antlers and red eyes. Its shields alternate tangerine orange and deep violet. [Blender file](Shenron/Shenron.blend) · [Print guide and paint colors](Shenron/Start-here.md)

![Shenron longship with violet and orange shields](Shenron/Shenron.png)

## Choose a deck

| Deck | Containers | Original dragon | Shenron |
| --- | --- | --- | --- |
| Ribbed, closest to the photos | Up to 14 round vials, 21 mm diameter | [Vial STLs](Longship/Print/Vial) | [Vial STLs](Shenron/Print/Vial) |
| Round wells | Five round jars, 40 mm diameter | [Jar STLs](Longship/Print/Jar) | [Jar STLs](Shenron/Print/Jar) |

Start with the [fit gauge](Longship/Print/Fit-check.stl) and check the widest part of each container, including the lid. Keep spices in sealed containers.

For a 180 mm cube printer, print the three sections from **one** deck’s `Small-bed` folder and six [joiners](Longship/Print/Joiner-print-six.stl). The center and stern for each deck are identical across editions. If you have an unassembled kit, you can switch dragons by printing just the matching A-Bow section. For a larger printer, use the matching `Full` STL. Check the guide for the supported dimensions of your edition.

![Three sections with six alignment pins](Longship/Assembly.png)

## Edit or rebuild

Open either Blender file in Blender 4.5 LTS. Use the View Layer selector to switch between the painted models and the print meshes. Edits to the painted pieces do not update the fused print meshes automatically. STL files contain geometry only.

The build instructions cover the [original dragon](src/Build.md) and [Shenron](src/Shenron.md). The [verification records](src/checks) include mesh checks and PrusaSlicer results. Both editions have been digitally checked and sliced. Physical fit and load capacity remain untested.
