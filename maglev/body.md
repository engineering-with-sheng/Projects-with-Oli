# One-colour passenger car

![Double doors open on the platform side](boarding.png)

Use one spool of PLA for every part, including the people and cargo. The windshields, side windows, roof vents, grilles, door handles and floor treads are physical features. No paint, clear window film, metal door pins or flexible hinges are needed. PLA-compatible adhesive joins the fixed parts. Small figures and baskets require adult supervision.

![Modular body](exploded.png)

Select **Exploded view** in the [simulator](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/) to rotate the assembly. Doors are shown in their guides.

## Print list for one car

The lift-off shell uses seven panels plus two keys. The doors are additional. You can reuse the preceding sliding-door car's frame with two rectangular sockets, cabin and loose parts.

Print at 100% in millimetres using a 0.4 mm nozzle, 0.16–0.20 mm layers, two or three walls and supports off. Arrange as separate objects without changing their rotations. The longest part is the 174 mm frame. Try one wall and a door set first. Meshes passed closed-volume, bed contact and 45° overhang checks. Inspect the layer preview before printing. Physical fit has not been tested.

| Component | Copies | Purpose |
|---|---:|---|
| [Frame](frame.stl) + [keeper](keeper.stl) | 1 + 2 | Suspension and mounting sockets |
| [Wall](wall.stl) | 2 | Inside down, ribs up |
| [Roof](roof.stl) | 1 | Vents and raised ribs up |
| [Nose](nose.stl) | 2 | Open wedge, floor down |
| [Windshield](windshield.stl) | 2 | Print flat and mount at an angle |
| [Key](key.stl) | 2 | Broad head down, stem up |
| [Spacer](spacer.stl) | 2 | Deep ring behind each door pair |
| [Bezel](bezel.stl) | 2 | Thin front ring that retains both doors |
| [Door](door.stl) + [mirrored door](door-mirror.stl) | 2 each | One matched pair on each side |
| [Cabin](cabin.stl) | 1 | Four seats, two cargo bays and a centre aisle |
| [Passenger](passenger.stl) | 4 | Round feet fit the seat sockets |
| [Crate](crate.stl) | 2 | Open baskets for small payloads |

## Assemble the sliding doors

Build one side first. Each side has its own pair of hand-operated doors.

1. Lay one wall flat with the ribs up. Dry-fit the 2 mm thick spacer on the flat 58 × 24 mm surround. Centre the ring flush with the top and bottom edges, leaving 21 mm at each end. Its 54 × 20 mm opening forms the sliding channel.
2. Put one mirrored pair in the channel. The windows go up, handles face out and both handles sit close to the central joint. Place the 1.2 mm bezel on top. Its smaller opening overlaps the door edges. Hold it in place and slide the leaves apart with a fingertip.
3. Each leaf measures 13 × 19.4 × 1.3 mm and travels about 14 mm. The assembled track allows 0.6 mm total vertical play and 0.7 mm total depth play. Check the leaves move without twisting. If tight, remove any flared first-layer edges and lightly sand the back of each leaf.
4. Remove the loose pieces. Bond only the spacer to the surround. Let it cure. Replace the leaves, then attach the bezel using tiny dots of gel adhesive on the **outside corners** of the spacer. Keep glue out of the channel. Check movement again once cured. Repeat on the other side.
5. Close each pair manually with the meeting edges centred. The leaves slide independently. There is no spring or automatic lock.

## Assemble the lift-off body

![Four passengers and two open baskets with shell lifted](interior.png)

1. Complete the magnetic frame and keeper assembly in the [main guide](README.md). Centre the 110 × 42 mm cabin on top of the frame with the baskets towards the noses. Check the frame sockets remain clear.
2. Turn each key over and insert its stem from above through a nose floor. Test the fit in the frame sockets before gluing the heads to the noses. Leave the stems and frame free of glue.
3. Set the noses on the frame pointing outwards. Fit the walls between the tall ends, handles out and stripes below the windows. Check the outer faces are 67.2 mm apart.
4. Use the frame as a jig. Tack the vertical seams with gel adhesive, keeping it off the frame. Once set, lift straight up and reinforce the inside corners.
5. Glue the windshields to the sloping edges with the wide ends high, vents at the tips and raised details out. Glue the roof across the wall tops between the windshields, ribs up. Let cure before refitting.
6. Bond the cabin centrally to the frame. Drop the figures into the seat recesses. Lift the shell vertically to load baskets.
7. Each basket has about 15.6 × 17.6 × 9.8 mm inside. Keep loads below the rim. Start with equal pieces of paper in each basket. Place passengers in diagonal pairs for balance. Weigh the complete train and repeat the [gap test](physics.md) before running.
8. At the platform, hold the frame steady while moving the doors. Close them before departure. In the simulator, Open doors enables Board riders. Load crates and See cabin reveal the interior. The preview hides the shell for inspection and prevents driving with the doors open. The physical model relies on the operator for this check.
