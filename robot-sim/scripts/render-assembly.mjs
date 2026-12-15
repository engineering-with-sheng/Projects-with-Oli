// Render maglev/assembly.html frame by frame to a seamless MP4 and GIF.
//   node scripts/render-assembly.mjs                 full loop into ../maglev/
//   node scripts/render-assembly.mjs --at 0,5.5,12   stills only, into ./stills/
// Needs ffmpeg on PATH and Chrome or Edge (set CHROME to override the path).
import {createServer} from 'vite'
import {spawn} from 'node:child_process'
import {existsSync,mkdirSync,mkdtempSync,rmSync,writeFileSync} from 'node:fs'
import {tmpdir} from 'node:os'
import {join} from 'node:path'
import {fileURLToPath} from 'node:url'
const root=fileURLToPath(new URL('..',import.meta.url))
const FPS=30,W=1920,H=1080
const at=process.argv.indexOf('--at')
const stills=at>0?process.argv[at+1].split(',').map(Number):null
const chrome=process.env.CHROME??[
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
  '/usr/bin/google-chrome','/usr/bin/chromium'].find(existsSync)
if(!chrome)throw Error('Set CHROME to a Chrome or Edge executable')
const profile=mkdtempSync(join(tmpdir(),'assembly-'))
const server=await createServer({root,logLevel:'error',server:{port:5199,host:'127.0.0.1'}})
await server.listen()
const base=server.resolvedUrls.local[0]
const browser=spawn(chrome,['--headless=new','--remote-debugging-port=0','--user-data-dir='+profile,
  '--hide-scrollbars','--no-first-run','--use-angle=default','--enable-unsafe-swiftshader','about:blank'],{stdio:['ignore','ignore','pipe']})
const run=(args,input)=>new Promise((ok,no)=>{
  const p=spawn('ffmpeg',['-y','-loglevel','error',...args],{stdio:[input?'pipe':'ignore','inherit','inherit']})
  p.on('exit',c=>c?no(Error('ffmpeg '+c)):ok());p.on('error',no)
  input?.(p.stdin)
})
try{
  const port=await new Promise(ok=>{let s='';browser.stderr.on('data',d=>{const m=(s+=d).match(/127\.0\.0\.1:(\d+)/);if(m)ok(m[1])})})
  const page=(await(await fetch(`http://127.0.0.1:${port}/json`)).json()).find(p=>p.type==='page')
  const ws=new WebSocket(page.webSocketDebuggerUrl)
  await new Promise(ok=>ws.onopen=ok)
  let id=0;const wait=new Map()
  ws.onmessage=e=>{
    const m=JSON.parse(e.data)
    if(m.method==='Runtime.exceptionThrown')console.error(m.params.exceptionDetails.exception?.description)
    if(wait.has(m.id)){const [ok,no]=wait.get(m.id);wait.delete(m.id);m.error?no(Error(m.error.message)):ok(m.result)}
  }
  const send=(method,params={})=>new Promise((ok,no)=>{wait.set(++id,[ok,no]);ws.send(JSON.stringify({id,method,params}))})
  const js=async expression=>(await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true})).result.value
  await send('Runtime.enable')
  await send('Emulation.setDeviceMetricsOverride',{width:W,height:H,deviceScaleFactor:1,mobile:false})
  await send('Page.navigate',{url:base+'maglev/assembly.html?still'})
  for(let i=0;!(await js('!!window.assembly'));i++){
    if(i>300)throw Error('Page did not load')
    await new Promise(r=>setTimeout(r,100))
  }
  const frame=async t=>{
    await js(`assembly.pose(${t})`)
    return Buffer.from((await send('Page.captureScreenshot',{format:stills?'png':'jpeg',...(stills?{}:{quality:96})})).data,'base64')
  }
  if(stills){
    mkdirSync(join(root,'stills'),{recursive:true})
    for(const t of stills)writeFileSync(join(root,'stills',t.toFixed(2)+'.png'),await frame(t))
  }else{
    const loop=await js('assembly.LOOP'),count=loop*FPS,out=join(root,'../maglev/assembly')
    await run(['-f','image2pipe','-c:v','mjpeg','-framerate',String(FPS),'-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
      '-c:v','libx264','-crf','22','-preset','slow','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-movflags','+faststart',out+'.mp4'],async pipe=>{
      for(let i=0;i<count;i++){
        if(!pipe.write(await frame(i/FPS)))await new Promise(r=>pipe.once('drain',r))
        if(i%60===0)console.log(`${i}/${count}`)
      }
      pipe.end()
    })
    await run(['-i',out+'.mp4','-vf','fps=10,scale=640:-1:flags=lanczos,hqdn3d=3:2:4:3,split[a][b];[a]palettegen=max_colors=72[p];[b][p]paletteuse=dither=none:diff_mode=rectangle','-loop','0',out+'.gif'])
  }
  ws.close()
}finally{
  browser.kill()
  await server.close()
  await new Promise(r=>setTimeout(r,800))
  try{rmSync(profile,{recursive:true,force:true})}catch{}
}
