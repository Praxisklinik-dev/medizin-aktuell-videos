// Titelbild 1200x675 im Stil v4 erzeugen.
// Aufruf: node render_v3/titelbild.js daten.json ausgabe.png
// daten.json: {"photo":"/pfad/foto.jpg","series":"Mythos-Check","title":"Braucht man im Winter <em>Sonnencreme</em>?","sub":"Was Studien sagen","credit":"Name, CC0"}
// Danach z. B.: python3 -c "from PIL import Image;Image.open('ausgabe.png').save('ausgabe.webp',quality=86)"
const {chromium}=require('playwright');const fs=require('fs');const path=require('path');
(async()=>{const [,,dj,out]=process.argv;const d=JSON.parse(fs.readFileSync(dj,'utf8'));
if(d.photo&&!/^(file|https?):/.test(d.photo))d.photo='file://'+path.resolve(d.photo);
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1200,height:675}});
await p.goto('file://'+path.join(__dirname,'titelbild.html'));await p.evaluate(x=>set(x),d);await p.waitForTimeout(500);
await p.screenshot({path:out});await b.close();})();
