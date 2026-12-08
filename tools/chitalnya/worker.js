const H="0a41a9598b3e8c0029cf14781b747d2525db79fd5290fbb9431e812984ddc703",O="https://ilieraducan.github.io";
async function sha(s){const b=await crypto.subtle.digest("SHA-256",new TextEncoder().encode(s));return [...new Uint8Array(b)].map(x=>x.toString(16).padStart(2,"0")).join("")}
export default{async fetch(q,env){const c={"Access-Control-Allow-Origin":O,"Access-Control-Allow-Methods":"GET,PUT,DELETE,OPTIONS","Access-Control-Allow-Headers":"X-Key,Content-Type","Access-Control-Max-Age":"86400"};
if(q.method==="OPTIONS")return new Response(null,{status:204,headers:c});
const u=new URL(q.url);if(u.pathname==="/ping")return new Response("ok",{headers:c});
const m=u.pathname.match(/^\/kv\/([A-Za-z0-9:_.-]{1,120})$/);if(!m)return new Response("not found",{status:404,headers:c});
if(await sha(q.headers.get("X-Key")||"")!==H)return new Response("forbidden",{status:403,headers:c});
const n=m[1];
if(q.method==="GET"){const v=await env.KV.get(n);return v===null?new Response("",{status:404,headers:c}):new Response(v,{headers:{...c,"Content-Type":"text/plain; charset=utf-8","Cache-Control":"no-store"}})}
if(q.method==="PUT"){const b=await q.text();if(b.length>2e7)return new Response("too big",{status:413,headers:c});await env.KV.put(n,b);return new Response("ok",{headers:c})}
if(q.method==="DELETE"){await env.KV.delete(n);return new Response("ok",{headers:c})}
return new Response("method",{status:405,headers:c})}};
