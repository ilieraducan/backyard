// Run in a de.pinterest.com tab (robots.txt page). Set window.PIN = {k, board, link, title, desc, alt} first.
// Draws the 1000x1500 pin on canvas (same design as pin.py), uploads it, creates the pin. Returns "PIN <id>".
(async () => {
const N={
 car:{t:["Car Detailing","Client Intake Form"],c:"#142d5a",a:"#348ce6",f:["Client name","Phone / email","Vehicle make & model","Year / color","Services requested","Add-ons","Notes / condition"]},
 pressure:{t:["Pressure Washing","Client Intake Form"],c:"#124650",a:"#28aab4",f:["Client name","Property address","Surfaces to clean","Approx. square feet","Water access","Gate / pets notes","Preferred date"]},
 dog:{t:["Dog Grooming","Client & Pet Intake"],c:"#502846",a:"#e66e96",f:["Owner name","Phone / email","Pet name & breed","Age / weight","Vaccines up to date","Health / behavior notes","Grooming style"]},
 house:{t:["House Cleaning","Client Intake Form"],c:"#1e462d",a:"#5ab46e",f:["Client name","Home address","Bedrooms / bathrooms","Rooms to focus on","Pets at home","Entry instructions","Frequency"]}};
const P=window.PIN, n=N[P.k], W=1000, H=1500, c=document.createElement('canvas'); c.width=W; c.height=H; const g=c.getContext('2d');
const rr=(x,y,w,h,r)=>{g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath();};
g.fillStyle='#f6f7fa';g.fillRect(0,0,W,H);g.fillStyle=n.c;g.fillRect(0,0,W,470);
g.fillStyle=n.a;rr(60,60,190,60,30);g.fill();g.fillStyle='#fff';g.font='bold 40px Arial';g.textAlign='center';g.textBaseline='middle';g.fillText('FREE',155,91);
g.textAlign='left';g.textBaseline='top';g.font='bold 76px Arial';g.fillText(n.t[0],60,165);g.fillStyle='#e6ecf5';g.font='bold 62px Arial';g.fillText(n.t[1],60,265);
g.fillStyle='#cdd7e6';g.font='34px Arial';g.fillText('Fillable PDF · Type on screen or print',60,370);
const x0=110,y0=540,x1=890,y1=1280;g.fillStyle='#d7dae1';rr(x0+12,y0+14,x1-x0,y1-y0,24);g.fill();g.fillStyle='#fff';rr(x0,y0,x1-x0,y1-y0,24);g.fill();
g.save();rr(x0,y0,x1-x0,y1-y0,24);g.clip();g.fillStyle=n.a;g.fillRect(x0,y0,x1-x0,80);g.restore();
g.fillStyle='#fff';g.font='bold 34px Arial';g.textBaseline='middle';g.fillText('CLIENT INTAKE FORM',x0+30,y0+40);
let y=y0+120;g.textBaseline='top';for(const f of n.f){g.fillStyle='#5a5f6e';g.font='26px Arial';g.fillText(f,x0+40,y);g.fillStyle='#c8cdd7';g.fillRect(x0+40,y+56,x1-x0-80,3);y+=88;}
g.fillStyle=n.c;rr(170,1350,660,100,50);g.fill();g.fillStyle='#fff';g.font='bold 46px Arial';g.textAlign='center';g.textBaseline='middle';g.fillText('Download free  →',500,1400);
const blob=await new Promise(r=>c.toBlob(r,'image/jpeg',0.92));
const csrf=document.cookie.match(/csrftoken=([^;]+)/)[1];
const fd=new FormData();fd.append('img',blob,'pin.jpg');
const u=await (await fetch('/upload-image/',{method:'POST',headers:{'X-Requested-With':'XMLHttpRequest','X-CSRFToken':csrf},body:fd})).json();
if(!u.success) return 'UPLOAD FAILED';
const opt={board_id:P.board,image_url:u.image_url,link:P.link,title:P.title,description:P.desc,alt_text:P.alt,method:'uploaded'};
const r=await (await fetch('/resource/PinResource/create/',{method:'POST',headers:{'X-Requested-With':'XMLHttpRequest','Accept':'application/json','Content-Type':'application/x-www-form-urlencoded; charset=UTF-8','X-CSRFToken':csrf},body:'source_url=%2F&data='+encodeURIComponent(JSON.stringify({options:opt,context:{}}))})).json();
const p=r.resource_response&&r.resource_response.data; return (p&&p.id)?('PIN '+p.id+' board '+(p.board&&p.board.name)):('ERR '+JSON.stringify(r.resource_response&&r.resource_response.error).slice(0,150));
})()
