from flask import Flask, request, jsonify, send_from_directory, render_template_string
from werkzeug.utils import secure_filename
from pathlib import Path
import socket

app = Flask(__name__)
BASE = Path(__file__).resolve().parent
UPLOADS = BASE / "uploads"
UPLOADS.mkdir(exist_ok=True)
ORDER_FILE = BASE / 'photo_order.json'

ALLOWED = {".jpg", ".jpeg", ".png", ".webp", ".gif"}

PAGE = r"""
<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Something For Ekta ♡</title>
<style>
@import url('https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&family=DM+Sans:wght@300;400;500&display=swap');
*{box-sizing:border-box;margin:0}
body{background:#10060d;color:#fff0e9;font-family:'DM Sans',sans-serif;overflow-x:hidden}
#bg{position:fixed;inset:0;z-index:0;pointer-events:none}
.ambient{position:fixed;inset:0;overflow:hidden;pointer-events:none;z-index:1}
.petal,.heart{position:absolute;top:-35px;animation:fall linear infinite;opacity:.75}
.petal{width:12px;height:17px;border-radius:90% 10% 90% 10%;background:linear-gradient(140deg,#ffc0d4,#a92e5c);box-shadow:0 0 14px #e65d8d77}
.heart{color:#f28aaa;text-shadow:0 0 15px #ff6b9b}
@keyframes fall{to{transform:translate(90px,110vh) rotate(650deg);opacity:0}}
.screen{position:relative;z-index:2;min-height:100svh;display:none;align-items:center;justify-content:center;text-align:center;padding:30px 20px}
.screen.active{display:flex;animation:fade 1s ease}
@keyframes fade{from{opacity:0;filter:blur(7px)}to{opacity:1;filter:blur(0)}}
.content{width:min(680px,100%)}
h1,h2,.serif{font-family:'Cormorant Garamond',serif;font-weight:400}
.title{font-size:clamp(40px,8vw,76px);line-height:1.05}
.pink{color:#f5a2bc;font-style:italic;text-shadow:0 0 28px #ed699b77}
.eyebrow{font-size:10px;letter-spacing:5px;text-transform:uppercase;color:#e9c9a0}
.small{font-size:13px;line-height:1.9;color:#d8b9c5;font-weight:300}
.divider{width:75px;height:1px;background:linear-gradient(90deg,transparent,#e9c9a0,transparent);margin:24px auto}
.btn{border:1px solid #e7b3c6;background:linear-gradient(120deg,#f5b0c6,#b9567e);color:#270b18;padding:14px 28px;border-radius:40px;letter-spacing:1px;font-size:12px;margin-top:28px}
.btn:disabled{opacity:.4}
.bottle-area{width:170px;height:230px;margin:28px auto;position:relative;cursor:pointer;animation:bob 3s ease-in-out infinite;filter:drop-shadow(0 0 22px #ed7ba455)}
@keyframes bob{50%{transform:translateY(-12px)}}
.bottle{position:absolute;bottom:0;left:25px;width:120px;height:175px;border:2px solid #e8c6d080;border-radius:32px 32px 25px 25px;background:linear-gradient(100deg,#ffffff22,#eab5d025,#ffffff08);backdrop-filter:blur(5px);box-shadow:inset 8px 0 15px #ffffff15}
.bottle:before{content:"";position:absolute;top:-42px;left:37px;width:42px;height:43px;border:2px solid #e8c6d080;background:#f2d7e322;border-radius:8px 8px 2px 2px}
.bottle:after{content:"";position:absolute;top:-53px;left:33px;width:50px;height:13px;border-radius:4px;background:linear-gradient(90deg,#b47b65,#f5d2ad,#ad735c)}
.label{position:absolute;top:55px;left:9px;right:9px;padding:13px 3px;border:1px solid #f2d4d6aa;background:#63263e77;font:20px 'Cormorant Garamond',serif}
.bottle-hint{font-size:11px;letter-spacing:3px;color:#f1b8cc}
.flower{font-size:70px;margin:25px;filter:drop-shadow(0 0 20px #ff6597);animation:pulse 2s infinite}
@keyframes pulse{50%{transform:scale(1.12)}}
.panel{margin:28px auto;padding:24px;border:1px solid #e4a9bf66;background:#ffffff08;border-radius:20px;max-width:560px}
input[type=file]{max-width:100%;color:#f7dce6}
#status{margin-top:15px}
#gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(85px,1fr));gap:10px;margin-top:18px}
.thumb{width:100%;aspect-ratio:1;object-fit:cover;border-radius:10px;border:1px solid #e8b5c8}
#showcase{display:none;position:fixed;inset:0;z-index:8;background:radial-gradient(ellipse at 50% 40%,#78304f 0%,#321225 38%,#10060d 78%);align-items:center;justify-content:center;flex-direction:column;padding:20px;overflow:hidden}
#showcase:before{content:'';position:absolute;inset:-30%;background:repeating-conic-gradient(from 0deg at 50% 50%,#ffd6e51a 0deg 2deg,transparent 2deg 18deg);animation:spinGlow 38s linear infinite;pointer-events:none}
@keyframes spinGlow{to{transform:rotate(360deg)}}
.cinema-glow{position:absolute;inset:0;pointer-events:none;background:radial-gradient(circle at 15% 20%,#ffc4dc30,transparent 24%),radial-gradient(circle at 85% 75%,#ffb1d52b,transparent 28%);animation:breathe 5s ease-in-out infinite alternate}
@keyframes breathe{to{opacity:.45;filter:brightness(1.6)}}
.cinema-heart{position:absolute;color:#ff9fc6;text-shadow:0 0 12px #ff6fa9,0 0 32px #ff6fa9;opacity:.5;animation:heartFloat 7s ease-in-out infinite;pointer-events:none}
@keyframes heartFloat{0%,100%{transform:translateY(25px) scale(.8);opacity:.15}50%{transform:translateY(-35px) scale(1.25);opacity:.75}}
#birthdayBanner{position:relative;z-index:1;font:italic clamp(28px,5vw,46px) 'Cormorant Garamond',serif;color:#ffe0ec;text-shadow:0 0 18px #ff72a8,0 0 40px #ff4d91;margin-bottom:12px;letter-spacing:1px}
#counter,#slide,#slideText{position:relative;z-index:1}
#slide{max-width:min(85vw,550px);max-height:62vh;object-fit:contain;border:1px solid #f3c4d488;border-radius:12px;box-shadow:0 0 25px #ff91bd55,0 20px 90px #ed669366,0 0 90px #ff6fa933}
#showcase.visible{display:flex}
#slide{max-width:min(85vw,550px);max-height:68vh;object-fit:contain;border:1px solid #f3c4d488;border-radius:8px;box-shadow:0 20px 90px #ed669344;opacity:0;transform:scale(.94);transition:1s}
#slide.show{opacity:1;transform:scale(1)}
#slideText{font:italic clamp(17px,2.6vw,22px)/1.5 'Cormorant Garamond',serif;color:#ffd5e4;margin-top:22px;max-width:min(760px,90vw)}
.final{background:radial-gradient(ellipse at 50% 20%,#6a263c66,transparent 60%),linear-gradient(160deg,#130610,#260b19 60%,#090309)}
.final-layout{width:min(1100px,100%);display:grid;grid-template-columns:1fr 1.15fr;gap:35px;align-items:center}
.final-gallery{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:18px;align-items:start}
.memory-card{position:relative;padding:10px 10px 16px;border:1px solid #e7a9c477;border-radius:16px;background:linear-gradient(145deg,#ffffff12,#ffffff05);box-shadow:0 16px 40px #0007;overflow:hidden;backdrop-filter:blur(8px)}
.memory-card:nth-child(even){transform:translateY(22px)}
.final-photo{display:block;width:100%;height:210px;object-fit:cover;border-radius:10px;border:1px solid #f3c4d488;box-shadow:0 8px 28px #0007}
.memory-number{font-size:9px;letter-spacing:3px;color:#e9b4c9;margin:14px 3px 7px;text-transform:uppercase}
.memory-caption{font:italic 17px/1.55 'Cormorant Garamond',serif;color:#f4d9e4;margin:0 3px}
.gallery-heading{grid-column:1/-1;text-align:center;font:italic 30px 'Cormorant Garamond',serif;color:#ffd7e5;margin:0 0 4px}
.final-message{text-align:left;padding:20px}
.final-message h1{font-size:clamp(42px,6vw,66px);line-height:1.05}
.wish{font:22px/1.65 'Cormorant Garamond',serif;color:#f6dce4;margin-top:22px}
.signature{margin-top:25px;font-size:11px;letter-spacing:2px;color:#e6b4c7}
@media(max-width:700px){.final-layout{grid-template-columns:1fr;gap:25px}.final-gallery{max-width:520px;margin:auto}.final-photo{height:155px}.memory-caption{font-size:16px}.final-message{text-align:center;padding:5px}.wish{font-size:20px}}
</style>
</head>
<body>
<canvas id="bg"></canvas><div class="ambient" id="ambient"></div>

<section class="screen active" id="p1"><div class="content">
 <p class="eyebrow">A little mystery awaits</p>
 <h1 class="title" style="margin-top:22px">Ekta,<br><span class="pink">something for you.</span></h1>
 <div class="bottle-area" id="bottle" role="button" tabindex="0" aria-label="Open surprise">
  <div class="bottle"><div class="label">A little<br>surprise ♡</div></div>
 </div>
 <p class="bottle-hint">✦ TAP THE BOTTLE ✦</p>
 <p class="small" style="margin-top:18px">A little something, made just for you.</p>
</div></section>

<section class="screen" id="p2"><div class="content">
 <p class="eyebrow">The surprise is waiting</p><div class="flower">🌹</div>
 <h1 class="title">Are you ready<br><span class="pink">to see something special?</span></h1>
 <div class="divider"></div><p class="small">Take a little moment. This one's made to make you smile.</p>
 <button class="btn" onclick="beginSurprise()">YES, I'M READY ✨</button>
</div></section>

<div id="showcase"><div class="cinema-glow"></div><div id="cinemaHearts"></div><div id="birthdayBanner">Happy Birthday, Ekta ✨</div><p class="eyebrow" id="counter" style="margin-bottom:22px"></p>
 <img id="slide" alt="A special memory"><p id="slideText">A little moment to remember ♡</p></div>

<section class="screen final" id="p4"><div class="final-layout">
 <div class="final-gallery" id="finalGallery"><h2 class="gallery-heading">Our little collection of memories ♡</h2></div>
 <div class="final-message">
  <p class="eyebrow">A special day · A special person</p>
  <h1>Happy Birthday,<br><span class="pink">Ekta!</span> ♡</h1>
  <div class="divider" style="margin-left:0"></div>
  <div class="wish">Can you believe it? From being together in 2nd class to reaching 12th class, we have collected almost 12 years of memories. So many school-day moments, silly laughs, little conversations, unexpected surprises and stories that deserve a place of their own. Time has moved so quickly, but those memories still feel special.<br><br>To my Pinky, Babu, Madam Ji and Mohtarma — every name carries its own little memory and smile. You have a way of making ordinary moments memorable, and I hope you never forget how appreciated you are. Keep being curious, kind, confident and completely yourself.<br><br>I hope this new year brings you happiness, good opportunities, success in the things you work for, and countless reasons to smile. Whatever new chapters life brings after school, the memories from 2nd to 12th class will always be a beautiful part of our story. Here's to you and to many more moments worth remembering. ♡</div>
  <p class="signature">MADE WITH LOTS OF AFFECTION ♡</p>
  <p class="small" style="margin-top:22px">Have the most beautiful birthday, Ekta. Love you. 🌷</p>
 </div>
</div></section>

<script>
const ambient=document.getElementById('ambient');
const cinemaHearts=document.getElementById('cinemaHearts');
for(let i=0;i<18;i++){const h=document.createElement('span');h.className='cinema-heart';h.textContent=i%3===0?'♡':'♥';h.style.left=(4+Math.random()*92)+'%';h.style.top=(8+Math.random()*84)+'%';h.style.fontSize=(14+Math.random()*28)+'px';h.style.animationDelay=(-Math.random()*7)+'s';h.style.animationDuration=(5+Math.random()*6)+'s';cinemaHearts.appendChild(h)}
for(let i=0;i<55;i++){
 const e=document.createElement('div');e.className=Math.random()>.48?'petal':'heart';
 if(e.className==='heart')e.textContent='♥';
 e.style.left=Math.random()*100+'%';e.style.animationDuration=(8+Math.random()*12)+'s';
 e.style.animationDelay=(-Math.random()*15)+'s';ambient.appendChild(e);
}
function go(n){document.querySelectorAll('.screen').forEach(x=>x.classList.remove('active'));document.getElementById('p'+n).classList.add('active');window.scrollTo(0,0)}
function openBottle(){const b=document.getElementById('bottle');b.style.transform='scale(1.2) rotate(8deg)';b.style.opacity=0;setTimeout(()=>go(2),700)}
document.getElementById('bottle').onclick=openBottle;
document.getElementById('bottle').onkeydown=e=>{if(e.key==='Enter'||e.key===' ')openBottle()};


let photos=[],timer;
const captions=[
 'From our 2nd-class days to reaching 12th together, so many little moments have turned into memories I will always value. This picture is a reminder of how much laughter and happiness can fit into one journey. ♡',
 'Almost 12 years of knowing each other means countless stories, funny conversations and moments that still make me smile. I hope this memory reminds you how special those simple days can be.',
 'Some people become part of the best chapters of our school life. Thank you for all the smiles, the shared moments and the memories that made ordinary days feel a little more special.',
 'We have grown through so many classes, changes and new experiences, but the memories from this journey remain precious. May life keep giving you reasons to smile as brightly as you do in this moment.',
 'A photograph can hold only one moment, but behind it there can be a hundred little stories. This one is for the laughs, the conversations and the unforgettable memories we have collected along the way.',
 'From classroom memories to the moments we never planned, our journey has been full of little surprises. I hope the years ahead bring you new adventures, kind people and happiness in abundance.',
 'Keep being your cheerful, thoughtful and wonderfully unique self. You deserve to feel proud of how far you have come, and I hope this birthday is the beginning of a year filled with good things.',
 'Here is to all the laughter that arrived unexpectedly, the silly moments that became favourite memories and the days that turned out better simply because we shared them.',
 'Not every memory needs a grand occasion. Sometimes the smallest moments become the ones we remember most. I am glad this little chapter is part of our almost 12-year story. ♡',
 'As you step into another year, I hope you keep discovering what makes you happy. May your efforts bring success, your friendships bring comfort and your days bring many reasons to celebrate.',
 'This frame is a tiny reminder of a much bigger collection of memories. Thank you for being part of so many school-day stories that I will look back on with a smile.',
 'The journey from 2nd class to 12th class has been a whole collection of growing up, learning and laughing. The next chapters are waiting, and I hope they are every bit as bright and beautiful for you.'
];
async function beginSurprise(){
 try{const music = new Audio('/music/WhatsApp%20Audio%202026-12-28%20at%201.52.30%20PM%20(1).mpeg');
music.loop = true;
music.play();
  const r=await fetch('/api/photos');
  const data=await r.json();
  photos=data.files||[];
  if(!photos.length){
   document.querySelector('#p2 .small').textContent='The memories are still being prepared. Please check back soon. ♡';
   return;
  }
  slideshow();
 }catch(e){
  document.querySelector('#p2 .small').textContent='The surprise could not load just now. Please refresh and try again. ♡';
 }
}
function slideshow(){
 let i=0;
 const show=document.getElementById('showcase'),img=document.getElementById('slide');
 show.classList.add('visible');
 function step(){
  img.classList.remove('show');
  setTimeout(()=>{
   img.src='/uploads/'+encodeURIComponent(photos[i]);
   img.onload=()=>img.classList.add('show');
   document.getElementById('counter').textContent='A LITTLE MEMORY · '+String(i+1).padStart(2,'0')+' / '+String(photos.length).padStart(2,'0');
   document.getElementById('slideText').textContent=captions[i%captions.length];
  },550);
  clearTimeout(timer);
  timer=setTimeout(()=>{
   i++;
   if(i<photos.length)step();
   else{show.classList.remove('visible');finalGallery()}
  },4300);
 }
 step();
}
function finalGallery(){
 const g=document.getElementById('finalGallery');g.innerHTML='<h2 class="gallery-heading">Our little collection of memories ♡</h2>';
 photos.forEach((name,index)=>{
  const card=document.createElement('article');card.className='memory-card';
  const img=document.createElement('img');img.className='final-photo';img.src='/uploads/'+encodeURIComponent(name);img.alt='A special shared memory '+(index+1);
  const number=document.createElement('p');number.className='memory-number';number.textContent='MEMORY '+String(index+1).padStart(2,'0');
  const caption=document.createElement('p');caption.className='memory-caption';caption.textContent=captions[index%captions.length];
  card.append(img,number,caption);g.appendChild(card);
 });
 go(4);
}
</script>

<script type="module">
import * as THREE from 'https://cdn.jsdelivr.net/npm/three@0.160.0/build/three.module.js';
const canvas=document.getElementById('bg'),scene=new THREE.Scene();
const camera=new THREE.PerspectiveCamera(45,innerWidth/innerHeight,.1,100);camera.position.z=10;
const renderer=new THREE.WebGLRenderer({canvas,alpha:true,antialias:true});
renderer.setSize(innerWidth,innerHeight);renderer.setPixelRatio(Math.min(devicePixelRatio,1.5));
renderer.outputColorSpace=THREE.SRGBColorSpace;renderer.toneMapping=THREE.ACESFilmicToneMapping;
scene.add(new THREE.AmbientLight(0xffdce8,1.2));
const lamp=new THREE.PointLight(0xff669a,65,30);lamp.position.set(0,3,5);scene.add(lamp);
const roses=[];
function petalGeo(len,w,curve){
 const g=new THREE.BufferGeometry(),v=[],idx=[];
 const rows=20,cols=12;
 for(let i=0;i<=rows;i++){const u=i/rows,ww=w*Math.pow(Math.sin(Math.PI*u),.65);
  for(let j=0;j<=cols;j++){const s=j/cols*2-1;v.push(s*ww,u*len,curve*Math.sin(Math.PI*u)*(1-s*s))}}
 for(let i=0;i<rows;i++)for(let j=0;j<cols;j++){const a=i*(cols+1)+j,b=a+cols+1;idx.push(a,b,a+1,b,b+1,a+1)}
 g.setAttribute('position',new THREE.Float32BufferAttribute(v,3));g.setIndex(idx);g.computeVertexNormals();return g;
}
function makeRose(x,y,s){
 const group=new THREE.Group();group.position.set(x,y,0);group.scale.setScalar(s);
 const layers=[{n:8,l:.75,w:.25,c:0x9d103f,r:.02},{n:10,l:.9,w:.31,c:0xc31c53,r:.12},{n:13,l:1,w:.36,c:0xe43b72,r:.22},{n:16,l:1.04,w:.39,c:0xf0789f,r:.31}];
 layers.forEach((L,k)=>{for(let i=0;i<L.n;i++){
  const m=new THREE.Mesh(petalGeo(L.l,L.w,.17),new THREE.MeshStandardMaterial({color:L.c,roughness:.4,side:THREE.DoubleSide,emissive:L.c,emissiveIntensity:.04}));
  const a=i/L.n*Math.PI*2+k*.18;m.rotation.z=a;m.position.set(Math.cos(a)*L.r,Math.sin(a)*L.r,k*.014);group.add(m);
 }});
 const stem=new THREE.Mesh(new THREE.CylinderGeometry(.025,.035,2.5,10),new THREE.MeshStandardMaterial({color:0x28633a,roughness:.8}));stem.position.y=-1.35;group.add(stem);
 for(let i=0;i<3;i++){const leaf=new THREE.Mesh(petalGeo(.7,.17,.08),new THREE.MeshStandardMaterial({color:i%2?0x286d40:0x3d854b,side:THREE.DoubleSide,roughness:.75}));leaf.position.y=-.8-i*.22;leaf.rotation.z=i%2?.7:-.7;group.add(leaf)}
 scene.add(group);roses.push(group);
}
makeRose(-4.3,2.8,.58);makeRose(4.3,-2.8,.62);makeRose(3.9,3.4,.34);
const count=350,pos=new Float32Array(count*3);
for(let i=0;i<count;i++){pos[i*3]=(Math.random()-.5)*13;pos[i*3+1]=(Math.random()-.5)*10;pos[i*3+2]=-Math.random()*3}
const geo=new THREE.BufferGeometry();geo.setAttribute('position',new THREE.BufferAttribute(pos,3));
const dust=new THREE.Points(geo,new THREE.PointsMaterial({color:0xffb0ca,size:.035,transparent:true,opacity:.7}));scene.add(dust);
function animate(){requestAnimationFrame(animate);const t=performance.now()*.001;roses.forEach((r,i)=>{r.rotation.y=Math.sin(t*.25+i)*.08;r.rotation.z=Math.sin(t*.2+i)*.025});dust.rotation.y=t*.02;renderer.render(scene,camera)}
animate();
addEventListener('resize',()=>{camera.aspect=innerWidth/innerHeight;camera.updateProjectionMatrix();renderer.setSize(innerWidth,innerHeight)});
</script>
</body></html>
"""

