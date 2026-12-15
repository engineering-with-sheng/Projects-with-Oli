// Looping assembly animation. Every pose is a pure function of loop time, so
// the live page and scripts/render-assembly.mjs draw exactly the same frames.
// Millimetres, z up. Final positions match sim.js and maglev/design.py.
import * as T from 'three'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import {balance} from '../../maglev/physics.mjs'
import shellView from './shell-view.stl?url'
// The printable shell is 1 MB, so the pages draw the light copy that design.py writes.
const files={'shell.stl':shellView,...import.meta.glob(['../../maglev/*.stl','!../../maglev/shell.stl','!../../maglev/roller-*.stl'],{query:'?url',import:'default',eager:true})}

export const LOOP=26
const canvas=document.querySelector('canvas')
const renderer=new T.WebGLRenderer({canvas,antialias:true,preserveDrawingBuffer:true})
renderer.shadowMap.enabled=true
renderer.shadowMap.type=T.PCFShadowMap
const scene=new T.Scene(),camera=new T.PerspectiveCamera(30,1,20,6000)
scene.background=new T.Color(0x12283c)
scene.fog=new T.Fog(0x12283c,1500,3200)
camera.up.set(0,0,1)
const sun=new T.DirectionalLight(0xfff2da,2.2)
sun.position.set(-380,-420,900)
sun.castShadow=true
sun.shadow.mapSize.set(4096,4096)
sun.shadow.bias=-.0004
sun.shadow.normalBias=.6
Object.assign(sun.shadow.camera,{left:-640,right:640,top:480,bottom:-480,near:100,far:2200})
const fill=new T.DirectionalLight(0xdbe9ff,1.1)
fill.position.set(500,-900,250)
scene.add(sun,fill,new T.HemisphereLight(0xffffff,0x9fb6d0,1.35))
const FLOOR=-12.5
const grid=new T.GridHelper(6000,240,0x2b4a64,0x1d3850)
grid.rotation.x=Math.PI/2
grid.position.z=FLOOR-.5
const floor=new T.Mesh(new T.PlaneGeometry(6000,6000),new T.ShadowMaterial({opacity:.3}))
floor.position.z=FLOOR
floor.receiveShadow=true
scene.add(grid,floor)

const PLA=0xdbe1e9,TEAL=0x00d3c4,ORANGE=0xffad31,STEEL=0x8d99a8,NYLON=0xf1f4f7
function part(parent,geo,color,metal=0){
  const mesh=new T.Mesh(geo,new T.MeshStandardMaterial({color,roughness:metal?.4:.72,metalness:metal}))
  mesh.castShadow=mesh.receiveShadow=true
  geo.userData.edges??=new T.EdgesGeometry(geo,38)
  mesh.add(new T.LineSegments(geo.userData.edges,new T.LineBasicMaterial({color:0x1c3550,transparent:true,opacity:.45})))
  mesh.name=Object.keys(files).find(f=>geo===stl[f.split('/').pop().slice(0,-4)])?.split('/').pop()??'stock'
  parent.add(mesh)
  return mesh
}
const box=(...d)=>new T.BoxGeometry(...d)
const rod=(r,h,n=28)=>new T.CylinderGeometry(r,r,h,n).rotateX(Math.PI/2)
// Screw whose head seats at z=0 and whose shank points down.
function screw(parent,r,length,color,headHeight=r*1.6){
  const g=new T.Group()
  part(g,rod(r,length),color,.6).position.z=-length/2
  part(g,rod(r*2,headHeight),color,.6).position.z=headHeight/2
  parent.add(g)
  return g
}

const ease=u=>u<.5?4*u*u*u:1-(2-2*u)**3/2
const clamp=(u,a=0,b=1)=>Math.min(b,Math.max(a,u))
// Keys are [start, end, {x,y,z,rz}]. A part rests between moves, and each axis
// is independent, so moves on different axes may overlap.
const moves=[]
function animate(object,home,keys){
  const channels={}
  for(const axis of Object.keys(home)){
    let value=home[axis]
    channels[axis]=[]
    for(const [a,b,to] of keys)if(axis in to){
      channels[axis].push([a,b,value,to[axis]])
      value=to[axis]
    }
    if(value!==home[axis])throw Error('Loop does not close on '+axis)
  }
  moves.push({object,home,channels})
}
function value(home,list,t){
  let v=home
  for(const [a,b,from,to] of list)if(t>=a)v=from+(to-from)*ease(clamp((t-a)/(b-a)))
  return v
}

