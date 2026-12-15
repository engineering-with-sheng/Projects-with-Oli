import {balance,lift,lane} from './physics.mjs'
import assert from 'node:assert/strict'
for(const mass of [200,210,225,250]){
  for(const offset of [0,.25]){
    const {poleGap, gap,force,weight,k}=balance(mass,.16,132,offset)
    assert(gap>.15&&gap<5&&Math.abs(force-weight)<1e-7)
    // Apply a small rotation. Each pad sees its own gap.
    for(const axis of [23,38]){
      for(const angle of [-.01,.01]){
        let torque=0
        for(const d of [-axis,axis]){
          torque+=d*(axis===23?lane(poleGap+d*angle,.16,132,offset,Math.sign(d)):.5*lift(poleGap+d*angle,.16,132,offset))
        }
        // Conservative destabilising gravity moment with CG 25 mm above lift plane
        torque+=weight*25*Math.sin(angle)
        assert(torque*angle<0)
      }
    }
    console.log({mass,offset,poleGap, gap,force,pitchNmPerRad:(k*38**2-weight*25)/1000})
  }
}
assert.equal(balance(83,.06).gap,0)
assert.equal(balance(83,.26).gap,4.8)
