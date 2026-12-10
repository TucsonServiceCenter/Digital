#!/usr/bin/env python3
"""Site PIN screen: copy the same lock block into every page of the site.

The block sits between <!--TSC-PIN--> and <!--/TSC-PIN--> just before </head>.
It is a simple front-door lock for casual visitors, not real security.

  python3 tools/pin_lock.py               add or refresh the block in every page
  python3 tools/pin_lock.py --pin 1234    same, with a new PIN (4 digits)
  python3 tools/pin_lock.py --check       exit 1 if any page is missing the block or has an old copy

Rules built into the block:
  - the PIN is stored only as a SHA-256 hash
  - once unlocked, the tablet stays unlocked until local midnight (shared by every page)
  - 5 wrong tries lock the tablet out for 5 minutes
"""
import glob, hashlib, os, re, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALT = 'TSC-site|'
START, END = '<!--TSC-PIN-->', '<!--/TSC-PIN-->'
MAX_TRIES, LOCK_MIN = 5, 5

def pages():
    out = []
    for p in glob.glob(os.path.join(root, '**', '*.html'), recursive=True):
        rel = os.path.relpath(p, root)
        if rel.startswith('.git') or rel.startswith('tools'): continue
        out.append(p)
    return sorted(out)

def current_hash():
    for p in pages():
        m = re.search(r"var PH='([0-9a-f]{64})'", open(p, encoding='utf-8').read())
        if m: return m.group(1)
    return None

