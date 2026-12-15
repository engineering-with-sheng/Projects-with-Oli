import wheelFile from "../../maglev/roller.stl?url"
import trackFile from "../../maglev/track.stl?url"
import shoeFile from "../../maglev/shoe.stl?url"
import shellFile from "../../maglev/shell.stl?url"
import deckFile from "../../maglev/deck.stl?url"
import doorFile from "../../maglev/door.stl?url"
import crateFile from "../../maglev/crate.stl?url"
import passengerFile from "../../maglev/passenger.stl?url"
import platformFile from "../../maglev/platform.stl?url"
import leverFile from "../../maglev/lever.stl?url"
import pivotFile from "../../maglev/pivot.stl?url"
import bufferFile from "../../maglev/buffer.stl?url"
import sharpFile from "../../maglev/sharp/shell.stl?url"
import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import {balance} from '../../maglev/physics.mjs'

const el=id=>document.getElementById(id)
const canvas=document.querySelector('canvas')
const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
renderer.setPixelRatio(Math.min(2,devicePixelRatio))
const scene=new T.Scene(), camera=new T.PerspectiveCamera(34,1,1,4000)
camera.up.set(0,0,1)
const orbit=new OrbitControls(camera,canvas)
orbit.enablePan=false
orbit.minDistance=85
orbit.maxDistance=3000
orbit.maxPolarAngle=1.57
const sun=new T.DirectionalLight(0xfff2da,2.65)
sun.position.set(-400,-175,540)
scene.add(sun,new T.HemisphereLight(0xffffff,0xaecaff,1.24))
const grid=new T.GridHelper(1800,72,0x355169,0x20384e)
grid.rotation.x=Math.PI/2
grid.position.z=-1
scene.add(grid)
const train=new T.Group()
scene.add(train)
function add(parent,geo,color,x,y,z,opacity=1){
  const mesh=new T.Mesh(geo,new T.MeshStandardMaterial({color,opacity,transparent:opacity<1,depthWrite:opacity===1}))
  mesh.position.set(x,y,z)
  parent.add(mesh)
  return mesh
}
const box=(...dims)=>new T.BoxGeometry(...dims)