// Captions follow the order of the illustrated manual.
const captions=[
  [0,'Oliver Express','Printed parts, magnets and screws'],
  [1.0,'Rollers','4 printed wheels on nylon M3 screws'],
  [2.9,'Train magnets','Two long strips outside, one short strip in the middle'],
  [4.1,'Deck','Closes the magnet pockets, held by 4 small M2 screws'],
  [5.9,'Baskets and passengers','2 baskets, 4 riders'],
  [7.5,'Sliding doors','2 identical panels'],
  [8.7,'Shell','One piece, lifts straight off'],
  [10.2,'Track','4 beams joined end to end'],
  [12.0,'Track magnets','3 full-length strips threaded through the beams'],
  [13.5,'Station and gates','1 platform, 2 locking levers'],
  [16.3,'Train on','Slides in from the open end'],
  [18.2,'Buffers','Close both ends of the track'],
  [19.9,'Ready to ride','Floats on magnets, pushed by hand'],
  [21.9,'Oliver Express','Printed parts, magnets and screws'],
]
let label=-1
function caption(t){
  let i=captions.filter(c=>t>=c[0]).length-1
  const [from,title,detail]=captions[i],end=captions[i+1]?.[0]??Infinity
  if(i!==label){
    document.getElementById('title').textContent=title
    document.getElementById('detail').textContent=detail
    label=i
  }
  const opacity=Math.min(i?clamp((t-from)/.18):1,clamp((end-t)/.18))
  document.getElementById('caption').style.opacity=opacity
}

const stl={}
async function build(){
  const loader=new STLLoader()
  const g=Object.assign(stl,Object.fromEntries(await Promise.all(Object.entries(files).map(async([path,url])=>
    [path.split('/').pop().slice(0,-4),await loader.loadAsync(url)]))))
  // Undo the print orientations.
  for(const [n,len] of [['track',150],['shoe',142],['shell',174]])g[n].translate(0,0,-len/2).rotateY(Math.PI/2)
  g.door.rotateX(-Math.PI/2)

  // ---- Train. Local z=0 is the deck/shoe joint.
  const train=new T.Group()
  scene.add(train)
  part(train,g.shoe,PLA)
  const back=23.5 // start of the return to the exploded view
  // Home is the exploded pose; `seat` is the assembled one.
  const fit=(object,home,start,dur,seat,leave)=>
    animate(object,home,[[start,start+dur,seat],[leave,leave+1.1,home]])
  let i=0
  for(const x of [-60,60])for(const side of [-1,1]){
    const wheel=new T.Group(),axle=screw(train,1.5,12,NYLON,2)
    part(wheel,g.roller,TEAL)
    train.add(wheel)
    axle.rotation.x=Math.PI
    const at={x,y:side*36.75}
    fit(wheel,{...at,z:-44},1.0+i*.12,.8,{z:-12.7},back+.55)
    fit(axle,{...at,z:-66},1.75+i*.12,.75,{z:-12.8},back+.5)
    i++
  }
  ;[-1,0,1].forEach((s,n)=>{
    const strip=part(train,box(s?132:70,12.7,3.048),s?TEAL:ORANGE)
    fit(strip,{x:s?-1.5:-.5,y:s*23,z:24},2.9+n*.18,.85,{z:-1.524},back+.6)
  })
  const deck=part(train,g.deck,PLA)
  fit(deck,{x:0,y:0,z:44},4.1,.95,{z:0},back+.5)
  i=0
  for(const x of [-52,52])for(const y of [-13.4,13.4])
    fit(screw(train,1,6,STEEL),{x,y,z:80},4.85+i++*.1,.75,{z:2.8},back+.25)
  for(const s of [-1,1])
    fit(part(train,g.crate,0x62a8e8),{x:42*s,y:0,z:92},5.9+(s+1)*.07,.8,{z:2.8},back+.2)
  i=0
  for(const x of [-20,20])for(const y of [-11,11])
    fit(part(train,g.passenger,ORANGE),{x,y,z:92},6.3+i++*.12,.8,{z:4.6},back+.15)
  for(const s of [-1,1]){
    const leaf=new T.Group()
    const panel=part(leaf,g.door,0x62a8e8)
    if(s<0)panel.rotation.z=Math.PI
    // The panel STL spans x -14..16; recentre the turned copy on the doorway.
    if(s<0)panel.position.x=2
    train.add(leaf)
    const t=7.5+(s+1)*.08
    // In over the posts and down. Out: follow the shell up, clear the deck, then move aside.
    animate(leaf,{x:0,y:s*95,z:34},[
      [t,t+.58,{y:s*28}],[t+.58,t+1.15,{z:0}],
      [back+.4,back+1.05,{z:95}],[back+1,back+1.55,{y:s*95}],[back+1.5,back+2.1,{z:34}]])
  }
  fit(part(train,g.shell,PLA),{x:0,y:0,z:138},8.7,1.1,{z:0},back)

  // ---- Railway. Parts wait out of shot and return there.
  const away=21.9
  const world=new T.Group()
  scene.add(world)
  const visit=(object,home,start,dur,seat,leave)=>animate(object,home,[[start,start+dur,seat],[leave,leave+1.15,home]])
  const board=part(world,box(720,260,12),0xb98d5c)
  visit(board,{x:-1900,y:0,z:-6},10.0,1.1,{x:0},away+.45)
  // The shoe hooks under the beams, so on the way out they slide clear before the train lifts.
  const rail=new T.Group()
  world.add(rail)
  animate(rail,{z:46},[[13.0,13.6,{z:0}],[away+1.5,away+1.7,{z:46}]])
  ;[-225,-75,75,225].forEach((x,n)=>{
    const s=Math.sign(x),inner=Math.abs(x)<100
    visit(part(rail,g.track,0x7891a9),{x:x+s*1500,y:0,z:0},10.5+(inner?0:.3),1.15,{x},away+(inner?.2:.1))
  })
  ;[-1,0,1].forEach((s,n)=>
    visit(part(rail,box(596,12.7,3.048),s?ORANGE:TEAL),{x:1800,y:s*23,z:19.524},11.7+n*.15,1.2,{x:0},away+.1+n*.06))
  const platform=new T.Group()
  part(platform,g.platform,0x386997).rotation.x=Math.PI
  part(platform,box(126,3,.5),0xffce4a).position.set(65,-5,.1)
  world.add(platform)
  visit(platform,{x:-237,y:-1300,z:25},13.5,1.0,{y:-45},away+.15)
  for(const s of [-1,1]){
    const d=s>0?.15:0
    visit(part(world,g.pivot,0x415975),{x:s*1500,y:-69,z:0},13.7+d,1.0,{x:s*264},away+.2)
    const arm=part(world,g.lever,0xff603a)
    const open=-s*Math.PI/2
    // The right gate stays open until the train has passed.
    animate(arm,{x:s*264,y:-69,z:800,rz:s>0?open:0},s>0
      ?[[14.5,15.4,{z:28}],[18.9,19.5,{rz:0}],[away-.1,away+1,{z:800}],[away+1.2,away+1.3,{rz:open}]]
      :[[14.4,15.3,{z:28}],[away-.1,away+1,{z:800}]])
    const bolt=screw(world,2,35,STEEL)
    visit(bolt,{x:s*264,y:-69,z:850},15.0+d,.85,{z:36},away-.2)
    const pin=screw(world,2,20,0xffcc35)
    visit(pin,{x:s*264,y:-87,z:850},s>0?19.2:15.2,.8,{z:36},away-.25)
    const stop=part(world,g[s>0?'buffer':'buffer-left'],0xee6645)
    visit(stop,{x:s*2400,y:5,z:0},18.2+d,.9,{x:s*301},away)
  }

  // ---- Train journey: build high, wait above the track, slide on, ride, lift off.
  const hover=27.2+balance(201.88+3+4.36).gap
  animate(train,{x:0,y:0,z:175},[
    [15.6,16.6,{x:500}],[16.2,17.0,{z:hover}],
    [16.9,18.3,{x:-172}],
    [20.0,21.6,{x:172}],
    [22.6,23.6,{z:175}],[22.6,23.7,{x:0}],
  ])
  // ---- Camera: look-at point, distance and a gentle swing that closes on itself.
  const view={}
  animate(view,{x:0,z:200,d:700,az:-62,el:24},[
    [9.8,11.2,{x:0,z:62,d:1270,el:31}],
    [15.5,16.8,{x:70,d:1400}],[17.0,18.4,{x:0,d:1270}],
    [19.4,20.4,{z:30,d:1060,el:27}],
    [22.6,24.1,{z:200,d:700,el:24}],
  ])
  return view
}

