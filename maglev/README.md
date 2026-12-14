# Oliver Express · circular maglev railway

[Run the 3D station simulator](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/) · [Cross section](section.svg) · [Rail placement template](template.svg)

Twelve 30° sections form a 529.2 mm outside diameter loop. The curved, open-top car follows a 240 mm radius. Like magnetic poles provide lift, side guides constrain the car and a gentle push starts it. At the platform a hand lever swings a barrier across the line. A removable pin takes the stopping load. No power, motor or electronics.

**Prototype.** Try one section first. Real lift and coasting distance depend on the strips, guide friction, alignment and load. Expect to give extra pushes on curves.

## Gather

- About 400 g PLA including margin, a flat 650 × 650 mm board, thin double-sided tape for flexible magnets and PLA, thin clear packing tape, ruler, string, scissors, marker and paper.
- At least 3.4 m of **single-pole-per-face maglev strip**, 12.7 mm wide and about 3 mm thick. Two [10 ft rolls](https://www.ebay.com/itm/318886801289) allow for spares. [Bulk classroom example](https://rochestermagnet.com/shop/science-projects/120-x-0-500-x-100-plain-mc-detail/). Confirm dimensions and shipping. Ask for north on one broad face and south on the other. Multipole fridge tape may lock together.
- One M4 × 25 mm pan-head screw, M4 washer under the head, standard M4 hex nut and one M4 × 20 mm pan-head screw as a removable drop pin. Prefer nylon hardware near magnets. Colour the pin head yellow.
- Adult handles cutting, assembly and the loose pin. Keep magnets, offcuts and small parts away from young children and pets. Inspect bonds before use. Keep fingers out of the lever sweep.

## Print flat as supplied

Use PLA, 0.4 mm nozzle, 0.2 mm layers, three walls, 15% infill, no supports. Smooth any brim or sharp seam. Print one car and one section before committing to the loop.

| Part | Total | Placement |
|---|---:|---|
| [Curved guideway](track.stl) | 12 | Walls up |
| [Curved train](oliver-express.stl) | 1 | Windows up |
| [Boarding platform](platform.stl) | 1 | Flip after printing so the solid deck faces up |
| [Pivot block](pivot.stl) | 1 | Large nut recess underneath |
| [Lever and gate](lever.stl) | 1 | Wide grip outside the circle |

## Fit the magnets

1. Flatten the roll and label the same broad face A before cutting. Check that A repels A across rolls. All pieces have A visible after bonding, including on the upside-down car.
2. Print [the template](template.svg) at actual size on A4. Check the scale bar. Cut rectangles across the strip. Short straight tiles follow the curve without twisting. Use the same thickness of adhesive throughout.

| Location | Inner rail, 225 mm radius | Outer rail, 255 mm radius |
|---|---|---|
| Each section | 5 × 22 mm | 5 × 25 mm |
| Car underside | 4 × 22 mm | 4 × 25 mm |
| Full project | 64 × 22 mm | 64 × 25 mm |

3. Centre each row 15 mm either side of the track centre. The raised ribs face the middle between rows. Each track section has a tile at its midpoint and two more each way, spaced 6° apart. The train has a joint at its midpoint. Mark centre positions with the template and bond flat. Cover each row with a thin layer of clear tape, securing edges without bunching.
4. Lower the car onto one section. Check for daylight or slip paper between the strips. If it sticks, check polarity. If it drags, check for proud tape, twisted tiles, weak magnets or a rubbing wall. Test without passengers first.
5. Mark the board centre. Draw the outer track edge with string at 264.6 mm. Dry-fit all twelve pieces, align the walls flush and tape to the board. Check every joint by sliding the car slowly around the loop.

## Build the station

Stand at the front of the board looking toward the centre. The train arrives from your left and departs to your right. Put the **middle** of one track section at six o'clock.

1. Place the pivot block on that six o'clock radius, centre 292 mm from the board centre. Leave 2.4 mm between the block and guide at the closest point. The two small offset holes face you and your left respectively.
2. Fit the nut into the recess under the block. Pass the 25 mm screw through the washer, the lever's central pivot hole (72 mm from the narrow tip) and the block. Engage the nut. Adjust until it turns freely with little wobble. Check the screw stays flush with or recessed into the bottom of the block and the nut stays seated. Secure the block firmly with thin double-sided tape.
3. **Closed** — point the narrow arm toward the circle centre. Drop the 20 mm screw through the handle hole into the front socket. Do not thread it in. The gate underside is 20 mm above the board and clears the 18.6 mm guides. Check the train nose contacts the arm.
4. **Open** — remove the pin and move the grip left through a quarter turn. The barrier swings right, clear of the line. Drop the pin into the left socket. If holes are tight, clear print burrs before use. Check both positions before running.
5. Tape the platform outside the track on the arrival side, with its curved inner edge about 1.4 mm from the guide. Leave about 5 mm between its right end and the block. Add a yellow paper line along the platform edge. Fold four small paper passengers and place them on the deck.
6. With the gate locked closed, set the car against it. Lift the passengers into the open top, distributing weight evenly. Open and pin the lever, then gently push. Wait until the car is well clear before closing and pinning the gate for its return. Never swing it into a moving train.

## Oliver's experiment

Try zero, two and four passengers. Record the gap in paper layers and the number of pushes per lap. Which change helps more, smoothing a joint or reducing weight?

The simulator uses the printable models and an illustrative lift curve. It assumes four riders add 4 g. Real paper passengers may weigh less. Regenerate the meshes and template with Python, manifold3d, numpy and trimesh by running design.py. [Simulator source](../robot-sim/maglev/)
