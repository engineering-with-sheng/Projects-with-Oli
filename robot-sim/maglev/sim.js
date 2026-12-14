import * as T from 'three'
import {OrbitControls} from 'three/addons/controls/OrbitControls.js'
import {STLLoader} from 'three/addons/loaders/STLLoader.js'
import rail from '../../maglev/track.stl?url'
import {balance} from '../../maglev/physics.mjs'
import frame from '../../maglev/frame.stl?url'
import port from '../../maglev/port.stl?url'
import star from '../../maglev/starboard.stl?url'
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
  const [track,carrier,left,right,shoe,stop,platform,pivot,arm]=await Promise.all(
    [rail,frame,port,star,keeper,buffer,deck,base,lever].map(url=>loader.loadAsync(url)))
  track.rotateX(Math.PI)
  const rails=[],shells=[],riders=[],gates=[]
  for(let i=-225;i<=225;i+=150)
    rails.push(add(scene,track,0x7891a9,i,0,18))
  const station=add(scene,platform,0x386997,-237,-39,25)
  station.rotation.x=Math.PI
  const line=add(scene,box(126,3,.5),0xffce4a,-172,-44,25)
  const chassis=add(train,carrier,0x22344b,0,0,1.6)
  chassis.rotation.x=Math.PI
  for(const s of [-1,1]){
    add(scene,box(600,12.7,3),0xffad31,0,s*23,19.5)
    for(const x of [-50,50])add(train,box(32,12.7,3),0x00dfd1,x,s*23,-1.5)
    add(train,shoe,0x30465f,-72,s>0?25.2:-34.2,-19)
    const geo=(s>0?left:right).rotateX(-s*Math.PI/2)
    const body=add(train,geo,0xe5efff,0,0,0)
    shells.push(body)
    body.material.onBeforeCompile=shader=>{
      shader.vertexShader='varying vec3 localPoint;\n'+shader.vertexShader.replace('#include <begin_vertex>','#include <begin_vertex>\nlocalPoint=position;')
      shader.fragmentShader='varying vec3 localPoint;\n'+shader.fragmentShader.replace('#include <color_fragment>',`
        #include <color_fragment>
        vec3 q=abs(localPoint);
        float width=19.0-0.00255*q.x*q.x;
        if(q.z>8.5 && q.y<width+4.0)diffuseColor.rgb=vec3(.018,.16,.81);
        if(q.z>10.0 && q.y<width && q.x<74.0)diffuseColor.rgb=vec3(.008,.021,.05);
        if(q.x<50.0 && q.z>11.0 && q.z<19.0 && q.y>25.0)
          diffuseColor.rgb=mod(q.x+1.,12.)<1.0?vec3(.06,.10,.14):vec3(.012,.035,.07);
        if(q.z<6.0)diffuseColor.rgb=vec3(.015,.04,.09);
        if(q.z>6.0 && q.z<7.5)diffuseColor.rgb=vec3(.015,.19,.9);
      `)
    }
    const x=s*264
    add(scene,pivot,0x415975,x,-61,0)
    const gate=add(scene,arm,0xff603a,x,-61,28)
    for(let y=10;y<72;y+=16)add(gate,box(10,7,.4),0xfff6d7,0,y,8)
    const bolt=new T.CylinderGeometry(4,4,4,24).rotateX(Math.PI/2)
    add(scene,bolt,0xdddddd,x,-61,38)
    const pin=add(scene,bolt,0xffcc35,x,-79,38)
    add(scene,stop,0xee6645,s*301,s>0?5:29,0).rotation.z=s>0?0:Math.PI
    const button=el(s<0?'west':'east')
    const g={s,gate,pin,button,open:false,t:0}
    button.onclick=()=>{g.open=!g.open}
    gates.push(g)
  }
  for(let i=0;i<4;i++){
    const person=new T.Group()
    scene.add(person)
    add(person,new T.CylinderGeometry(3,4,10,12).rotateX(Math.PI/2),[0xff5656,0xffba24,0x756aff,0x6bce82][i],0,0,5)
    add(person,new T.SphereGeometry(3.5),0xffd899,0,0,13)
    riders.push(person)
  }
  let x,v,follow,cut,aboard,last=performance.now()
  function center(){return new T.Vector3(follow?x:0,0,22)}
  function view(){
    camera.aspect=canvas.clientWidth/canvas.clientHeight
    renderer.setSize(canvas.clientWidth,canvas.clientHeight,false)
    camera.updateProjectionMatrix()
    const d=follow?Math.max(340,365/camera.aspect):Math.max(550,645/camera.aspect)
    orbit.target.copy(center())
    camera.position.set(cut?.18:.46,-1,cut?.48:.64).normalize().multiplyScalar(d).add(orbit.target)
    orbit.update()
    el('focus').textContent=follow?'Full track':'Follow train'
    el('cut').textContent=cut?'Show body':'See magnets'
    shells.forEach(m=>m.visible=!cut)
    station.visible=line.visible=!cut
    for(const m of [chassis,...rails]){
      m.material.transparent=cut;m.material.opacity=cut?.18:1
      m.material.depthWrite=!cut;m.material.needsUpdate=true
    }
  }
  window.addEventListener('resize',view)
  el('focus').onclick=()=>{follow=!follow;view()}
  el('cut').onclick=()=>{cut=!cut;view()}
  function reset(){
    x=-172;v=0;aboard=cut=false;follow=true
    for(const g of gates){g.open=false;g.t=0}
    el('load').value=0;el('br').value=160;el('mass').value=83;el('poles').selectedIndex=0;view()
  }
  el('reset').onclick=reset
  el('board').onclick=()=>{aboard=!aboard}
  const grams=()=>Number(el('mass').value)+Number(el('load').value)+(aboard?4:0)
  for(const s of [-1,1])el(s<0?'back':'push').onclick=()=>{v=s*Math.min(400,295*83/grams())}
  reset()
  renderer.setAnimationLoop(now=>{
    const dt=Math.min(.05,(now-last)/1000)
    last=now
    const attract=el('poles').selectedIndex
    const b=balance(grams(),el('br').value/1000)
    const gap=attract?0:b.gap
    const free=gap>0&&gap<7
    if(!free)v=0
    for(const g of gates){
      g.t=T.MathUtils.clamp(g.t+(g.open?1:-1)*dt*2.8,0,1)
      g.gate.rotation.z=-g.s*g.t*Math.PI/2
      g.pin.visible=g.t===0||g.t===1
      g.pin.position.set(264*g.s+(g.t?18*g.s:0),g.t?-61:-79,38)
      g.button.disabled=(g.t>0&&g.t<1)||x*g.s>172||(v*g.s>0&&x*g.s>15)
      g.button.textContent=(g.open?'Close ':'Open ')+(g.s<0?'left':'right')
    }
    const lo=gates[0].t===1?-214:-172,hi=gates[1].t===1?214:172
    x=T.MathUtils.clamp(x+v*dt,lo,hi)
    if(x===lo&&v<0||x===hi&&v>0)v=0
    v=Math.sign(v)*Math.max(0,Math.abs(v)-dt*42)
    const docked=x===-172&&!v&&!gates[0].open&&!gates[0].t
    train.position.set(x,0,24+gap)
    riders.forEach((p,i)=>{
      p.visible=aboard?cut:!cut
      p.position.set((aboard?x:-172)+(i-1.5)*19,aboard?0:-62,aboard?train.position.z+2:25)
    })
    if(follow){camera.position.add(center().sub(orbit.target));orbit.target.copy(center());orbit.update()}
    el('cargo').value=el('load').value+' g'
    el('field').value=el('br').value+' mT'
    el('empty').value=el('mass').value+' g'
    el('state').textContent=attract?'ATTRACTED':!gap?'TOUCHDOWN':gap===7?'KEEPER CONTACT':v?'GLIDING':docked?'AT PLATFORM':x===hi||x===lo?'STOPPED':'HOVERING'
    el('gap').textContent=gap.toFixed(2)+' mm gap'
    el('speed').textContent=Math.round(Math.abs(v)/10)+' cm/s'
    el('forces').textContent=attract?'Opposite poles pull the car down.':
      'Lift '+b.force.toFixed(3)+' N · Weight '+b.weight.toFixed(3)+' N · '+(free?'Each pad '+(b.force/4).toFixed(3)+' N':'Contact load '+Math.abs(b.force-b.weight).toFixed(3)+' N')
    const movingGate=gates.some(g=>g.t>0&&g.t<1)
    el('push').disabled=!free||x===hi||movingGate
    el('back').disabled=!free||x===lo||movingGate
    el('board').disabled=!docked
    el('board').textContent=aboard?'Unload riders':'Board riders'
    renderer.render(scene,camera)
  })
}
start().catch(error=>{el('state').textContent='Model load failed';console.error(error)})
