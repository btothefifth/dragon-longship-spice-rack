# Dragon longship · printing and assembly

The finished ship measures **351.4 × 140.6 × 175.5 mm** (length × width × height). Its proportions come from five photographs. The overall scale, underside, clearances and joints are estimates or design choices. The model has been checked digitally and sliced. It has not been physically printed or load tested.

## Choose a deck

Measure the widest part of your sealed container, including its lid. Keep the spices inside their containers. The artwork in the renders is a guide for painting the print. STL files contain shape only.

| Folder under Print | Container size at 100% | Design |
|---|---|---|
| Vial | Up to fourteen round vials, 21 mm outside diameter | Closest to the photos. Eight stepped ribs form seven bays. Each bay takes one vial on the centerline or two side by side. The narrowest gap is 22.4 mm. |
| Jar | Five round jars, 40 mm outside diameter | Five 41.4 mm diameter seats, about 5 mm deep, spaced 43 mm apart. The shortened ribs leave the centers clear. |

![Five-jar arrangement](Jars.png)

**Try the gauge first.** Print `Print/Fit-check.stl` and one `Print/Joiner-print-six.stl` at 100% in millimeters. The ring checks the jar base, the parallel rails check the vial width and the horizontal hex socket checks the joiner. Clear any support or first-layer flare before testing. The gauge tests each item separately. Check that adjacent caps will also clear. If a joiner is tight, adjust only its cross-section or lightly sand its flats. Save the test joiner for assembly if it fits.

## Choose one print route

**Large bed.** Print the single file ending in `-Full.stl` in your chosen folder. In the test slice the supported print occupied about 355 × 145 mm, before extra bed margins. Check the slicer preview for your machine.

**180 mm cube or larger.** Print A, B and C from the same `Small-bed` folder on separate plates. Print **six** copies of the joiner in total. All pieces are already oriented with the flat face down. Center each piece on its bed. Use the same scale and material throughout.

| Section | Approximate envelope (mm) |
|---|---|
| A · dragon bow | 145.1 × 140.0 × 175.6 |
| B · center | 92.1 × 140.7 × 76.3 |
| C · curled stern | 130.4 × 137.5 × 128.2 |

![The three sections and six registration pins, shown apart](Assembly.png)

1. Slice with supports enabled. Check the jaw, individual teeth, horns, lower oar edges, stern curl, knotwork and waves. The bow needs 176 mm of usable height. Avoid a thick raft on a 180 mm printer.
2. Remove supports before joining. Work carefully around the pointed features. Clear all six socket pairs and keep the joint faces free of paint.
3. Dry-fit three identical pins per seam. Each pin is 16.5 mm long and about 7.17 mm across the flats. Start with the flat sides horizontal and about half the pin exposed. The pins align the pieces. They are a clearance fit.
4. Place all three pieces on a flat surface. Check that the seams close, the bottom stays level and the deck lines up. Bond the mating surfaces with adhesive suitable for your print material and allow it to cure before loading the rack.
5. To match the photographs, paint the hull in dark walnut, alternate red and lilac shields, then dry-brush pale blue over the wave ridges and gold over the horns and interlace. Keep paint out of the container seats.

## Test slice

PrusaSlicer 2.9.4 completed all ten STL files. The reference setup used a 0.4 mm nozzle, 0.16 mm layers, 0.20 mm first layer, three perimeters, five top and bottom layers, 12% cubic infill and snug supports at 42° from horizontal. The joiner used a 3 mm brim and no supports. Review your own printer profile and support access. No machine-specific G-code is included.

All exported files were reopened and checked for a single closed, outward-facing solid with no detected self-intersections. The container clearances were tested with vertical cylinders. All six kit sections, including supports, fit the test bed. The full models used a 400 mm square virtual bed. These checks cannot establish physical tolerances, strength or support removal on a specific printer.

## Blender

Open the companion Blender 4.5 LTS file and use the **View Layer** selector in the upper right. Layers 01–03 show the editable sculpture with the original ribs, jar wells or demonstration jars. Layers 04–07 show the matching single and split print meshes. Layer 08 contains one joiner and 09 contains the gauge. Press Home to frame the small parts. The ribbed version is enabled for rendering by default. To render another version, enable that layer and disable the original for rendering.

The studio and sample containers are excluded from the supplied STLs. Painted components overlap. The fused print layers are independent snapshots, so editing the sculpture does not update them. For re-export from a print layer, select one mesh and use Selection Only, scale 1.0 and Scene Unit off. One Blender unit represents 1 mm. Check the imported dimensions in your slicer.
