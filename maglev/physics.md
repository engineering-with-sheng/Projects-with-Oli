# Will Oliver Express float level?

**Design prediction, pending physical measurement.** The photos inform the body and wraparound beam. They do not reveal the internal magnets. This model separates magnetic lift from mechanical guidance. [How full-scale maglev works](https://www.energy.gov/articles/how-maglev-works) and the [Science Buddies guided-strip experiment](https://www.sciencebuddies.org/science-fair-projects/project-ideas/Phys_p093/physics/maglev-train-weight?mode=procedure) provide background. The train uses a hand push for propulsion.

## Force and moment balance

Two 132 mm car strips sit 23 mm either side of the centreline. With a centred load the two sides share the weight. For the pitch check, each strip is approximated by two equal halves acting at an effective arm of 38 mm (132 divided by the square root of 12). The shoe guides provide lateral reactions. Their 2.8 mm return lips run beneath the beam. Contact can add drag. The animation assumes level attitude and no guide friction beyond the illustrative horizontal drag.

The simulation integrates the vertical force between uniform magnetic pole sheets across the strip width, treating the rail as infinitely long. For width w, face spacing d and lateral offset u, define F(x) = x atan(x/d) − d ln(1 + (x/d)²)/2 and S(d) = F(u+w) + F(u−w) − 2F(u). Two strips of length L give total lift

    2 L Br² [S(g) − 2 S(g+t) + S(g+2t)] / (2 π μ₀)

Use SI units. Thickness t = 3.048 mm, width w = 12.7 mm and length L = 132 mm. The assumed effective remanence Br = 0.16 T needs calibration. The supplier gives dimensions and polarity, but no load-versus-gap measurements.

Each 3.4 mm channel has an integral 1.2 mm barrier. With both 3.048 mm magnets against their backing surfaces, pole gap is air clearance plus 3.104 mm. The shoe bottom is at 22.6 mm plus clearance. Its deck is 4.6 mm higher. The top of each keeper is 18 mm below deck, allowing 4.8 mm vertical travel before contact.

| Assumed total mass | Ideal air gap at 160 mT |
|---|---:|
| 165 g | 1.42 mm |
| 185 g | 0.88 mm |
| 193 g | 0.69 mm |
| 205 g | 0.42 mm |

These masses and magnet strength are estimates. Weigh the printed assembly and enter its actual mass. The supplier gives no lift curve. The model ignores cross-rail fields, impacts and end effects. Run node check.mjs to verify small-angle restoring moments at four loads and two lateral offsets. Friction and uneven loading can still cause drag and tilt.

## Test first

An adult should check both ends of each strip with paper shims on a two-beam test track. Aim for 0.5–2 mm free air and no more than 0.5 mm difference across corners. Check that neither hook rides on the flange. Remove cargo and recheck polarity and flatness if necessary. Do not proceed with the full build if the shoe drags or the shell unseats.
