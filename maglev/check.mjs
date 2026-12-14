import {balance,lift} from './physics.mjs'
import assert from 'node:assert/strict'
for(const mass of [83,87,98,103,107,109,114,123]){
  for(const offset of [0,.6]){
    const {gap,force,weight,k}=balance(mass,.16,32,offset)
    assert(gap>1&&gap<6&&Math.abs(force-weight)<1e-7)
    // Apply a small rotation. Each pad sees its own gap.
    for(const axis of [23,50]){
      for(const angle of [-.01,.01]){
        let torque=0
        for(const d of [-axis,axis]){
          torque+=.5*d*lift(gap+d*angle,.16,32,offset)
        }
        // Conservative destabilising gravity moment with CG 25 mm above lift plane
        torque+=weight*25*Math.sin(angle)
        assert(torque*angle<0)
      }
    }
    console.log({mass,offset,gap,force,rollNmPerRad:(k*23**2-weight*25)/1000,pitchNmPerRad:(k*50**2-weight*25)/1000})
  }
}
assert.equal(balance(83,.06).gap,0)
assert.equal(balance(83,.26).gap,7)
