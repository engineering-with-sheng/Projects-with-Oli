# Oliver Express · build a floating train

[Open the 3D simulator](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/) · [End view](section.svg)

Can Oliver slide paper underneath a train while it stands still? Two pairs of magnetic strips carry the weight. Side guides keep the car centred and a finger push gets it moving. No battery or motor. This is a prototype awaiting a physical lift test.

![Train cross section](section.svg)

## Shopping list

- One 10 ft roll of **single-pole-per-face maglev strip**, 1/2 inch wide, approximately 0.12 inch thick (12.7 × 3 mm). Ask for north on one broad face and south on the other. Ordinary multipole fridge tape can lock together. [10 ft buying example](https://www.ebay.com/itm/318886801289) · [Manufacturer example in bulk for classrooms](https://rochestermagnet.com/shop/science-projects/120-x-0-500-x-100-plain-mc-detail/). Confirm dimensions and shipping before ordering. Only 1.416 m is needed.
- About 125 g PLA plus printing allowance, thin double-sided mounting tape compatible with flexible magnets and PLA, clear packing tape, ruler, marker, scissors and a flat table. Optional paper and a kitchen scale.
- Adult handles cutting and bonding. Keep magnets and offcuts away from young children and pets. Inspect before each use and put away any part with a loose strip.

## Print and test one section first

Print flat as supplied in mm, PLA, 0.4 mm nozzle, 0.2 mm layers, two walls, 10% infill, no supports. The windows use short bridges. Remove any brim and smooth guide seams.

| File | First test | Full build total |
|---|---:|---:|
| [150 mm guideway](track.stl) | 1 | 4 |
| [110 mm open train](oliver-express.stl) | 1 | 1 |
| [End fence](stop.stl) | 0 | 2 |

1. Check the bare car slides inside the track. The nominal clearance is 0.6 mm per side. Sand any rubbing edges.
2. Flatten the roll. Mark the same broad face **A** along the whole strip before cutting. Cut two 600 mm rails and two 108 mm train strips. Hold two pieces A to A and check for repulsion.
3. Turn the train upside down. Centre the short strips lengthwise, A visible. Their centre lines sit 7.4 mm from each outer side. Bond the unmarked backs flat. Secure ends with thin clear tape wrapped over the ends of the car.
4. Temporarily lay the long strips through one section A up with equal overhang at both ends. Centre each 8 mm from its nearest inside wall, just outside the raised locating ribs. Tape down temporarily. Lower the train over the middle. Look end-on for daylight or slip paper between the magnets. Keep the train still for this test.
5. If stuck, recheck polarity first. If it barely lifts, remove cargo, check for a curled strip and try thinner mounting tape. Check lift with just the loose strips before reprinting. Weak material may need replacing. If it tilts, check both spacings and centre the load.

## Finish the 600 mm line

Butt four sections against a straightedge, tape across the underside seams and fasten to the table. Bond the two continuous rails as above. Secure the ends with clear tape. Butt a fence against each end with its upright facing the train and tape the feet to the table. Start with gentle pushes. The open top accepts a small paper passenger.

## Oliver's experiment

Predict what will happen when you double the load. Add weighed paper in the middle, measure the gap with paper layers, and repeat each run three times with the same starting point. Record the first load that touches down. The simulator uses an illustrative force curve, so compare the trend with your measurements.

| Added grams | Paper layers that fit | Glide distance (cm) |
|---|---|---|
| 0 | | |
| 5 | | |
| 10 | | |

To regenerate the checked-in models, install manifold3d, trimesh and numpy and run python design.py. The [simulator source](../robot-sim/maglev/) imports these files directly.
