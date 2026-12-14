# Will Oliver Express float level?

**Design prediction, pending physical measurement.** The photos inform the body and wraparound beam. They do not reveal the internal magnets. This model separates magnetic lift from mechanical guidance. [How full-scale maglev works](https://www.energy.gov/articles/how-maglev-works) and the [Science Buddies guided-strip experiment](https://www.sciencebuddies.org/science-fair-projects/project-ideas/Phys_p093/physics/maglev-train-weight?mode=procedure) provide background. The train uses a hand push for propulsion.

## Force and moment balance

Four equal pads act at x = ±34 mm and y = ±23 mm. For a centred load the opposing moments cancel. A lower corner has a smaller gap, which increases its upward force. Both pitch and roll have restoring moments in this model. The magnetic field alone cannot be relied on to centre the train laterally. If it drifts, one skirt supplies a reaction force. Long skirts also constrain yaw. Keeper lips overlap the flange by 6.8 mm per side and arrest excessive rise or tipping. Side contact can add drag.

The simulation integrates the vertical force between uniform magnetic pole sheets across the strip width, treating the rail as infinitely long. For width w, face spacing d and lateral offset u, define F(x) = x atan(x/d) − d ln(1 + (x/d)²)/2 and S(d) = F(u+w) + F(u−w) − 2F(u). Four pads of length L give total lift

    4 L Br² [S(g) − 2 S(g+t) + S(g+2t)] / (2 π μ₀)

Use SI units. Thickness t = 3.048 mm, width w = 12.7 mm and length L = 48 mm. The assumed effective remanence Br = 0.16 T needs calibration. The supplier gives dimensions and polarity, but no load-versus-gap measurements.

The rail and pad cases each add 4 mm including their 0.6 mm skins. If the opposing strips sit against their backings, the face separation equals the measured **air clearance between covers plus 1.904 mm**. The frame underside floats at 26 mm plus that clearance. The keeper tops sit 17 mm below the frame, so their clearance under the flange is 5 mm minus the air gap. The static model clips at contact in either direction.

| Total mass | Weight | Ideal lift per pad | Air between covers |
|---|---:|---:|---:|
| 135 g | 1.324 N | 0.331 N | 2.07 mm |
| 150 g | 1.471 N | 0.368 N | 1.60 mm |
| 155 g | 1.521 N | 0.380 N | 1.45 mm |
| 170 g | 1.668 N | 0.417 N | 1.07 mm |

Use the scale reading for the actual build. The simulator starts with 150 g for Curved and 135 g for Sharp. These are illustrative. The ideal calculation ignores cross-rail fields, impact, friction and end effects. The car is constrained level in the animation. Run node check.mjs to test the sign of small-angle restoring moments for ±0.01 radians at the four masses, centred and displaced 0.6 mm, with an assumed centre of gravity 25 mm above the lift plane. This does not guarantee stability under dynamic or off-centre loads.

## Four-corner test

Use paper shims of measured thickness at the four corners while an adult holds the two-beam line level. Target 1–3 mm air clearance with no more than 0.5 mm difference and at least 1 mm of space at the keepers. Check with and without cargo. Stop if the cases or keepers rub. Check polarity, flatness, screw projection, actual magnet size and load distribution. A material with inadequate lift needs re-evaluation before extending the line.
