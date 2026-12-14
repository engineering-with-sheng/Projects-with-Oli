import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import rail from '../../maglev/track.stl?url'
import body from '../../maglev/oliver-express.stl?url'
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
const sun=new T.DirectionalLight(0xfff2da,2.3)
sun.position.set(-200,-350,500)
scene.add(sun,new T.HemisphereLight(0xffffff,0xaecaff,1.85))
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
  const [track,car,platform,pivot,arm]=await Promise.all([rail,body,deck,base,lever].map(url=>loader.loadAsync(url)))
  const tau=2*Math.PI, radius=240, berth=-.225-Math.asin(5/218)
  for(let i=0;i<12;i++)add(scene,track,0x93c1e7,0,0,0,.48).rotation.z=i*tau/12
  add(scene,platform,0x386997,0,0,16).rotation.x=Math.PI
  add(scene,pivot,0x41627f,0,-292,0)
  const gate=add(scene,arm,0xff603a,0,-292,20)
  for(let y=10;y<72;y+=16)add(gate,box(10,7,.4),0xfff6d7,0,y,6)
  const bolt=new T.CylinderGeometry(4,4,4,24).rotateX(Math.PI/2)
  add(scene,bolt,0xdddddd,0,-292,28)
  const pin=add(scene,bolt,0xffcc35,0,-310,28)
  const people=[]
  for(let i=0;i<4;i++){
    const person=new T.Group()
    scene.add(person)
    add(person,new T.CylinderGeometry(3,4,10,12).rotateX(Math.PI/2),[0xff5656,0xffba24,0x756aff,0x6bce82][i],0,0,5)
    add(person,new T.SphereGeometry(3.5),0xffd899,0,0,13)
    people.push(person)
  }
  for(let i=0;i<13;i++){
    const a=-.53+i*.034
    add(scene,box(7,3,.5),0xffce4a,271*Math.sin(a),-271*Math.cos(a),16).rotation.z=a
  }
  add(train,car,0x19c6b0,0,0,0)
  const magnets=[]
  for(const r of [225,255]){
    const strip=box(r===225?22:25,12.7,3)
    for(let i=0;i<60;i++){
      const a=i*tau/60
      add(scene,strip,0xffb443,r*Math.sin(a),-r*Math.cos(a),3.1).rotation.z=a
    }
    for(let i=0;i<4;i++){
      const a=(i-1.5)*tau/60
      magnets.push(add(train,strip,0xffb443,r*Math.sin(a),-r*Math.cos(a),-1.5))
      magnets.at(-1).rotation.z=a
    }
  }
  const cargo=add(train,box(50,22,1),0xf26c45,0,-240,1.2)
  let s,v,follow,open,angle,aboard,last=performance.now()
  function center(){
    const a=berth+s
    return follow?new T.Vector3(radius*Math.sin(a),-radius*Math.cos(a),12):new T.Vector3(0,-30,0)
  }
  function view(){
    camera.aspect=canvas.clientWidth/canvas.clientHeight
    renderer.setSize(canvas.clientWidth,canvas.clientHeight,false)
    camera.updateProjectionMatrix()
    const d=follow?Math.max(350,360/camera.aspect):Math.max(1080,1020/camera.aspect)
    orbit.target.copy(center())
    camera.position.set(.15,-.8,follow?.95:1.45).normalize().multiplyScalar(d).add(orbit.target)
    orbit.update()
    el('focus').textContent=follow?'Full track':'Follow train'
  }
  window.addEventListener('resize',view)
  el('focus').onclick=()=>{follow=!follow;view()}
  function reset(){
    s=v=angle=0;open=aboard=false;follow=true
    el('load').value=0;el('poles').selectedIndex=0;view()
  }
  el('reset').onclick=reset
  el('gate').onclick=()=>{open=!open}
  el('board').onclick=()=>{aboard=!aboard}
  el('push').onclick=()=>{v=Math.min(520,v+430*45/(45+Number(el('load').value)+(aboard?4:0)))}
  reset()
  renderer.setAnimationLoop(now=>{
    const dt=Math.min(.05,(now-last)/1000)
    last=now
    const mass=Number(el('load').value), attract=el('poles').selectedIndex
    const gap=attract?0:Math.max(0,2*Math.log2(100/(45+mass+(aboard?4:0))))
    angle=T.MathUtils.clamp(angle+(open?1:-1)*dt*2.8,0,1)
    gate.rotation.z=-angle*Math.PI/2
    pin.visible=angle===0||angle===1
    pin.position.set(angle?-18:0,angle?-292:-310,28)
    if(!gap)v=0
    s+=v*dt/radius
    v=Math.max(0,v-dt*42)
    if(s>=tau){
      if(open)s-=tau
      else{s=0;v=0}
    }
    const docked=s===0&&!open&&angle===0
    train.rotation.z=berth+s
    train.position.z=7.6+gap
    people.forEach((person,i)=>{
      const a=aboard?berth+s+(i-1.5)*.05:-.48+i*.095
      const r=aboard?240:290
      person.position.set(r*Math.sin(a),-r*Math.cos(a),aboard?train.position.z+1.2+mass/5:16)
    })
    cargo.visible=mass>0
    cargo.scale.z=mass/5
    cargo.position.z=1.2+mass/10
    magnets.forEach(m=>m.material.color.setHex(attract?0x3888ff:0xffb443))
    if(follow){camera.position.add(center().sub(orbit.target));orbit.target.copy(center());orbit.update()}
    el('mass').value=mass+' g'
    el('state').textContent=attract?'ATTRACTED':!gap?'TOUCHDOWN':v?'GLIDING':docked?'AT PLATFORM':'HOVERING'
    el('gap').textContent=gap.toFixed(2)+' mm gap'
    el('speed').textContent=Math.round(v/10)+' cm/s'
    el('push').disabled=!gap||(!s&&angle<1)
    el('board').disabled=!docked
    el('board').textContent=aboard?'Unload riders':'Board riders'
    el('gate').disabled=(angle>0&&angle<1)||(s>0&&(s<.85||s>tau-1))
    el('gate').textContent=open?'Close gate':'Open gate'
    renderer.render(scene,camera)
  })
}
start().catch(error=>{el('state').textContent='Model load failed';console.error(error)})
