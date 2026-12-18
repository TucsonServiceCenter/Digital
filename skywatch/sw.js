const C='skywatch-851b4a9b2f',F=['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','fuel-filter-guide.jpg','apple-touch-icon.png','lib/pdf-lib.min.js','lib/pdf.min.js','lib/pdf.worker.min.js','warranty/'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('skywatch-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const MISS=(q,u)=>q.mode==='navigate'?caches.match('index.html').then(r=>r||Response.error()):Response.error();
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