BLOCK = r"""<!--TSC-PIN--><meta name="robots" content="noindex,nofollow"><style>html.tscl,html.tscl body{overflow:hidden!important}html.tscl body{visibility:hidden!important}#tscLock{visibility:visible!important;position:fixed;inset:0;z-index:2147483647;display:flex;align-items:center;justify-content:center;padding:16px;background:#1d3b6a;font:16px/1.4 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,system-ui,Arial,sans-serif;color:#14213d;-webkit-tap-highlight-color:transparent}#tscLock *{box-sizing:border-box}#tscLock .tc{background:#fff;border-radius:18px;box-shadow:0 14px 40px rgba(0,0,0,.3);padding:24px 22px 20px;width:100%;max-width:360px;text-align:center}#tscLock .tt{font-size:13px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:#5a6478;margin:0}#tscLock .th{font-size:24px;font-weight:800;margin:4px 0 14px;color:#1d3b6a}#tscLock .td{display:flex;justify-content:center;gap:16px;margin:0 0 10px}#tscLock .td i{width:18px;height:18px;border-radius:50%;border:2px solid #1d3b6a;display:block}#tscLock .td i.f{background:#1d3b6a}#tscLock .tm{min-height:46px;margin:0 0 10px;padding:6px 10px;border-radius:10px;font-size:15px;font-weight:600;display:flex;align-items:center;justify-content:center}#tscLock .tm.w{background:#ffe9d2;color:#8a3300;border:2px solid #d1500d}#tscLock .tk{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}#tscLock .tk button{all:unset;box-sizing:border-box;height:68px;border-radius:14px;background:#e6eefb;color:#14213d;font-size:28px;font-weight:700;text-align:center;line-height:68px;cursor:pointer;user-select:none;-webkit-user-select:none}#tscLock .tk button:active{background:#c9d9f3}#tscLock .tk button.s{font-size:17px;background:#f4f6fa}#tscLock .tk button[disabled]{opacity:.35;cursor:default}#tscLock .tf{margin:14px 0 0;font-size:12px;color:#5a6478}@media print{#tscLock{display:none}}</style><script>(function(){var PH='__HASH__',PL=4,MAX=__MAX__,LOCKMS=__LOCKMS__,KEY='tscSitePin.v1',mem={};
function sha(s){s=unescape(encodeURIComponent(s));var K=[],H=[],i,j,p=2,n=0;function fr(x){return(x-Math.floor(x))*4294967296|0}while(n<64){for(j=2;j*j<=p;j++)if(p%j===0)break;if(j*j>p){if(n<8)H[n]=fr(Math.pow(p,1/2));K[n++]=fr(Math.pow(p,1/3))}p++}var l=s.length,w=[];s+='\x80';while(s.length%64-56)s+='\x00';for(i=0;i<s.length;i++)w[i>>2]|=s.charCodeAt(i)<<(3-(i&3))*8;w[w.length]=(l*8/4294967296)|0;w[w.length]=l*8|0;function r(x,c){return x>>>c|x<<(32-c)}for(j=0;j<w.length;j+=16){var W=w.slice(j,j+16),a=H.slice(0);for(i=0;i<64;i++){if(i>15){var x=W[i-15],y=W[i-2];W[i]=(W[i-16]+(r(x,7)^r(x,18)^x>>>3)+W[i-7]+(r(y,17)^r(y,19)^y>>>10))|0}var e=a[4],t1=(a[7]+(r(e,6)^r(e,11)^r(e,25))+((e&a[5])^(~e&a[6]))+K[i]+W[i])|0,A=a[0],t2=((r(A,2)^r(A,13)^r(A,22))+((A&a[1])^(A&a[2])^(a[1]&a[2])))|0;a=[(t1+t2)|0].concat(a);a[4]=(a[4]+t1)|0;a.pop()}for(i=0;i<8;i++)H[i]=(H[i]+a[i])|0}var o='';for(i=0;i<8;i++)o+=('00000000'+(H[i]>>>0).toString(16)).slice(-8);return o}
function day(){var d=new Date();return d.getFullYear()+'-'+(d.getMonth()+1)+'-'+d.getDate()}
function get(){try{return JSON.parse(localStorage.getItem(KEY))||{}}catch(e){return mem}}
function put(o){mem=o;try{localStorage.setItem(KEY,JSON.stringify(o))}catch(e){}}
function open_(){return get().day===day()}
var de=document.documentElement,box,dots,msg,keys,entry='',tick;
if(!open_())de.classList.add('tscl');
function fmt(ms){var s=Math.ceil(ms/1000);return Math.floor(s/60)+':'+('0'+s%60).slice(-2)}
function paint(){if(!box)return;var st=get(),left=(st.until||0)-Date.now();for(var i=0;i<PL;i++)dots.children[i].className=i<entry.length?'f':'';var off=left>0;for(var k=0;k<keys.length;k++)keys[k].disabled=off;clearTimeout(tick);if(off){msg.className='tm w';msg.textContent='Too many wrong tries. Try again in '+fmt(left)+'.';tick=setTimeout(paint,500)}else if(st.until){st.until=0;st.fails=0;put(st);msg.className='tm';msg.textContent=''}}
function build(){if(box||!document.body)return;box=document.createElement('div');box.id='tscLock';box.setAttribute('role','dialog');box.setAttribute('aria-modal','true');box.setAttribute('aria-label','Enter site PIN');box.innerHTML='<div class="tc"><p class="tt">Tucson Service Center</p><p class="th">Enter site PIN</p><div class="td">'+new Array(PL+1).join('<i></i>')+'</div><div class="tm" aria-live="polite"></div><div class="tk"></div><p class="tf">Ask your lead for the PIN. Stays unlocked until midnight.</p></div>';dots=box.querySelector('.td');msg=box.querySelector('.tm');var pad=box.querySelector('.tk'),labels=['1','2','3','4','5','6','7','8','9','Clear','0','Back'];labels.forEach(function(t){var b=document.createElement('button');b.type='button';b.textContent=t;if(t.length>1)b.className='s';b.addEventListener('click',function(){press(t)});pad.appendChild(b)});keys=pad.querySelectorAll('button');document.body.appendChild(box);paint()}
function press(t){var st=get();if((st.until||0)>Date.now())return;if(t==='Clear')entry='';else if(t==='Back')entry=entry.slice(0,-1);else if(entry.length<PL)entry+=t;paint();if(entry.length===PL)setTimeout(check,120)}
function check(){var st=get(),ok=sha('__SALT__'+entry)===PH;entry='';if(ok){put({day:day()});unlock();return}st.fails=(st.fails||0)+1;if(st.fails>=MAX){st.until=Date.now()+LOCKMS;st.fails=0;put(st);paint();return}put(st);paint();msg.className='tm w';var n=MAX-st.fails;msg.textContent='That PIN is not correct. '+n+(n===1?' try':' tries')+' left.'}
function unlock(){de.classList.remove('tscl');clearTimeout(tick);if(box){box.parentNode&&box.parentNode.removeChild(box);box=null}}
function relock(){if(open_())return;entry='';de.classList.add('tscl');if(document.body)build()}
document.addEventListener('keydown',function(e){if(!box)return;if(/^[0-9]$/.test(e.key))press(e.key);else if(e.key==='Backspace')press('Back');else if(e.key==='Escape')press('Clear');else return;e.preventDefault();e.stopPropagation()},true);
if(!open_()){if(document.body)build();else document.addEventListener('DOMContentLoaded',build)}
window.addEventListener('storage',function(e){if(e.key!==KEY)return;if(open_())unlock();else paint()});
document.addEventListener('visibilitychange',function(){if(!document.hidden)relock()});
setInterval(relock,60000);window.addEventListener('focus',relock);
})();</script><!--/TSC-PIN-->"""

def block(h):
    return (BLOCK.replace('__HASH__', h).replace('__SALT__', SALT)
            .replace('__MAX__', str(MAX_TRIES)).replace('__LOCKMS__', str(LOCK_MIN * 60000)))

def main():
    args = sys.argv[1:]
    check = '--check' in args
    h = current_hash()
    if '--pin' in args:
        pin = args[args.index('--pin') + 1]
        if not re.fullmatch(r'\d{4}', pin): sys.exit('PIN must be 4 digits')
        h = hashlib.sha256((SALT + pin).encode()).hexdigest()
    if not h: sys.exit('No PIN set yet: run with --pin 1234')
    want = block(h)
    bad = 0
    for p in pages():
        s = open(p, encoding='utf-8').read(); rel = os.path.relpath(p, root)
        a, b = s.find(START), s.find(END)
        if a >= 0 and b > a:
            new = s[:a] + want + s[b + len(END):]
        else:
            i = s.find('</head>')
            if i < 0: print(f'{rel}: no </head>, skipped'); bad += 1; continue
            new = s[:i] + want + s[i:]
        if new != s:
            bad += 1
            if check: print(f'{rel}: PIN block missing or out of date')
            else: open(p, 'w', encoding='utf-8').write(new); print(f'{rel}: PIN block written')
    if check:
        print('pin lock OK' if not bad else 'pin lock mismatches found'); sys.exit(1 if bad else 0)

main()
