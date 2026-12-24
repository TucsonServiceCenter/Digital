/* Home page offline copy (Rev 2.53). The home page and the help pages are kept on the tablet so the
   site opens with no internet. Each form keeps its own copy (its own sw.js); the home page installs them all.
   The cache name follows the launcher Rev; tools/stamp.py keeps it in step. */
const C='home-3.16',F=['./','about/','whatsnew/','quickstart/','workflow/','service-call/','lifecycle/','pl/s1.png','pl/s2.png','pl/s3.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.add('./').then(()=>Promise.all(F.slice(1).map(u=>c.add(u).catch(()=>{}))))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('home-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const OFF='<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><title>No internet</title><body style="font:18px/1.4 system-ui,sans-serif;padding:24px;color:#14213d"><h2>This page is not saved on this tablet yet</h2><p>Open the home page once with internet so every form is saved for use with no signal.</p><p><a href="'+self.registration.scope+'" style="display:inline-block;padding:14px 22px;border-radius:10px;background:#1d3b6a;color:#fff;text-decoration:none;font-weight:700">Go to the home page</a></p></body>';
const MISS=(q,u)=>u.pathname.endsWith('/index.html')?caches.match(u.pathname.slice(0,-10)).then(r=>r||(q.mode==='navigate'?new Response(OFF,{headers:{'Content-Type':'text/html; charset=utf-8'}}):Response.error())):(q.mode==='navigate'?new Response(OFF,{headers:{'Content-Type':'text/html; charset=utf-8'}}):Response.error());
/* Rev 3.08: saved copy first. A tap opens the saved page at once, even on Wi-Fi with no internet,
   and the page is refreshed in the background for next time. Update checks (a ?query, or a reload)
   still ask the internet first (and are not saved) but wait at most 5 seconds before using the saved copy. */
const T=5000;
function net(q){return fetch(q).then(r=>{if(r&&r.ok&&r.type==='basic'&&!new URL(q.url).search){const cp=r.clone();return caches.open(C).then(c=>c.put(q,cp)).catch(()=>{}).then(()=>r)}return r})}
function late(p){return new Promise((ok,no)=>{const t=setTimeout(()=>no(new Error('slow')),T);p.then(r=>{clearTimeout(t);ok(r)},x=>{clearTimeout(t);no(x)})})}
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);
 if(q.method!=='GET'||u.origin!==location.origin||u.pathname.endsWith('version.json'))return;
 const saved=()=>caches.match(q,{ignoreSearch:true}).then(r=>r||MISS(q,u));
 if((u.search&&q.mode!=='navigate')||q.cache==='reload'||q.cache==='no-store'||q.cache==='no-cache'){const p=net(q);e.waitUntil(p.catch(()=>{}));e.respondWith(late(p).catch(()=>saved().then(r=>r.type==='error'?p:r)));return}
 e.respondWith(caches.match(q,{ignoreSearch:true}).then(h=>{const p=net(q);if(h){e.waitUntil(p.catch(()=>{}));return h}return p.catch(()=>saved())}))});
