import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import rail from '../../maglev/track.stl?url'
import body from '../../maglev/oliver-express.stl?url'
import stop from '../../maglev/stop.stl?url'

const el=id=>document.getElementById(id)
const canvas=document.querySelector('canvas')
const renderer=new T.WebGLRenderer({canvas,alpha:true,antialias:true})
renderer.setPixelRatio(Math.min(2,devicePixelRatio))
const scene=new T.Scene(), camera=new T.PerspectiveCamera(34,1,1,4000)
camera.up.set(0,0,1)
const orbit=new OrbitControls(camera,canvas)
orbit.enablePan=false
orbit.minDistance=85
orbit.maxDistance=2400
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
  const [track,car,end]=await Promise.all([rail,body,stop].map(url=>loader.loadAsync(url)))
  for(let i=-300;i<300;i+=150){
    add(scene,track,0x90bbdf,i,-23,0,.34)
    add(scene,box(149,49,1.5),0x54789b,i+75,0,.75)
  }
  add(scene,end,0xff6945,300,-24.6,0)
  add(scene,end,0xff6945,-300,24.6,0).rotation.z=Math.PI
  add(train,car,0x19c6b0,-55,-22.4,0)
  const magnets=[]
  for(const y of [-15,15]){
    add(scene,box(600,12.7,3),0xffb443,0,y,3.1)
    magnets.push(add(train,box(108,12.7,3),0xffb443,0,y,-1.5))
  }
  const cargo=add(train,box(56,29,1),0xf26c45,0,0,1.2)
  let x=-225,v=0,dir=1,follow=canvas.clientWidth<600,last=performance.now()
  function view(){
    camera.aspect=canvas.clientWidth/canvas.clientHeight
    renderer.setSize(canvas.clientWidth,canvas.clientHeight,false)
    camera.updateProjectionMatrix()
    const d=follow?Math.max(205,210/camera.aspect):Math.max(540,590/camera.aspect)
    orbit.target.set(follow?x:0,0,12)
    camera.position.set(.32,-.93,follow?.18:.49).normalize().multiplyScalar(d).add(orbit.target)
    orbit.update()
    el('focus').textContent=follow?'Full track':'Follow train'
  }
  window.addEventListener('resize',view)
  el('focus').onclick=()=>{follow=!follow;view()}
  el('reset').onclick=()=>{
    x=-225;v=0;dir=1;follow=canvas.clientWidth<600
    el('load').value=0;el('poles').selectedIndex=0;view()
  }
  el('push').onclick=()=>{v=dir*Math.min(550,Math.abs(v)+260*45/(45+Number(el('load').value)))}
  view()
  renderer.setAnimationLoop(now=>{
    const dt=Math.min(.05,(now-last)/1000)
    last=now
    const mass=Number(el('load').value), attract=el('poles').selectedIndex
    const gap=attract?0:Math.max(0,2*Math.log2(100/(45+mass)))
    if(!gap)v=0
    x+=v*dt
    v=Math.sign(v)*Math.max(0,Math.abs(v)-dt*42)
    if(Math.abs(x)>=245){
      dir=-Math.sign(x);x=-dir*244.99;v=0
    }
    train.position.set(x,0,7.6+gap)
    cargo.visible=mass>0
    cargo.scale.z=mass/5
    cargo.position.z=1.2+mass/10
    magnets.forEach(m=>m.material.color.setHex(attract?0x3888ff:0xffb443))
    if(follow){camera.position.x+=x-orbit.target.x;orbit.target.x=x;orbit.update()}
    el('mass').value=mass+' g'
    el('state').textContent=attract?'ATTRACTED':!gap?'TOUCHDOWN':v?'GLIDING':'HOVERING'
    el('gap').textContent=gap.toFixed(2)+' mm gap'
    el('speed').textContent=Math.round(Math.abs(v)/10)+' cm/s'
    el('push').textContent=dir>0?'Push train →':'← Push train'
    el('push').disabled=!gap
    renderer.render(scene,camera)
  })
}
start().catch(error=>{el('state').textContent='Model load failed';console.error(error)})