PREPARE_PAGE = r"""
<!doctype html><html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prepare Ekta's surprise</title>
<style>
*{box-sizing:border-box}body{margin:0;min-height:100vh;display:grid;place-items:center;background:radial-gradient(ellipse at 50% 0%,#61263f,#160812 70%);color:#ffe8f0;font-family:Arial,sans-serif;padding:22px}main{width:min(680px,100%);padding:28px;border:1px solid #d98aa9;border-radius:22px;background:#ffffff0b;text-align:center;box-shadow:0 20px 80px #0008}h1{font-family:Georgia,serif;font-weight:normal;color:#f4a9c4}p{line-height:1.7;color:#e6c5d1}input{max-width:100%;margin:18px 0}button{border:0;border-radius:30px;padding:13px 24px;background:#efa5c0;color:#32101f;font-weight:bold;cursor:pointer;margin:6px}#status{color:#f5c7d8}#gallery{display:grid;grid-template-columns:repeat(auto-fill,minmax(105px,1fr));gap:12px;margin-top:20px;text-align:center}.tile{position:relative;padding:7px;border:1px solid #d98aa988;border-radius:13px;background:#ffffff0c;cursor:grab}.tile.dragging{opacity:.35}.tile img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:8px;display:block}.tile small{display:block;color:#f5c7d8;margin-top:6px}.hint{font-size:12px;color:#d9aabd}#save{background:linear-gradient(120deg,#f8c1d4,#d875a0)}
</style></head><body><main>
<p>PRIVATE PREPARATION PAGE</p><h1>Prepare Ekta's memories ♡</h1>
<p>Select photos, upload them, then <b>drag the thumbnails</b> to arrange their order. The birthday slideshow will follow this exact order.</p>
<input id="photos" type="file" accept="image/*" multiple><br>
<button id="upload">UPLOAD PHOTOS</button><p id="status">Choose your photos, then upload them here.</p>
<p class="hint">Tip: press and hold a photo, then drag it left/right or up/down to reorder.</p>
<div id="gallery"></div><button id="save" style="display:none">SAVE PHOTO ORDER</button>
<p>When finished, share only the main birthday page link — not this preparation page.</p>
</main><script>
let ordered=[];const gallery=document.getElementById('gallery'),status=document.getElementById('status');
function render(){gallery.innerHTML='';ordered.forEach((name,i)=>{const tile=document.createElement('div');tile.className='tile';tile.draggable=true;tile.dataset.index=i;const img=document.createElement('img');img.src='/uploads/'+encodeURIComponent(name);const label=document.createElement('small');label.textContent='Photo '+(i+1);tile.append(img,label);tile.addEventListener('dragstart',e=>{tile.classList.add('dragging');e.dataTransfer.setData('text/plain',String(i))});tile.addEventListener('dragend',()=>tile.classList.remove('dragging'));tile.addEventListener('dragover',e=>e.preventDefault());tile.addEventListener('drop',e=>{e.preventDefault();const from=Number(e.dataTransfer.getData('text/plain')),to=Number(tile.dataset.index);if(from===to)return;const moved=ordered.splice(from,1)[0];ordered.splice(to,0,moved);render()});gallery.appendChild(tile)});document.getElementById('save').style.display=ordered.length?'inline-block':'none'}
async function loadExisting(){try{const r=await fetch('/api/photos');const d=await r.json();ordered=d.files||[];render()}catch(e){}}
document.getElementById('upload').onclick=async()=>{const files=Array.from(document.getElementById('photos').files||[]);if(!files.length){status.textContent='Please choose some photos first.';return;}const form=new FormData();files.forEach(f=>form.append('photos',f));status.textContent='Uploading your photos…';try{const r=await fetch('/upload',{method:'POST',body:form});const d=await r.json();if(!r.ok)throw new Error(d.error||'Upload failed');const latest=await fetch('/api/photos');const all=await latest.json();ordered=all.files||[];render();status.textContent=d.files.length+' photos uploaded. Now drag to arrange them! ♡';document.getElementById('photos').value=''}catch(e){status.textContent='Upload error: '+e.message}};
document.getElementById('save').onclick=async()=>{status.textContent='Saving your photo order…';try{const r=await fetch('/api/order',{method:'POST',headers:{'Content-Type':'application/json'},body:JSON.stringify({files:ordered})});const d=await r.json();if(!r.ok)throw new Error(d.error||'Could not save');status.textContent='Photo order saved! Your birthday slideshow is ready. ♡'}catch(e){status.textContent='Save error: '+e.message}};loadExisting();
</script></body></html>
"""