async function start(){
  const loader=new STLLoader()
  const [track,shoe,round,sharp,deck,panel,basket,figure,platform,arm,pivot,stop]=await Promise.all(
    [trackFile,shoeFile,shellFile,sharpFile,deckFile,doorFile,crateFile,passengerFile,platformFile,leverFile,pivotFile,bufferFile].map(url=>loader.loadAsync(url)))
  for(const [g,len] of [[track,150],[shoe,142],[round,174],[sharp,174]])g.translate(0,0,-len/2).rotateY(Math.PI/2)
  panel.rotateX(-Math.PI/2)
  const pla=0xdbe1e9, doors=[],bins=[],rails=[],riders=[],gates=[]
  const interior=new T.Group()
  train.add(interior)
  add(interior,deck,pla,0,0,0)
  const chassis=add(train,shoe,pla,0,0,0)
  const wheel=await loader.loadAsync(wheelFile)
  const wheels=[]
  for(const side of [-1,1])for(const pos of [-60,60]){
    const group=new T.Group()
    train.add(group)
    group.position.set(pos,side*36.75,-12.7)
    add(group,wheel,0x19aba4,0,0,0)
    add(group,new T.CylinderGeometry(1.5,1.5,12,24).rotateX(Math.PI/2),0x414966,0,0,5.9)
    add(group,new T.CylinderGeometry(2.8,2.8,2,24).rotateX(Math.PI/2),0x414966,0,0,-1.1)
    wheels.push({group,side})
  }
  add(scene,box(596,12.7,3.048),0x00dfd1,0,0,19.524)
  add(train,box(70,12.7,3.048),0xffad31,-.5,0,-1.524)
  const shell=add(train,round,pla,0,0,0)
  for(let i=-225;i<=225;i+=150)rails.push(add(scene,track,0x7891a9,i,0,0))
  const station=add(scene,platform,0x386997,-237,-45,25)
  station.rotation.x=Math.PI
  const line=add(scene,box(126,3,.5),0xffce4a,-172,-50,25)
  const bolts=[]
  for(const s of [-1,1]){
    add(scene,box(596,12.7,3.048),0xffad31,0,s*23,19.524)
    add(train,box(132,12.7,3.048),0x00dfd1,-1.5,s*23,-1.524)
    for(const x of [-52,52])bolts.push(add(interior,new T.CylinderGeometry(1.85,1.85,1.3,16).rotateX(Math.PI/2),0x687780,x,s*13.4,3.45))
    const leaf=add(train,panel,pla,0,28*s,0)
    leaf.scale.y=s
    doors.push({leaf,s})
    bins.push(add(interior,basket,pla,42*s,0,2.8))
    const x=s*264
    add(scene,pivot,0x415975,x,-69,0)
    const gate=add(scene,arm,0xff603a,x,-69,28)
    for(let y=10;y<72;y+=16)add(gate,box(10,7,.4),0xfff6d7,0,y,8)
    const bolt=new T.CylinderGeometry(4,4,4,24).rotateX(Math.PI/2)
    add(scene,bolt,0xdddddd,x,-69,38)
    const pin=add(scene,bolt,0xffcc35,x,-87,38)
    add(scene,stop,0xee6645,s*301,5,0).scale.x=s
    const button=el(s<0?'west':'east')
    const g={s,gate,pin,button,open:false,t:0}
    button.onclick=()=>{g.open=!g.open}
    gates.push(g)
  }
  for(let i=0;i<4;i++)riders.push(add(scene,figure,pla,0,0,0))
  let exploded=false,x,v,follow,cut,aboard,inside,open,travel,loaded,last=performance.now()
  function center(){return new T.Vector3(follow?x:0,0,exploded?62:22)}
  function view(){
    camera.aspect=canvas.clientWidth/canvas.clientHeight
    renderer.setSize(canvas.clientWidth,canvas.clientHeight,false)
    camera.updateProjectionMatrix()
    const d=exploded?Math.max(446,520/camera.aspect):follow?Math.max(268,313/camera.aspect):Math.max(550,645/camera.aspect)
    shell.position.z=exploded?100:0
    interior.position.z=exploded?40:0
    bolts.forEach(m=>m.position.z=exploded?20:3.45)
    doors.forEach(({leaf,s})=>leaf.position.set(leaf.position.x,s*(exploded?61:28),exploded?49:0))
    el('explode').textContent=exploded?'Assemble':'Exploded view'
    orbit.target.copy(center())
    camera.position.set(exploded?.62:inside?.1:.42,-1,exploded?.92:inside?2.3:cut?.48:.42).normalize().multiplyScalar(d).add(orbit.target)
    orbit.update()
    el('focus').textContent=follow?'Full track':'Follow train'
    el('cut').textContent=cut?'Show body':'See magnets'
    el('inside').textContent=inside?'Fit shell':'See cabin'
    shell.visible=!cut&&!inside
    doors.forEach(({leaf})=>leaf.visible=!cut&&!inside)
    interior.visible=!cut
    for(const m of scene.children){
      if(m.isMesh)m.visible=!exploded
    }
    station.visible=line.visible=!cut&&!exploded
    for(const m of [chassis,...rails]){
      m.material.transparent=cut;m.material.opacity=cut?.18:1
      m.material.depthWrite=!cut;m.material.needsUpdate=true
    }
  }
  window.addEventListener('resize',view)
  el('explode').onclick=()=>{exploded=!exploded;inside=cut=false;follow=true;view()}
  el('focus').onclick=()=>{exploded=false;follow=!follow;view()}
  el('cut').onclick=()=>{exploded=false;inside=false;cut=!cut;view()}
  el('inside').onclick=()=>{exploded=false;follow=true;cut=false;inside=!inside;view()}
  el('doors').onclick=()=>{exploded=false;open=!open;cut=inside=false;follow=true;view()}
  el('crates').onclick=()=>{exploded=false;loaded=!loaded;inside=true;cut=false;follow=true;view()}
  const petg=()=>el('material').selectedIndex===1
  function reset(){
    x=-172;v=0;exploded=aboard=cut=inside=open=loaded=false;travel=0;follow=true
    for(const g of gates){g.open=false;g.t=0}
    el('load').value=0;el('br').value=160;el('mass').value=(petg()?[197.63,196.08]:[201.43,199.84])[el('style').selectedIndex];el('poles').selectedIndex=0;view()
  }
  el('style').onchange=()=>{
    shell.geometry=el('style').selectedIndex?sharp:round
    reset()
  }
  el('material').onchange=reset
  el('reset').onclick=reset
  el('board').onclick=()=>{exploded=false;aboard=!aboard;inside=true;cut=false;follow=true;view()}
  const grams=()=>Number(el('mass').value)+Number(el('load').value)+(aboard?(petg()?2.92:3):0)+(loaded?(petg()?4.26:4.36):0)
  for(const s of [-1,1])el(s<0?'back':'push').onclick=()=>{v=s*Math.min(400,270*185/grams())}
  el('test250').onclick=()=>{
    el('load').value=0
    el('load').value=Math.max(0,250-grams()).toFixed(2)
  }
  reset()
  renderer.setAnimationLoop(now=>{
    const dt=Math.min(.05,(now-last)/1000)
    last=now
    const attract=el('poles').selectedIndex
    const b=balance(grams(),el('br').value/1000)
    el('total').textContent=grams().toFixed(2)+' g total'
    for(const {group,side} of wheels){
      group.rotation.z=-side*x/4.5
      group.position.z=exploded?-32:-12.7
    }
    const gap=attract?0:b.gap
    const free=gap>0&&gap<4.8
    if(!free)v=0
    for(const g of gates){
      g.t=T.MathUtils.clamp(g.t+(g.open?1:-1)*dt*2.8,0,1)
      g.gate.rotation.z=-g.s*g.t*Math.PI/2
      g.pin.visible=!exploded&&(g.t===0||g.t===1)
      g.pin.position.set(264*g.s+(g.t?18*g.s:0),g.t?-69:-87,38)
      g.button.disabled=(g.t>0&&g.t<1)||x*g.s>172||(v*g.s>0&&x*g.s>15)
      g.button.textContent=(g.open?'Close ':'Open ')+(g.s<0?'left':'right')
    }
    const lo=gates[0].t===1?-214:-172,hi=gates[1].t===1?214:172
    x=T.MathUtils.clamp(x+v*dt,lo,hi)
    if(x===lo&&v<0||x===hi&&v>0)v=0
    v=Math.sign(v)*Math.max(0,Math.abs(v)-dt*42)
    const docked=x===-172&&!v&&!gates[0].open&&!gates[0].t
    travel=T.MathUtils.clamp(travel+(open?1:-1)*dt*1.7,0,1)
    for(const {leaf} of doors)leaf.position.x=20*travel
    bins.forEach(m=>m.visible=loaded)
    train.position.set(x,0,27.2+gap)
    riders.forEach((p,i)=>{
      p.visible=!cut&&(!exploded||aboard)
      p.position.set(aboard?x+(i<2?-20:20):-172+(i-1.5)*19,aboard?(i%2?-11:11):-62,aboard?train.position.z+4.6+interior.position.z:25)
    })
    if(follow){camera.position.add(center().sub(orbit.target));orbit.target.copy(center());orbit.update()}
    el('cargo').value=el('load').value+' g'
    el('field').value=el('br').value+' mT'
    el('empty').value=el('mass').value+' g'
    el('state').textContent=attract?'ATTRACTED':!gap?'TOUCHDOWN':gap===4.8?'KEEPER CONTACT':v?'GLIDING':docked?'AT PLATFORM':x===hi||x===lo?'STOPPED':'HOVERING'
    el('gap').textContent=gap.toFixed(2)+' mm gap'
    el('speed').textContent=Math.round(Math.abs(v)/10)+' cm/s'
    el('forces').textContent=attract?'Opposite poles pull the car down.':
      'Lift '+b.force.toFixed(3)+' N · Weight '+b.weight.toFixed(3)+' N · '+(free?'3 lanes · ideal balance':'Contact load '+Math.abs(b.force-b.weight).toFixed(3)+' N')
    const movingGate=exploded||open||travel>0||gates.some(g=>g.t>0&&g.t<1)
    el('push').disabled=!free||x===hi||movingGate
    el('back').disabled=!free||x===lo||movingGate
    el('explode').disabled=!!v
    el('doors').disabled=!docked||(travel>0&&travel<1)
    el('doors').textContent=open?'Close doors':'Open doors'
    el('west').disabled||=open||travel>0
    el('crates').disabled=!docked
    el('crates').textContent=loaded?'Remove crates':'Load crates'
    el('board').disabled=!docked||travel!==1||!open
    el('board').textContent=aboard?'Unload riders':'Board riders'
    renderer.render(scene,camera)
  })
}
start().catch(error=>{el('state').textContent='Model load failed';console.error(error)})
