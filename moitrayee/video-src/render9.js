const {chromium}=require('playwright');const fs=require('fs');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
const errs=[];p.on('pageerror',e=>errs.push(e.message));
await p.goto('file://'+process.cwd()+'/'+(process.env.SCENE||'scene.html')+(process.env.HASH?'#'+process.env.HASH:''));await p.evaluate(()=>window.ready);await p.waitForTimeout(300);
const only=process.argv[2]?process.argv[2].split(',').map(Number):null;const OUT=process.env.OUT||'frames';fs.mkdirSync(OUT,{recursive:true});
const FPS=+(process.env.FPS||30),N=Math.round((await p.evaluate(()=>window.DUR||9.6))*FPS);
for(let i=+(process.env.FROM||0);i<N;i++){const t=i/FPS;if(only&&!only.includes(i))continue;
  await p.evaluate(t=>window.render(t),t);
  await p.locator('#c').screenshot({path:`${OUT}/f${String(i).padStart(4,'0')}.jpg`,type:'jpeg',quality:92});}
console.log('errors',errs);await b.close();})();
