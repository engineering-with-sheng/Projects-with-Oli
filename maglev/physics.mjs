// Ideal long-rail pole-sheet model. SI units inside, mm and grams at UI.
function pair(gap,br=.16,length=132,offset=0) {
  const w=.0127, u=offset*.001
  const sheet=d=>{
    const F=x=>x*Math.atan(x/d)-.5*d*Math.log1p((x/d)**2)
    return F(u+w)+F(u-w)-2*F(u)
  }
  const z=Math.max(.0000001,gap*.001)
  return br**2*length*.001/(8e-7*Math.PI**2)*(sheet(z)-2*sheet(z+.003048)+sheet(z+.006096))
}
export function lane(gap,br,length,offset,i){
  return [-1,0,1].reduce((sum,j)=>sum+(-1)**(i-j)*pair(gap,br,i===0?70:length,offset+(i-j)*23),0)
}
export function lift(gap,br=.16,length=132,offset=0){
  return [-1,0,1].reduce((sum,i)=>sum+lane(gap,br,length,offset,i),0)
}
export function balance(grams,br=.16,length=132,offset=0){
  const weight=grams*.00981
  let low=3.104,high=7.904
  for(let i=0;i<30;i++){
    const g=(low+high)/2
    if(lift(g,br,length,offset)>weight)low=g
    else high=g
  }
  const gap=high<3.10401?3.104:low>7.90399?7.904:(low+high)/2
  const force=lift(gap,br,length,offset)
  const k=(lift(gap-.001,br,length,offset)-lift(gap+.001,br,length,offset))/.002
  return {gap:Math.min(4.8,Math.max(0,gap-3.104)),poleGap:gap,force,weight,k}
}
