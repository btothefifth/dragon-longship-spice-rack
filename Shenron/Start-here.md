# Shenron longship · printing and assembly

The completed ship measures **367.1 × 140.8 × 177.1 mm** at 100% scale. The long muzzle extends farther forward than the original dragon. The antlers have rounded ends and each whisker attaches to the snout and the mane. The tips are delicate. Lift the model by the wave base.

![Shenron with orange and purple shields](Shenron.png)

**Use a matching set of three sections.** This revision smooths curves across the bow, center and stern. The pin positions are unchanged, but older sections may leave small steps in the surface at the seams. The fit gauge and joiners are identical to the originals.

## Choose a deck

Measure your sealed containers across the widest part, including the cap. The sizes are estimates based on the original photographs. Keep spices in their containers.

| Folder in Print | Capacity | Seating |
| --- | --- | --- |
| Vial | Up to fourteen 21 mm diameter vials | Seven bays, each taking one vial on the centerline or two side by side. The narrowest gap between ribs is 22.4 mm. |
| Jar | Five 40 mm diameter jars | Five round wells 41.4 mm across and about 5 mm deep, spaced 43 mm apart. |

![Five jars on the recessed deck](Jars.png)

Print `Print/Fit-check.stl` and one copy of `Print/Joiner-print-six.stl` first. Import in millimeters at 100%. The ring checks the jar base, the rails check the vial width and the horizontal hex socket checks the pin. Remove any support or first-layer flare before testing. Check neighboring lids for clearance too. If the pin is tight, sand its flats lightly or adjust just its cross-section. Count the test pin toward the six if it fits.

## Choose a print layout

**One piece.** Choose the file ending in `-Full.stl` from your deck's folder. The supported test slice occupied about 370 × 145 mm on a 400 mm square virtual bed. Leave extra room for the edges of extrusions, any skirt or brim and your printer's bed margins.

**180 mm cube.** Print all three files from the chosen deck's `Small-bed` folder on separate plates, plus six copies of the joiner. Center the pieces individually with their flat bases down. Use the same material and scale throughout.

| Piece | Approximate size (mm) |
| --- | --- |
| A · Shenron bow | 160.8 × 140.1 × 177.1 |
| B · center | 92.0 × 140.8 × 76.2 |
| C · curled stern | 130.3 × 137.6 × 128.1 |

The supported bow toolpaths occupied about **166 × 145 × 177.2 mm**. Check the usable Z height on your printer. A thick raft could use up the remaining clearance.

![The three parts and six alignment pins](Assembly.png)

## Slice and assemble

1. Start with a 0.4 mm nozzle, 0.16 mm layers, a 0.20 mm first layer, three perimeters, five top and bottom layers, and 12% cubic infill. The test slice used snug supports at 42° from horizontal, a 0.2 mm contact gap and two interface layers. The pin used a 3 mm brim with supports off.
2. Inspect supports in the preview, especially at the muzzle, mouth, whiskers, mane, antlers, oars, stern curl and waves. Remove support material in small sections. Steady the whiskers close to the cut as you work, and avoid pulling on the tips or teeth.
3. For the split kit, clean the sockets and leave the mating surfaces unpainted. Dry-fit three pins per seam with a flat face horizontal and about half the pin exposed. Each pin measures 16.5 mm long and about 7.17 mm across the flats.
4. Check both seams, the base and the deck on a flat surface. Bond the mating surfaces with an adhesive suited to your material. Let it cure fully before loading the rack.

## Painting

The Blender scene and renders show the color scheme. STL files carry geometry only. On each side, work from the bow to the stern, alternating **tangerine orange** and **deep purple**, starting and ending with orange. Paint all fourteen metal centers the same blackened brass.

![Shield face, rim and metal center detail](Shields.png)

| Detail | Blender base color | Finish |
| --- | --- | --- |
| Four orange shields per side | `#FF7109` | Nearly black rims |
| Three purple shields per side | `#482156` | Deep purple on both flat faces with a dark turquoise rim (`#087E81`) |
| All fourteen shield centers | `#392936` | Blackened brass with a restrained metallic highlight |
| Head | `#276E3E` | Use muted greens with a satin finish. Dry-brush a trace of worn ochre along raised scales. Pick out the red eyes, cream jaw, gold throat and brown antlers. |

![Shield pattern and head in profile](Profile.png)

Use the [close-up](Head.png) and [front view](Front.png) for the facial details. The head was modeled with [Bandai's Shenron figure](https://tamashiiweb.com/item/12179/?wovn=en) as a visual reference. Keep paint out of the seats.

## Blender and checks

Open the standalone Blender file in Blender 4.5 LTS. If using the GitHub version, open `Shenron.blend` with `Jar-meshes.blend` and `Vial-meshes.blend` beside it. Those libraries hold the fused printing meshes. The painted sculpture lives in the main file.

View Layers 01–03 show the ribbed, recessed and loaded decks. Layers 04–07 contain the one-piece and split print meshes for each deck. Layer 08 holds a joiner and 09 the gauge. Press Home to frame small pieces. To render a different layer, enable it for rendering and disable layer 01.

The painted components overlap. The fused print layers are independent snapshots. Rebuild them if you change the sculpture's shape. To re-export a print mesh, use Selection Only, scale 1.0 and Scene Unit off. One Blender unit represents one millimeter. Check the size in the slicer.

The eight ship meshes passed solid and self-intersection checks, digital container clearance tests and PrusaSlicer 2.9.4 slicing. The gauge and pin are identical to the previously checked originals. Physical fit, support removal and load capacity remain untested.
