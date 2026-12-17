/* Home page offline copy (Rev 2.53). The home page and the help pages are kept on the tablet so the
   site opens with no internet. Each form keeps its own copy (its own sw.js); the home page installs them all.
   The cache name follows the launcher Rev; tools/stamp.py keeps it in step. */
const C='home-3.03',F=['./','about/','whatsnew/','quickstart/','workflow/','service-call/','lifecycle/','pl/s1.png','pl/s2.png','pl/s3.png'];
self.addEventListener('install',e=>{e.waitUntil(caches.open(C).then(c=>c.add('./').then(()=>Promise.all(F.slice(1).map(u=>c.add(u).catch(()=>{}))))).then(()=>self.skipWaiting()))});
self.addEventListener('activate',e=>{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==C&&x.startsWith('home-')).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))});
const OFF='<!doctype html><meta name="viewport" content="width=device-width,initial-scale=1"><title>No internet</title><body style="font:18px/1.4 system-ui,sans-serif;padding:24px;color:#14213d"><h2>This page is not saved on this tablet yet</h2><p>Open the home page once with internet so every form is saved for use with no signal.</p><p><a href="'+self.registration.scope+'" style="display:inline-block;padding:14px 22px;border-radius:10px;background:#1d3b6a;color:#fff;text-decoration:none;font-weight:700">Go to the home page</a></p></body>';
self.addEventListener('fetch',e=>{const q=e.request,u=new URL(q.url);
 if(q.method!=='GET'||u.origin!==location.origin||u.search||u.pathname.endsWith('version.json'))return;
 e.respondWith(fetch(q).then(r=>{if(r&&r.ok&&r.type==='basic'){const cp=r.clone();caches.open(C).then(c=>c.put(q,cp))}return r})
  .catch(()=>caches.match(q,{ignoreSearch:true})
   .then(r=>r||(u.pathname.endsWith('/index.html')?caches.match(u.pathname.slice(0,-10)):undefined))
   .then(r=>r||(q.mode==='navigate'?new Response(OFF,{headers:{'Content-Type':'text/html; charset=utf-8'}}):Response.error()))))});
