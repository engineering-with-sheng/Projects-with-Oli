// Ideal long-rail pole-sheet model. SI units inside, mm and grams at UI.
export function lift(gap,br=.16,length=32,offset=0) {
  const w=.0127, u=offset*.001
  const sheet=d=>{
    const F=x=>x*Math.atan(x/d)-.5*d*Math.log1p((x/d)**2)
    return F(u+w)+F(u-w)-2*F(u)
  }
  const z=Math.max(.0000001,gap*.001)
  return br**2*4*length*.001/(8e-7*Math.PI**2)*(sheet(z)-2*sheet(z+.003)+sheet(z+.006))
}
export function balance(grams,br=.16,length=32,offset=0){
  const weight=grams*.00981
  let low=0,high=7
  for(let i=0;i<30;i++){
    const g=(low+high)/2
    if(lift(g,br,length,offset)>weight)low=g
    else high=g
  }
  const gap=high<.00001?0:low>6.99999?7:(low+high)/2
  const force=lift(gap,br,length,offset)
  const k=(lift(gap-.001,br,length,offset)-lift(gap+.001,br,length,offset))/.002
  return {gap,force,weight,k}
}
