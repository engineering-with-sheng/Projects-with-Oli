# Oliver Express · straight maglev shuttle

[Drive the shuttle](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/) · [Full-size magnet layout](placement.svg) · [Lift calculation](physics.md)

The 174 mm double-ended train rides over a 600 mm T-shaped guideway. A gentle push sends it either way. Two hand levers catch the nose at the stops, with a fixed buffer beyond each. The platform is at the left stop. A removable streamlined shell lets Oliver put paper riders inside. This edition replaces the curved parts.

![How the guideway fits inside the train](section.svg)

## Buy and prepare

- One 10 ft roll of **12.7 × 3 mm flexible maglev strip, uniformly magnetized through its thickness**. Ask for north on one whole face and south on the other. Check dimensions and polarity before buying. [Small-roll example](https://www.ebay.com/itm/318886801289) · [Classroom bulk example](https://rochestermagnet.com/shop/science-projects/120-x-0-500-x-100-plain-mc-detail/). Alternating-pole fridge tape can stick or lock. Total length used is 1,328 mm.
- PLA, a flat 720 × 260 mm board, thin double-sided adhesive film compatible with flexible magnets, plastic glue for PLA, clear tape, paper, ruler, marker, scissors and kitchen scale. Optional blue and black vinyl tape for the livery.
- Two M4 × 35 mm pan-head screws, two thin washers and two standard M4 hex nuts for the pivots. Two M4 × 20 mm pan-head screws serve as loose locking pins. Nylon hardware avoids magnetic attraction.
- An adult handles cutting, bonding, small fasteners and magnets. Secure the pads, inspect them before use and keep magnets and small parts away from young children and pets. Keep fingers clear of the gates.

## Print in millimetres as supplied

Try one track section and the car before printing the full railway. Start with a 0.4 mm nozzle, 0.2 mm layers and 12–15% infill. Use two walls for the body and three for the other parts. The shell halves rest on their centre seams. Preview overhangs and use local supports inside the curved sides where needed. Clean the sliding faces and remove any elephant foot.

| Parts | Quantity | Assembly orientation |
|---|---:|---|
| [T guideway](track.stl) | 4 | Turn broad face up |
| [Frame](frame.stl) and [keepers](keeper.stl) | 1 + 2 | Skirts downward, keepers underneath |
| [Port](port.stl) and [starboard](starboard.stl) | 1 each | Join at roof centre |
| [Platform](platform.stl) | 1 | Solid deck up |
| [Pivot](pivot.stl), [lever](lever.stl), [buffer](buffer.stl) | 2 each | Nut recess down, wide grip towards operator |

## Build the suspension first

1. Label one broad face A before cutting. Cut two **600 mm** continuous strips and four **32 mm** pads. Check that A repels A. Use the [A4 layout](placement.svg) at actual size. Verify the scale bar.
2. Set the frame upside down. Centre the four pads 50 mm fore and aft of the car centre and 23 mm to either side. Bond the unmarked backs with equal adhesive thickness. Keep A exposed. Add a thin retaining tape over the pads. Avoid overlaps on the working faces.
3. Glue one keeper flat to the foot of each 144 mm skirt, flush with the outside face and extending inward. Let cure. The result wraps underneath the track flange. Slide it onto the bare guideway **from the end**. Check free movement. The nominal clearance is 0.6 mm per side. Add thin smooth tape to the vertical rubbing faces only if needed. Maintain clearance at all seams.
4. For a one-section test, support the long strips with spare flat material at the same height on either side. Temporarily tape them A up across the guideway, centres 9 mm from each outer edge. Slide the frame on. Fit the body before judging the gap. An empty frame can press against the keepers.
5. Glue the shell halves to each other along the roof seam. Keep the shell removable using two small matching tabs of clear tape on the sides. Add a dark canopy, blue edging, a silver-white body and a black window band. Cover the floor openings with a light paper insert. Keep riders and any trim weights low and centred.
6. Check the [four-corner test](physics.md) before proceeding. Align four guideways against a straightedge on the board, fix the feet securely and bond both long strips across all joints. Slide the train on before mounting the buffers.

## Station and twin lever gates

Use the board centre as the origin. Stand facing the platform. Measure x rightwards and y away from you, in mm. The beam runs from x = −300 to +300 along y = 0. Keep all mounting adhesive thin and even.

| Item | Location |
|---|---|
| Left and right pivot centres | x = −264 and +264, y = −61 |
| Platform centre | x = −172, y = −63. Long side parallel to track |
| Backup buffer contact faces | x = −301 and +301. Both span y = +5 to +29, feet pointing away from the track ends |

1. Orient each pivot block with its three offset sockets towards you, left and right. Seat the nut in the bottom recess. Fit the 35 mm screw with washer through the lever pivot, 72 mm from its narrow tip. Adjust until free without wobble. Verify nut engagement and a flush base before bonding.
2. To close, point the narrow end across the beam. Drop the short screw through the grip-side hole into the front socket. To open, lift the pin and turn the narrow end towards the nearest end of the line. Pin the handle in the opposite side socket. Both levers operate entirely by hand. Do not force or thread the drop pins.
3. Test the sweep before gluing the bases. The lever underside is 28 mm above the board and the platform is 25 mm high. Clear the grip area of passengers. Fix the buffers firmly. Use gentle pushes only.
4. With both gates closed the car centre travels 344 mm between stops. Board at the left, push right and push back from the right. A closed gate behind the train allows departure. Open a gate to reach the backup buffer. Return the car inside the stop before closing it. There is no automatic propulsion.

The simulator loads these STLs. Its magnet view exposes the four pads. Blue and dark glazing are surface colours to apply after printing. Regenerate all meshes with Python, manifold3d, numpy and trimesh by running design.py. It also checks gate sweeps and stops. The physical build has not been tested.
