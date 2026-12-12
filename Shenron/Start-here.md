# Shenron longship · printing and assembly

The completed ship measures **367.0 × 140.6 × 177.1 mm** at 100% scale. The long muzzle extends farther forward than the original dragon. The antlers have rounded ends and each whisker attaches to the snout and the mane. The tips are delicate. Lift the model by the wave base.

![Shenron with orange and violet shields](Shenron.png)

**If you already printed the original three-piece kit**, you can reuse the center, stern and six pins for the same deck. Replace just the unglued A-Bow section with its Shenron counterpart. The head itself is integral to the bow.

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
| A · Shenron bow | 160.7 × 140.0 × 177.1 |
| B · center | 92.1 × 140.7 × 76.3 |
| C · curled stern | 130.4 × 137.5 × 128.2 |

The supported bow toolpaths occupied about **166 × 145 × 177.2 mm**. Check the usable Z height on your printer. A thick raft could use up the remaining clearance.

![The three parts and six alignment pins](Assembly.png)

## Slice and assemble

1. Start with a 0.4 mm nozzle, 0.16 mm layers, a 0.20 mm first layer, three perimeters, five top and bottom layers, and 12% cubic infill. The test slice used snug supports at 42° from horizontal, a 0.2 mm contact gap and two interface layers. The pin used a 3 mm brim with supports off.
2. Inspect supports in the preview, especially at the muzzle, mouth, whiskers, mane, antlers, oars, stern curl and waves. Remove support material in small sections. Steady the whiskers close to the cut as you work, and avoid pulling on the tips or teeth.
3. For the split kit, clean the sockets and leave the mating surfaces unpainted. Dry-fit three pins per seam with a flat face horizontal and about half the pin exposed. Each pin measures 16.5 mm long and about 7.17 mm across the flats.
4. Check both seams, the base and the deck on a flat surface. Bond the mating surfaces with an adhesive suited to your material. Let it cure fully before loading the rack.

## Painting

The Blender scene and renders show the color scheme. STL files carry geometry only. On each side, work from the bow to the stern, alternating **tangerine orange** and **royal violet**, starting and ending with orange. Keep the central metal bosses distinct from the colored faces.

| Detail | Blender base color | Finish |
| --- | --- | --- |
| Four orange shields per side | `#FF7109` | Nearly black rims and dark bronze centers |
| Three violet shields per side | `#8345BC` | Dark aubergine rims (`#482156`) and rose-gold centers |
| Head | `#1A803D` | Vary the greens across the mane and scales. Pick out the red eyes, cream jaw, gold throat and brown antlers. |

![Shield pattern and head in profile](Profile.png)

Use the [close-up](Head.png) and [front view](Front.png) for the facial details. The head was modeled with [Bandai's Shenron figure](https://tamashiiweb.com/item/12179/?wovn=en) as a visual reference. Keep paint out of the seats.

## Blender and checks

Open the companion Shenron.blend in Blender 4.5 LTS. View Layers 01–03 show the ribbed, recessed and loaded decks. Layers 04–07 contain the one-piece and split print meshes for each deck. Layer 08 holds a joiner and 09 the gauge. Press Home to frame small pieces. To render a different layer, enable it for rendering and disable layer 01.

The painted components overlap. The fused print layers are independent snapshots. Rebuild them if you change the sculpture's shape. To re-export a print mesh, use Selection Only, scale 1.0 and Scene Unit off. One Blender unit represents one millimeter. Check the size in the slicer.

The four new meshes passed solid and self-intersection checks, digital container clearance tests and PrusaSlicer 2.9.4 slicing. The other six files are identical to the previously checked originals. Physical fit, support removal and load capacity remain untested.
