# Dragon longship spice rack

A printable longship reconstructed in Blender from five photographs. Both editions have fourteen shields and oars, a curled stern, a wave base and two deck options.

## Direct downloads

Sign in to GitHub with access to this private repository. The [print-v1 release](https://github.com/btothefifth/dragon-longship-spice-rack/releases/tag/print-v1) contains individual STLs, a complete print kit for each edition and both standalone Blender files.

| Edition | Both decks, all STLs, instructions and renders | Editable model |
| --- | --- | --- |
| Shenron | [Print kit ZIP](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-print-kit.zip) | [Blender file](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-standalone.blend) |
| Original dragon | [Print kit ZIP](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-print-kit.zip) | [Blender file](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship.blend) |

### Individual STL files

Choose one row. For a large printer, download **Full ship**. For a **180 mm cube**, download the bow, center and stern from that row and print them separately. You’ll also need six copies of the [joiner](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Joiner-print-six.stl). Use the [fit gauge](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Fit-check.stl) to check your containers and pin fit first.

| Edition | Deck and capacity | One piece | 180 mm · A | 180 mm · B | 180 mm · C |
| --- | --- | --- | --- | --- | --- |
| Shenron | 5 jars · Ø40 mm | [Full ship](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Jar-Full.stl) | [Bow](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Jar-A-Bow.stl) | [Center](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Jar-B-Center.stl) | [Stern](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Jar-C-Stern.stl) |
| Shenron | Up to 14 vials · Ø21 mm | [Full ship](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Vial-Full.stl) | [Bow](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Vial-A-Bow.stl) | [Center](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Vial-B-Center.stl) | [Stern](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Shenron-Vial-C-Stern.stl) |
| Original dragon | 5 jars · Ø40 mm | [Full ship](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Jar-Full.stl) | [Bow](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Jar-A-Bow.stl) | [Center](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Jar-B-Center.stl) | [Stern](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Jar-C-Stern.stl) |
| Original dragon | Up to 14 vials · Ø21 mm | [Full ship](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Vial-Full.stl) | [Bow](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Vial-A-Bow.stl) | [Center](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Vial-B-Center.stl) | [Stern](https://github.com/btothefifth/dragon-longship-spice-rack/releases/download/print-v1/Longship-Vial-C-Stern.stl) |

Import in millimeters at 100% and enable supports for the ship. The bow reaches 177.2 mm in the supported Shenron test slice. Check usable height and bed margins in your slicer. Keep spices in sealed containers. STL files contain geometry only. Use the included renders for painting.

## Original dragon

The original ship measures **351.4 × 140.6 × 175.5 mm**. It has a purple dragon with gold horns and alternating red and lilac shields. [Blender file](Longship/Longship.blend) · [Print guide](Longship/Start-here.md)

![Painted dragon longship with its ribbed deck](Longship/Longship.png)

## Shenron

The second edition measures **367.1 × 140.8 × 177.1 mm**. Shenron has a muted green finish, braced whiskers, branching antlers and red eyes. Dark turquoise rims frame the deep purple shields. All fourteen shields have blackened brass centers. The hull, shields, dragon and waves have finer curves in both the painted scene and the print files. [Print guide and paint colors](Shenron/Start-here.md) · [Shield detail](Shenron/Shields.png)

![Shenron longship with purple and orange shields](Shenron/Shenron.png)

If you use the repository checkout, open [Shenron.blend](Shenron/Shenron.blend) in Blender 4.5 LTS. Keep [Jar-meshes.blend](Shenron/Jar-meshes.blend) and [Vial-meshes.blend](Shenron/Vial-meshes.blend) beside it for the print layers. Cloning the repository or extracting the full GitHub ZIP preserves this layout.

## Small-bed assembly

Use all three sections from the same row above so the curves line up at both seams. Dry-fit three pins per seam before gluing. The gauge and pins are shared between editions.

![Three sections with six alignment pins](Longship/Assembly.png)

## Edit or rebuild

In Blender, use the View Layer selector to switch between the painted models and the print meshes. Edits to the painted pieces do not update the fused print meshes automatically. STL files contain geometry only.

The build instructions cover the [original dragon](src/Build.md) and [Shenron](src/Shenron.md). The [verification records](src/checks) include mesh checks and PrusaSlicer results. Both editions have been digitally checked and sliced. Physical fit and load capacity remain untested.
