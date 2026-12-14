# Will Oliver Express float level?

**Design prediction, pending physical measurement.** The photos inform the body and wraparound beam. They do not reveal the internal magnets. This model separates magnetic lift from mechanical guidance. [How full-scale maglev works](https://www.energy.gov/articles/how-maglev-works) and the [Science Buddies guided-strip experiment](https://www.sciencebuddies.org/science-fair-projects/project-ideas/Phys_p093/physics/maglev-train-weight?mode=procedure) provide background. The train uses a hand push for propulsion.

## Force and moment balance

Four equal pads act at x = ±50 mm and y = ±23 mm. For a centred load the opposing moments cancel. A lower corner has a smaller gap, which increases its upward force. Both pitch and roll have restoring moments in this model. The magnetic field alone cannot be relied on to centre the train laterally. If it drifts, one skirt supplies a reaction force. Long skirts also constrain yaw. Keeper lips overlap the flange by 6.8 mm per side and arrest excessive rise or tipping. Side contact can add drag.

The simulation integrates the vertical force between uniform magnetic pole sheets across the strip width, treating the rail as infinitely long. For width w, face spacing d and lateral offset u, define F(x) = x atan(x/d) − d ln(1 + (x/d)²)/2 and S(d) = F(u+w) + F(u−w) − 2F(u). Four pads of length L give total lift

    4 L Br² [S(g) − 2 S(g+t) + S(g+2t)] / (2 π μ₀)

Use SI units, t = 3 mm, w = 12.7 mm and L = 32 mm. Br = 0.16 T is an assumed effective remanence, not a supplier rating or a surface field measurement. The model ignores cross-rail fields, rail ends, magnetic material response, pitch during impact and friction when finding equilibrium. Bisection balances lift with weight between 0 and 7 mm. Outside that range a contact reaction is required. The simulation holds the car level and does not integrate tilt dynamics.

| Total mass | Weight | Lift per pad | Estimated gap |
|---|---:|---:|---:|
| 83 g | 0.814 N | 0.204 N | 4.24 mm |
| 87 g | 0.853 N | 0.213 N | 4.02 mm |
| 98 g | 0.961 N | 0.240 N | 3.49 mm |
| 103 g | 1.010 N | 0.253 N | 3.28 mm |
| 107 g | 1.050 N | 0.262 N | 3.12 mm |
| 109 g (estimated modular car) | 1.069 N | 0.267 N | 3.04 mm |
| 114 g (four riders and two empty crates) | 1.118 N | 0.280 N | 2.86 mm |

At 83 g the total vertical stiffness is about 0.175 N/mm. Allowing a centre of gravity 25 mm above the lift plane gives small-angle restoring stiffness k × arm² − weight × height of about 0.072 N·m/rad in roll and 0.416 N·m/rad in pitch. Run **node maglev/check.mjs** from the repo root to check both tilt directions at eight masses, centred and displaced 0.6 mm. These static checks do not guarantee stability with mismatched magnets or moving loads.

## Four-corner test before running

1. Weigh the assembled train including magnets, shell, adhesive and riders. Check the track is level. Keep the shell attached and use nonmagnetic paper shims of measured thickness to gauge the air gap at all four pads. Check the keeper gaps too.
2. Target 2–5 mm of air, at least 1 mm of clearance under each flange and no more than 0.5 mm difference between corners. These are build targets. Actual available travel equals 13 mm minus both magnet thicknesses and all tape and adhesive in the gap stack. With bare 3 mm strips the upper limit is 7 mm.
3. If one corner sits low, check for a twisted frame, mismatched pads or uneven adhesive. Move the load towards the high side. If the whole train sits low, reduce weight or lengthen all four pads equally, keeping the centres unchanged. If it rides on the keepers, shorten the pads equally or add small centred nonmagnetic weights. Recheck after each change. The simulator assumes 32 mm pads.
4. Gently depress each end and side and release. Verify return without binding. Repeat at both stations and every joint, first empty and then loaded. If it scrapes, jams or rests on a keeper, correct it before running. Trim the simulator's effective remanence to match one measured gap and compare its prediction with a second load.

| Position | Left front | Right front | Left rear | Right rear | Keeper clearance |
|---|---|---|---|---|---|
| Platform | | | | | |
| Middle | | | | | |
| Far stop | | | | | |
