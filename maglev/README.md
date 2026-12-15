# Oliver Express · build a magnetic shuttle

**Design by Sheng Qi and Oliver**

For educational purposes only. Not for use on a real engineering project.

[Engineering drawings · 22 sheets](../robot-sim/public/oliver/Engineering-Drawings.pdf) · ANSI B, third angle, metric. OE-020 and OE-021 give proposed tolerances and worst-case fits. Confirm them with actual printed parts.

[Open the simulator](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/) · [Download the illustrated manual](https://engineering-with-sheng.github.io/Projects-with-Oli/oliver/Oliver-Express.pdf) · [Get the STL kit](https://engineering-with-sheng.github.io/Projects-with-Oli/oliver/Oliver-STLs.zip)

[![Looping animation of the train and railway being assembled](assembly.gif)](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/assembly.html)

[Watch the assembly live](https://engineering-with-sheng.github.io/Projects-with-Oli/maglev/assembly.html) · [Download the video](assembly.mp4)

![Curved body at the station](boarding.png)

Build a straight 600 mm railway for a reversible, hand-pushed car with two locking lever gates. The car has two sliding doors, four seats, removable riders, two cargo baskets and a single lift-off body and roof. Choose **Curved** or **Sharp**. Only shell.stl changes. The same hardware, suspension and station fit both.

![Sharp body at the station](sharp.png)

[Bench workbook](../robot-sim/public/oliver/Bench-Test.pdf) · [Train science](../robot-sim/public/oliver/Train-Science.pdf)

Use the R3 kit together. The three-lane beam, roller shoe, lever and board templates replace the previous versions.

## Before ordering

The [CHUNNIAO 10 ft single-pole-per-face maglev roll](https://snapklik.com/en-ca/product/monopolar-magnetic-tape-1-2-for-maglev-train-science-project-replacement-thickness-0-12-inches-length-10-feet/0UPY4PZ7CAP85) is specified as flexible, non-adhesive and anisotropic. Require 1/2 inch width, 0.12 inch thickness and one pole per broad face. Nominal dimensions are 12.7 × 3.048 × 3048 mm. Check the listing and checkout currency. No measured lift curve is published there. Multipole fridge tape is unsuitable.

One roll supplies two 132 mm and one 70 mm car strips, three 296 mm test rails and three 596 mm full rails. The deck and shoe enclose the train strips. The two buffer wings close both ends of the track tunnels. Channels are 13.4 × 3.4 mm. Lane centres are 23 mm apart.

The manual includes a Canadian parts and tools budget, links, 10 illustrated steps and three full-size drill templates. An adult must manage the printer, magnets, small parts, drilling and fasteners. Secure all magnets and scraps away from children. If swallowing is suspected, seek immediate medical attention. [Health Canada guidance](https://www.canada.ca/en/health-canada/services/toy-safety/magnets.html)

## Build sequence

1. Use one spool of Bambu Lab PLA Basic or PETG HF. Print one beam first and test a strip offcut. Open **Shared** plus **one** body folder in the ZIP. Follow [PRINT.txt](PRINT.txt). Use 100% scale in millimetres and a bed that fits the 174 mm deck and height for the 174 mm shell. Check your printer's usable area. The supplied rotations passed the 45° geometry check.
2. Follow the [body guide](body.md). Reuse both beams from the short test. An adult checks all magnet enclosures and screws.
3. Use the manual templates on a 720 × 260 × 12–13 mm flat board. Feed the three rails A/B/A up through the beams before mounting them. Install the platform and gates. Slide the car onto the track before installing the two fixed buffers.
4. Close both gates. Slide the doors open at the left platform. Load symmetrically, close the doors and push right. Push left to return. No motor or battery.

**Prototype status** — The [lift and stability model](physics.md) and CAD checks are digital. Print fit, actual magnet strength, sliding friction and durability require a physical build. Use the complete current kit together. Older components have different fasteners and magnet locations.

## Regenerate

With Python, numpy, manifold3d and trimesh installed, run the following inside this folder. The second command emits only the alternate shell in sharp/. The checks run against each complete assembly.

```sh
python design.py
python design.py --sharp
node check.mjs
```

`design.py` also writes `robot-sim/maglev/shell-view.stl`, a lighter shell for the web pages only. Always print `shell.stl`.

To re-render the assembly animation after changing a part, run `npm ci` and then `node scripts/render-assembly.mjs` inside `robot-sim`. This needs ffmpeg and Chrome or Edge.

[Simulator source](../robot-sim/maglev/) · [Published files](../robot-sim/public/oliver/) · [Manual build scripts](manual/)

## Rebuild the illustrated PDFs

From the manual folder, run art.py, figures.py, labplates.py, drawings.py, book.py and learn.py in that order with Python 3.12 in UTF-8 mode. Additional dependencies are VTK, Pillow, ReportLab, PyMuPDF and the Windows Arial and Trebuchet fonts. The drawing set supplies the third-angle illustration for the textbook.