@app.get("/")
def home():
    return render_template_string(PAGE)

@app.get("/prepare")
def prepare():
    return render_template_string(PREPARE_PAGE)

@app.get("/api/photos")
def list_photos():
    available = {p.name for p in UPLOADS.iterdir() if p.is_file() and p.suffix.lower() in ALLOWED}
    if ORDER_FILE.exists():
        try:
            saved_order = __import__("json").loads(ORDER_FILE.read_text(encoding="utf-8"))
            files = [name for name in saved_order if name in available]
        except Exception:
            files = []
    else:
        files = []
    files += [p.name for p in sorted(UPLOADS.iterdir(), key=lambda p: p.stat().st_mtime) if p.is_file() and p.name in available and p.name not in files]
    return jsonify(files=files)

@app.post("/api/order")
def save_order():
    data = request.get_json(silent=True) or {}
    requested = data.get("files", [])
    available = {p.name for p in UPLOADS.iterdir() if p.is_file() and p.suffix.lower() in ALLOWED}
    if not isinstance(requested, list) or any(not isinstance(name, str) or name not in available for name in requested):
        return jsonify(error="Invalid photo order."), 400
    # Include any existing images omitted from the submitted order at the end.
    final_order = requested + [p.name for p in UPLOADS.iterdir() if p.is_file() and p.name in available and p.name not in requested]
    ORDER_FILE.write_text(__import__("json").dumps(final_order, ensure_ascii=False, indent=2), encoding="utf-8")
    return jsonify(ok=True, count=len(final_order))

