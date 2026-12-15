# Three-lane lift model

The outer lanes use 132 mm car strips and the centre uses 70 mm. Reverse both middle magnets. Each corresponding pair repels. We include all nine car-to-track interactions. The car rides on a 64 mm beam with 9 mm printed wheels at ±36.75 mm, nominally 0.25 mm clear per side before axle play. Contact, tilt and wear need a bench test.

The simulation integrates the vertical force between uniform magnetic pole sheets across the strip width, treating the rail as infinitely long. For width w, face spacing d and lateral offset u, define F(x) = x atan(x/d) − d ln(1 + (x/d)²)/2 and S(d) = F(u+w) + F(u−w) − 2F(u). One pair with moving strip length L gives signed vertical force

    L Br² [S(g) − 2 S(g+t) + S(g+2t)] / (2 π μ₀)

Use SI units. Thickness t = 3.048 mm, width w = 12.7 mm and length L = 132 or 70 mm. The assumed effective remanence Br = 0.16 T needs calibration. The supplier gives dimensions and polarity, but no load-versus-gap measurements.

Each 3.4 mm channel has an integral 1.2 mm barrier. With both 3.048 mm magnets against their backing surfaces, pole gap is air clearance plus 3.104 mm. The shoe bottom is at 22.6 mm plus clearance. Its deck is 4.6 mm higher. The top of each keeper is 18 mm below deck, allowing 4.8 mm vertical travel before contact.

For car lane i and track lane j in {-1, 0, 1}, use u = lateral offset + (i − j) × 23 mm. Multiply by (−1)^(i−j) and sum. The model assumes long straight rails, level travel and equal remanence. It omits end effects, printed tolerances, friction and magnetic material variation.

At 160 mT the predicted capacity at 1 mm is 258.6 g. A 250 g load predicts 1.18 mm. At 140 mT it touches down. Neither strength is a measurement. The 250 g target is separate from the loaded-train test. See the workbook for checks.

Run node check.mjs for equilibrium and approximate small-angle restoring torque tests. Pitch uses a two-point approximation. Use the physical four-corner test before trusting either design.
