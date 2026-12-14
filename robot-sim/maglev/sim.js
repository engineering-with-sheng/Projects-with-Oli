import frameSharp from "../../maglev/sharp/frame.stl?url"
import roofSharp from "../../maglev/sharp/roof.stl?url"
import wallSharp from "../../maglev/sharp/wall.stl?url"
import windshieldSharp from "../../maglev/sharp/windshield.stl?url"
import noseSharp from "../../maglev/sharp/nose.stl?url"
import doorFile from '../../maglev/door.stl?url'
import bezelFile from '../../maglev/bezel.stl?url'
import passengerFile from '../../maglev/passenger.stl?url'
import crateFile from '../../maglev/crate.stl?url'
import cabinFile from '../../maglev/cabin.stl?url'
import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import rail from '../../maglev/track.stl?url'
import {balance} from '../../maglev/physics.mjs'
import frame from '../../maglev/frame.stl?url'
import wallFile from '../../maglev/wall.stl?url'
import noseFile from '../../maglev/nose.stl?url'
import roofFile from '../../maglev/roof.stl?url'
import padFile from "../../maglev/pad.stl?url"
import capFile from "../../maglev/cap.stl?url"
import capEndFile from "../../maglev/cap-end.stl?url"
import windshieldFile from '../../maglev/windshield.stl?url'
import keeper from '../../maglev/keeper.stl?url'
import buffer from '../../maglev/buffer.stl?url'
import deck from '../../maglev/platform.stl?url'
import base from '../../maglev/pivot.stl?url'
import lever from '../../maglev/lever.stl?url'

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
  const [track,carrier,shoe,stop,platform,pivot,arm]=await Promise.all(
    [rail,frame,keeper,buffer,deck,base,lever].map(url=>loader.loadAsync(url)))
  const [panel,rim,figure,basket,seats]=await Promise.all(
    [doorFile,bezelFile,passengerFile,crateFile,cabinFile].map(url=>loader.loadAsync(url)))
  const [wall,nose,roof,pad,cap,capEnd,windshield]=await Promise.all(
    [wallFile,noseFile,roofFile,padFile,capFile,capEndFile,windshieldFile].map(url=>loader.loadAsync(url)))
  wall.rotateX(-Math.PI/2)
  cap.rotateX(Math.PI);capEnd.rotateX(Math.PI)
  windshield.rotateY(Math.atan2(17,37))
  const angular=await Promise.all([frameSharp,roofSharp,wallSharp,windshieldSharp,noseSharp].map(url=>loader.loadAsync(url)))
  angular[2].rotateX(-Math.PI/2)
  angular[3].rotateY(Math.atan2(17,37))
  const pla=0xdbe1e9, doors=[], bins=[]
  const interior=new T.Group()
  train.add(interior)
  add(interior,seats,pla,0,0,1.6)
  for(const part of [panel,rim])part.rotateX(-Math.PI/2)
  track.rotateX(Math.PI)
  const rails=[],shells=[],riders=[],gates=[]
  for(let i=-225;i<=225;i+=150)
    rails.push(add(scene,track,0x7891a9,i,0,18))
  const covers=[]
  const screwShape=new T.CylinderGeometry(1.85,1.85,1.3,16).rotateX(Math.PI/2)
  function screw(parent,x,y,z){return add(parent,screwShape,0x687780,x,y,z)}
  for(const i of [-225,-75,75,225]){
    const section=add(scene,Math.abs(i)>100?capEnd:cap,0x9ab3c9,i,0,22)
    if(i===-225)section.rotation.z=Math.PI
    covers.push(section)
    for(const dx of [-52,0,52])for(const y of [-11.6,11.6])screw(scene,i+dx,y,22.65)
  }
  const station=add(scene,platform,0x386997,-237,-39,25)
  station.rotation.x=Math.PI
  const line=add(scene,box(126,3,.5),0xffce4a,-172,-44,25)
  const chassis=add(train,carrier,pla,0,0,1.6)
  chassis.rotation.x=Math.PI
  const assemblies=[]
  function register(obj,dx,dy,dz){
    assemblies.push({obj,home:obj.position.clone(),delta:new T.Vector3(dx,dy,dz)})
    shells.push(obj)
    return obj
  }
  register(add(train,roof,pla,0,0,25.6),0,0,104)
  for(const s of [-1,1]){
    const end=s<0?Math.PI:0
    register(add(train,wall,pla,0,32*s,0),0,24*s,12).rotation.z=end
    register(add(train,nose,pla,50*s,0,1.6),37*s,0,17).rotation.z=end
    register(add(train,windshield,pla,50*s,0,25.6),37*s,0,48).rotation.z=end
    add(scene,box(596,12.7,3.048),0xffad31,0,s*23,19.524)
    for(const xx of [-7,7,-61,61]){
      screw(train,xx,s*23,3.85)
    }
    for(const x of [-34,34])covers.push(add(train,pad,pla,x,s*23,-4))
    for(const x of [-47.8,47.8])register(screw(train,x,s*26.3,27.85),0,0,117)
    for(const y of [-17.5,17.5]){
      const head=register(screw(train,s*70.03,y,18.88),37*s,0,58)
      head.rotation.y=s*Math.atan2(17,37)
    }
    for(const x of [-46,46])for(const z of [6,23]){
      register(screw(train,x,s*34.25,z),0,s*34,12).rotation.x=Math.PI/2
    }
    for(const x of [-34,34])add(train,box(48,12.7,3.048),0x00dfd1,x,s*23,-1.524)
    add(train,shoe,pla,-60,s*25.2,-19).scale.y=s
    const kit=new T.Group()
    kit.rotation.z=s<0?Math.PI:0
    train.add(kit)
    register(kit,0,46*s,12)
    add(kit,rim,pla,0,35.6,0)
    for(const x of [-29.6,29.6])for(const z of [7,21])screw(kit,x,39.05,z).rotation.x=Math.PI/2
    for(const sign of [-1,1]){
      const leaf=add(kit,panel,pla,0,33.95,0)
      leaf.scale.x=sign
      doors.push({leaf,sign})
    }
    bins.push(add(interior,basket,pla,43*s,0,2.8))
    const x=s*264
    add(scene,pivot,0x415975,x,-64,0)
    const gate=add(scene,arm,0xff603a,x,-64,28)
    for(let y=10;y<72;y+=16)add(gate,box(10,7,.4),0xfff6d7,0,y,8)
    const bolt=new T.CylinderGeometry(4,4,4,24).rotateX(Math.PI/2)
    add(scene,bolt,0xdddddd,x,-64,38)
    const pin=add(scene,bolt,0xffcc35,x,-82,38)
    add(scene,stop,0xee6645,s*301,s>0?5:29,0).rotation.z=s>0?0:Math.PI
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
    for(const {obj,home,delta} of assemblies)obj.position.copy(home).addScaledVector(delta,exploded?1:0)
    el('explode').textContent=exploded?'Assemble':'Exploded view'
    orbit.target.copy(center())
    camera.position.set(exploded?.62:inside?.1:.42,-1,exploded?.92:inside?2.3:cut?.48:.42).normalize().multiplyScalar(d).add(orbit.target)
    orbit.update()
    el('focus').textContent=follow?'Full track':'Follow train'
    el('cut').textContent=cut?'Show body':'See magnets'
    el('inside').textContent=inside?'Fit shell':'See cabin'
    shells.forEach(m=>m.visible=!cut&&!inside)
    covers.forEach(m=>m.visible=!cut)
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
  function reset(){
    x=-172;v=0;exploded=aboard=cut=inside=open=loaded=false;travel=0;follow=true
    for(const g of gates){g.open=false;g.t=0}
    el('load').value=0;el('br').value=160;el('mass').value=el('style').selectedIndex?135:150;el('poles').selectedIndex=0;view()
  }
  const variants=[]
  const rounded=[carrier,roof,wall,windshield,nose]
  train.traverse(m=>{
    const i=rounded.indexOf(m.geometry)
    if(i>=0)variants.push([m,i])
  })
  el('style').onchange=()=>{
    for(const [m,i] of variants)m.geometry=el('style').selectedIndex?angular[i]:rounded[i]
    reset()
  }
  el('reset').onclick=reset
  el('board').onclick=()=>{exploded=false;aboard=!aboard;inside=true;cut=false;follow=true;view()}
  const grams=()=>Number(el('mass').value)+Number(el('load').value)+(aboard?2:0)+(loaded?3:0)
  for(const s of [-1,1])el(s<0?'back':'push').onclick=()=>{v=s*Math.min(400,270*150/grams())}
  reset()
  renderer.setAnimationLoop(now=>{
    const dt=Math.min(.05,(now-last)/1000)
    last=now
    const attract=el('poles').selectedIndex
    const b=balance(grams(),el('br').value/1000)
    const gap=attract?0:b.gap
    const free=gap>0&&gap<5
    if(!free)v=0
    for(const g of gates){
      g.t=T.MathUtils.clamp(g.t+(g.open?1:-1)*dt*2.8,0,1)
      g.gate.rotation.z=-g.s*g.t*Math.PI/2
      g.pin.visible=!exploded&&(g.t===0||g.t===1)
      g.pin.position.set(264*g.s+(g.t?18*g.s:0),g.t?-64:-82,38)
      g.button.disabled=(g.t>0&&g.t<1)||x*g.s>172||(v*g.s>0&&x*g.s>15)
      g.button.textContent=(g.open?'Close ':'Open ')+(g.s<0?'left':'right')
    }
    const lo=gates[0].t===1?-214:-172,hi=gates[1].t===1?214:172
    x=T.MathUtils.clamp(x+v*dt,lo,hi)
    if(x===lo&&v<0||x===hi&&v>0)v=0
    v=Math.sign(v)*Math.max(0,Math.abs(v)-dt*42)
    const docked=x===-172&&!v&&!gates[0].open&&!gates[0].t
    travel=T.MathUtils.clamp(travel+(open?1:-1)*dt*1.7,0,1)
    for(const {leaf,sign} of doors)leaf.position.x=sign*13.6*travel
    bins.forEach(m=>m.visible=loaded)
    train.position.set(x,0,26+gap)
    riders.forEach((p,i)=>{
      p.visible=!cut&&(!exploded||aboard)
      p.position.set(aboard?x+(i<2?-20:20):-172+(i-1.5)*19,aboard?(i%2?-12:12):-62,aboard?train.position.z+4:25)
    })
    if(follow){camera.position.add(center().sub(orbit.target));orbit.target.copy(center());orbit.update()}
    el('cargo').value=el('load').value+' g'
    el('field').value=el('br').value+' mT'
    el('empty').value=el('mass').value+' g'
    el('state').textContent=attract?'ATTRACTED':!gap?'TOUCHDOWN':gap===5?'KEEPER CONTACT':v?'GLIDING':docked?'AT PLATFORM':x===hi||x===lo?'STOPPED':'HOVERING'
    el('gap').textContent=gap.toFixed(2)+' mm gap'
    el('speed').textContent=Math.round(Math.abs(v)/10)+' cm/s'
    el('forces').textContent=attract?'Opposite poles pull the car down.':
      'Lift '+b.force.toFixed(3)+' N · Weight '+b.weight.toFixed(3)+' N · '+(free?'Each pad '+(b.force/4).toFixed(3)+' N':'Contact load '+Math.abs(b.force-b.weight).toFixed(3)+' N')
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