@app.post("/upload")
def upload():
    files = request.files.getlist("photos")
    saved = []
    for file in files:
        if not file or not file.filename:
            continue
        name = secure_filename(file.filename)
        suffix = Path(name).suffix.lower()
        if suffix not in ALLOWED:
            continue
        # Avoid overwriting an existing upload.
        target = UPLOADS / name
        stem, ext, number = Path(name).stem, suffix, 1
        while target.exists():
            target = UPLOADS / f"{stem}_{number}{ext}"
            number += 1
        file.save(target)
        saved.append(target.name)
    if not saved:
        return jsonify(error="Please select JPG, PNG, WEBP or GIF images."), 400
    return jsonify(files=saved)


@app.get("/uploads/<path:filename>")
def uploaded_file(filename):
    return send_from_directory(UPLOADS, filename)


@app.get("/music/<path:filename>")
def music_file(filename):
    return send_from_directory(
        BASE / "music",
        filename,
        mimetype="audio/mpeg"
    )

    

def local_ip():
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    try:
        s.connect(("8.8.8.8", 80))
        return s.getsockname()[0]
    except OSError:
        return "127.0.0.1"
    finally:
        s.close()

if __name__ == "__main__":
    ip = local_ip()
    print("\nBirthday surprise server is starting!")
    print("On this laptop: http://127.0.0.1:5000")
    print(f"On a phone on the SAME Wi-Fi: http://{ip}:5000")
    print("Keep this terminal window open while the website is being used.\n")
    app.run(host="0.0.0.0", port=5000, debug=False)