let view
function pose(t){
  t=((t%LOOP)+LOOP)%LOOP
  for(const {object,home,channels} of moves){
    let parked=object!==view
    for(const axis in channels){
      const v=value(home[axis],channels[axis],t)
      if(object===view)view[axis]=v
      else if(axis==='rz')object.rotation.z=v
      else object.position[axis]=v
      if(axis!=='rz'&&Math.abs(v-home[axis])>.01)parked=false
    }
    // Railway parts are hidden while they wait far outside the set.
    if(object.isObject3D)object.visible=!(parked&&Math.max(...['x','y','z'].map(a=>Math.abs(home[a]??0)))>700)
  }
  const swing=view.az+9*Math.sin(2*Math.PI*t/LOOP)
  const az=T.MathUtils.degToRad(swing),el=T.MathUtils.degToRad(view.el)
  // Keep the horizontal field on narrow windows.
  const d=view.d*Math.max(1,1.6/camera.aspect)
  camera.position.set(view.x+d*Math.cos(el)*Math.cos(az),d*Math.cos(el)*Math.sin(az),view.z+d*Math.sin(el))
  camera.lookAt(view.x,0,view.z)
  scene.fog.near=d+500
  scene.fog.far=d+2300
  caption(t)
  renderer.render(scene,camera)
}
function resize(){
  renderer.setPixelRatio(Math.min(2,devicePixelRatio))
  renderer.setSize(innerWidth,innerHeight,false)
  camera.aspect=innerWidth/innerHeight
  camera.updateProjectionMatrix()
}
// ?still hands the clock to the renderer script.
const still=new URLSearchParams(location.search).has('still')
if(still)document.getElementById('back').remove()
build().then(v=>{
  view=v
  resize()
  addEventListener('resize',resize)
  window.assembly={LOOP,pose,scene,moves}
  let start
  if(!still)renderer.setAnimationLoop(now=>pose((now-(start??=now))/1000))
}).catch(error=>{
  document.getElementById('title').textContent='Could not load the animation'
  console.error(error)
})
