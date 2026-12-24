const D=@@D,I=@@I,$=i=>document.getElementById(i),B=document.body,calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
const small=()=>innerWidth<=900,by=Object.fromEntries(D.map(d=>[d.id,d]));
let store={};try{store=JSON.parse(localStorage.nevermere||'{}')}catch(e){}
const seen=new Set(store.seen||[]),lit=new Set(store.lit||[]);let last_=store.last||'';
const trips=new Set(store.trips||[]),went=new Set(store.went||[]);// voyages kept, and suburbs looked at
const rd=Object.assign({at:0,pos:{},done:[],night:false,bare:false},store.rd);// the journal: the day you are on, how far into each one, the ones you finished
function keep(){try{localStorage.nevermere=JSON.stringify({seen:[...seen],lit:[...lit],last:last_,rd,trips:[...trips],went:[...went]})}catch(e){}}
let cur=null,pic=null,px=0,py=0,tx=0,ty=0,busy=false;
const el=(t,c,h)=>{const e=document.createElement(t);if(c)e.className=c;if(h!=null)e.textContent=h;return e};
// the strand of lamps along the bottom, one for each place, in the order of walk.json
[...new Set(D.map(d=>d.s))].forEach(s=>{const g=el('div');g.dataset.s=s;const n=D.filter(d=>d.s==s).length;g.style.setProperty('--n',n);if(n<3)g.classList.add('off');const h=el('a','sb',s);h.href='#'+D.find(d=>d.s==s).id;g.append(h);D.filter(d=>d.s==s).forEach(d=>{const a=el('a');a.href='#'+d.id;a.dataset.id=d.id;a.setAttribute('aria-label',d.n);a.append(el('i','',d.n));g.append(a)});$('strand').append(g)});
$('strand').append(el('span','count'));
const FH=()=>$('pics').clientHeight;
// how tall and wide the text gets in this place, whichever lamp is open
function gauge(){const c=document.querySelector('.say').cloneNode(true);c.removeAttribute('aria-live');c.style.visibility='hidden';c.querySelectorAll('[id]').forEach(e=>e.removeAttribute('id'));$('walk').append(c);const[n,l,x,y,w]=c.children;y.textContent='Clay’s journal';n.textContent=cur.n;let h=0,r=0;[cur,...cur.lamps].forEach(s=>{l.textContent=s.l||'';x.textContent='“'+s.t+'”';w.hidden=!s.who;w.textContent='Meet '+s.who;h=Math.max(h,c.offsetHeight);[n,x].forEach(e=>{const g=document.createRange();g.selectNodeContents(e);r=Math.max(r,g.getBoundingClientRect().right)})});c.remove();return[h,r]}
function size(){if(!pic||!$('walk').classList.contains('on'))return;const W=innerWidth,sm=small(),[th,tr]=gauge();
 if(sm){B.style.setProperty('--wh',$('ways').offsetHeight+'px');B.style.setProperty('--sh',Math.max(innerHeight*.36,th+$('ways').offsetHeight+72)+'px')}
 const H=FH(),h=Math.max(H,W/pic.ar)*(sm?1:1.07);pic.w=h*pic.ar;pic.h=h;[pic,pic.mk].forEach(e=>{e.style.width=pic.w+'px';e.style.height=h+'px'});
 // set each mark on its spot, or on the nearest clear one if the words are in the way
 const ox=(pic.w-W)/2,oy=pic.oy=cur.top?0:(h-H)/2,bot=H-78,taken=[[0,0,W,66],[0,bot,W,H],[0,H-88-th-6,tr+14,H]];
 pic.mk.querySelectorAll('.lamp,.way').forEach(b=>{const lamp=b.classList.contains('lamp'),x0=b.d.x/100*pic.w,y0=b.d.y/100*h;let x=x0-ox,y=y0-oy;
  if(!sm&&!b.classList.contains('red')){const a=lamp?17:b.offsetWidth/2+4,c=lamp?17:b.offsetHeight/2+4,free=(x,y)=>x>a+10&&x<W-a-10&&y>c&&y<bot-c&&!taken.some(t=>x+a>t[0]&&x-a<t[2]&&y+c>t[1]&&y-c<t[3]);
   find:for(let r=0;r<700;r+=7)for(let k=0;k<(r?24:1);k++){const u=x+r*Math.cos(k*Math.PI/12),v=y+r*Math.sin(k*Math.PI/12);if(free(u,v)){x=u;y=v;break find}}taken.push([x-a,y-c,x+a,y+c]);b.r=Math.hypot(x+ox-x0,y+oy-y0)}
  b.style.left=x+ox+'px';b.style.top=y+oy+'px';
  if(lamp){b.classList.toggle('low',y<130);const s=b.firstChild,w=s.offsetWidth/2+10;s.style.marginLeft=Math.max(0,w-x)-Math.max(0,x+w-W)+'px'}});place()}
function place(){if(!pic)return;const H=FH(),x=(pic.w-innerWidth)/2*(1+px),y=Math.max(0,Math.min(pic.h-H,pic.oy+py*(pic.h-H)/2));pic.style.transform=pic.mk.style.transform=`translate(${-innerWidth/2-x}px,${-H/2-y}px)`}
addEventListener('resize',size);
(function ease(){if(Math.abs(tx-px)+Math.abs(ty-py)>.0008){const k=calm?1:.07;px+=(tx-px)*k;py+=(ty-py)*k;place()}requestAnimationFrame(ease)})();
const clamp=v=>Math.max(-1,Math.min(1,v));let drag=null;
$('walk').addEventListener('pointerdown',e=>{drag={x:e.clientX,y:e.clientY,tx,ty}});addEventListener('pointerup',()=>drag=null);addEventListener('pointercancel',()=>drag=null);
$('walk').addEventListener('pointermove',e=>{if(!pic)return;if(small()||e.pointerType=='touch'){if(drag){const mx=(pic.w-innerWidth)/2||1;tx=px=clamp(drag.tx-(e.clientX-drag.x)/mx);place()}}else{tx=clamp((e.clientX/innerWidth*2-1)*1.05);ty=clamp((e.clientY/innerHeight*2-1)*1.05)}});
function look(x){const mx=(pic.w-innerWidth)/2;return mx>1?clamp((x/100-.5)*pic.w/mx):0}
function glow(){const n=cur.lamps.length,k=cur.lamps.filter((_,i)=>lit.has(cur.id+i)).length;pic.style.setProperty('--lit',n?.9+.26*k/n:1);let a=0,b=0;D.forEach(d=>d.lamps.forEach((_,i)=>{a++;if(lit.has(d.id+i))b++}));document.querySelector('.count').textContent=b?b+' of '+a+' lamps lit':''}
function say(l){$('l').textContent=l?l.l:'';const s=l||cur;$('t').textContent=s.q?'“'+s.t+'”':s.t;$('by').textContent=s.q?'Clay’s journal':'';cite($('by'),s.at&&s.at.join('/'));const w=$('who');w.hidden=!(l&&l.who);if(l&&l.who){w.textContent='Meet '+l.who;w.href='#people/'+l.who.toLowerCase().replace(/ /g,'-')}if(pic)pic.mk.querySelectorAll('.lamp').forEach((b,i)=>b.classList.toggle('now',!!l&&cur.lamps[i]===l))}
// the ribbon keeps your place: in the journal once you have opened it, on the walk until then
let look_=null;// set while you are looking something up on an earlier page
function mark(){const d=by[last_],m=$('mark'),on=$('read').classList.contains('on');const n=look_?look_[0]:rd.at;
 m.textContent=look_?'Back to December '+n:n?(on?'You are on':'Back to')+' December '+n:d?'You were at '+d.n.replace(/^The /,'the '):'Not started yet';m.href='#'+(n?'book/'+n:d?last_:'book/1')}
// a line of Clay's leads to its page once you have read that far
const been=a=>{const[d,p]=a.split('/').map(Number);return rd.pos[d]>=p||rd.done.includes(d)};
function cite(e,a){e.classList.toggle('far',!!a&&been(a));if(a&&been(a)){const k=document.createElement('a');k.href='#book/'+a;k.textContent=e.textContent+', December '+a.split('/')[0];e.replaceChildren(k)}else e.textContent=e.textContent.split(',')[0]}
function cites(){document.querySelectorAll('.by[data-at]').forEach(e=>cite(e,e.dataset.at))}
async function enter(id){const d=by[id];if(cur===d&&pic)return;const old=pic;cur=d;const p=el('div','pic');p.style.setProperty('--g',d.g);const z=el('div','z'),im=new Image;im.alt='';im.draggable=false;im.src=innerWidth*devicePixelRatio>1000&&I[d.img][1]||I[d.img][0];z.append(im);p.append(z);const mk=el('div','mk');p.mk=mk;
 try{await im.decode()}catch(e){}if(cur!==d)return;
 p.ar=im.naturalWidth/im.naturalHeight;
 d.lamps.forEach((l,i)=>{const b=el('button','lamp'+(lit.has(id+i)?' lit':''));b.d=l;if(l.red)b.classList.add('red');b.setAttribute('aria-label',l.l);b.append(el('span','',l.l));b.onclick=()=>{lit.add(id+i);keep();b.classList.add('lit');say(l);glow();if(small())tx=look(l.x)};mk.append(b)});
 $('ways').textContent='';d.exits.forEach(x=>{const go=()=>leave(x,z);const b=el('button','way',x.l);b.d=x;b.onclick=go;mk.append(b);const m=el('button','',x.l);m.onclick=go;$('ways').append(m)});
 $('pics').append(p);$('marks').append(mk);pic=p;size();px=tx=small()?look(d.fx):0;py=ty=0;place();void p.offsetWidth;p.classList.add('on');mk.classList.add('on');
 if(old){old.classList.remove('on');old.mk.remove();setTimeout(()=>old.remove(),1000)}
 $('n').textContent=d.n;say(null);glow();seen.add(id);last_=id;keep();mark();
 document.querySelectorAll('.strand a[data-id]').forEach(a=>{a.classList.toggle('seen',seen.has(a.dataset.id));a.classList.toggle('here',a.dataset.id==id)});sound();busy=false}
function leave(x,z){if(busy)return;busy=true;const to=x.to[0]=='#'?x.to:'#'+x.to;z.style.transformOrigin=x.x+'% '+x.y+'%';if(!calm)pic.classList.add('go');pic.mk.classList.remove('on');const o=pic;setTimeout(()=>{location.hash=to;busy=false;if(x.to[0]=='#')setTimeout(()=>{o.classList.remove('go');o.mk.classList.add('on')},700)},calm?0:620)}
// home: pinned sections step through their pictures and words as you scroll
const H=$('home'),pins=[...H.querySelectorAll('.pin')],secs=[...H.querySelectorAll('section')];let tick=0,cold=false;
document.querySelectorAll('img[data-i]:not([src])').forEach(m=>{m.decoding='async';m.src=I[m.dataset.i][0]});
function scrolled(){tick=0;const vh=H.clientHeight,top=H.scrollTop;
 pins.forEach(s=>{const n=+s.dataset.steps,run=s.offsetHeight-vh,p=clamp01((top-s.offsetTop)/run);if(top+vh<s.offsetTop||top>s.offsetTop+s.offsetHeight)return;const k=Math.min(n-1,Math.floor(p*n));
  s.style.setProperty('--p',p.toFixed(3));
  if(s.classList.contains('count')){const m=n-2,L=s.querySelectorAll('.lamps i'),T=s.querySelectorAll('.cap>p');L.forEach((l,i)=>l.classList.toggle('out',i<k));T.forEach((t,i)=>t.classList.toggle('on',i==k-1));s.querySelector('.fin').classList.toggle('on',k>m);s.querySelector('.lamps').classList.toggle('dark',k>m)}
  else['.st','.now','[data-step]'].forEach(q=>s.querySelectorAll(q).forEach((e,i)=>{e.classList.toggle('on',i==k);if(e.dataset.step)e.setAttribute('aria-pressed',i==k)}))});
 const at=secs.filter(s=>s.offsetTop<=top+44).pop()||secs[0];if(B.classList.contains('onhome'))B.dataset.tone=at.dataset.tone;
 navbg('');const c=H.querySelector('.clay');cold=c&&top>c.offsetTop-vh*.25}
const clamp01=v=>Math.max(0,Math.min(1,v));
// the nav steps aside going down and comes back going up
let held=0;// a jump down the page is not a scroll: the nav stays
function hush(v){let was=0;v.addEventListener('scroll',()=>{const y=v.scrollTop;if(Math.abs(y-was)<6)return;const stay=Date.now()<held||y<was;B.classList.toggle('up',!stay&&y>90);B.classList.toggle('back_',stay&&y>90);was=y},{passive:true})}hush(H);hush($('suburbs'));hush($('voyages'));hush($('members'));
H.addEventListener('scroll',()=>{if(!tick)tick=requestAnimationFrame(scrolled)},{passive:true});addEventListener('resize',scrolled);
H.querySelectorAll('[data-step]').forEach(b=>b.onclick=()=>{const s=b.closest('.pin'),n=+s.dataset.steps;H.scrollTo({top:s.offsetTop+(+b.dataset.step+.5)/n*(s.offsetHeight-H.clientHeight),behavior:calm?'auto':'smooth'})});
// the suburbs: the page takes the color of whichever one you are on
function navbg(c){c?B.style.setProperty('--navbg',c):B.style.removeProperty('--navbg')}
function tint(box,a){const[p,w,s,t]=a.dataset.c.split(' ');box.style.setProperty('--bg',p);box.style.setProperty('--words',w);box.style.setProperty('--small',s);box.dataset.tone=t;return[p,w,t]}
const sb=H.querySelector('.subs'),subs=sb?[...sb.querySelectorAll('.list a')]:[];
function pick(j){subs.forEach((b,i)=>i==j?b.setAttribute('aria-current','true'):b.removeAttribute('aria-current'));if(small()){tint(sb,subs[0])}else tint(sb,subs[j]);['.st','.about'].forEach(q=>sb.querySelectorAll(q).forEach((e,i)=>e.classList.toggle('on',i==j)));if(tick===0)scrolled()}
subs.forEach((a,i)=>['pointerenter','focus'].forEach(e=>a.addEventListener(e,()=>pick(i))));if(sb)pick(0);
document.querySelectorAll('.sub').forEach(s=>{const b=[...s.querySelectorAll('.views button')],p=s.querySelectorAll('.st');b.forEach((x,i)=>x.onclick=()=>{b.forEach((y,k)=>y.setAttribute('aria-pressed',k==i));p.forEach((y,k)=>y.classList.toggle('on',k==i))})});
// routes
const views=['home','walk','voyages','visit','suburbs','people','book','read','members'];let homeAt=0,allAt=0;
function route(){const h=decodeURIComponent(location.hash.slice(1)),[a,b]=h.split('/');const v=a=='book'&&$('d'+b)?'read':['voyages','visit','suburbs','people','book','members'].includes(a)?a:by[a]?'walk':'home';
 if($('home').classList.contains('on')&&v!='home')homeAt=H.scrollTop;if($('voyages').classList.contains('all'))allAt=$('voyages').scrollTop;
 views.forEach(x=>$(x).classList.toggle('on',x==v));B.classList.toggle('onbook',v=='book');B.classList.toggle('onread',v=='read');B.classList.toggle('onhome',v=='home');B.classList.toggle('onsubs',v=='suburbs');B.classList.toggle('onwalk',v=='walk');B.classList.toggle('onvisit',v=='visit');B.classList.toggle('onmembers',v=='members');B.dataset.tone=v=='book'||v=='visit'?'day':v=='walk'||v=='read'?'pic':'night';if(v!='suburbs')navbg('');B.classList.remove('up','back_');
 document.querySelectorAll('.nav [data-n]').forEach(n=>n.dataset.n==(v=='read'?'book':v)?n.setAttribute('aria-current','true'):n.removeAttribute('aria-current'));
 let t='';if(v=='walk')t=by[a].n;if(v=='people')t='The people';if(v=='book')t='Stone of Melancholia';if(v=='voyages')t=voyage(b);if(v=='visit'){t='Before you come';guide(b)}if(v=='members'){t='Members';kept()}$('members').scrollTop=0;$('voyages').classList.toggle('all',v=='voyages'&&!$('v-'+b));if(small())$('home').parentNode.querySelectorAll('.v-links a[aria-current]').forEach(a=>a.parentNode.scrollLeft=a.offsetLeft-20);
 if(v!='read')look_=null;if(v=='walk')enter(a);else if(v!='read')sound(true);cites();
 if(v=='home'){H.scrollTop=homeAt;scrolled()}
 if(v=='suburbs'){const S=[...document.querySelectorAll('.sub')],s=S.find(s=>s.id=='s-'+b)||S[0];S.forEach(x=>x.classList.toggle('on',x==s));document.querySelectorAll('#suburbs .list a').forEach(l=>{if(l.hash=='#suburbs/'+s.id.slice(2)){l.setAttribute('aria-current','true');const[p,w,t]=tint($('suburbs'),l);B.dataset.tone=t;B.style.setProperty('--navink',w);navbg(p);if(small())l.parentNode.scrollLeft=l.offsetLeft-20}else l.removeAttribute('aria-current')});$('suburbs').scrollTop=0;t=s.getAttribute('aria-label');went.add(s.id.slice(2));keep()}
 if(v=='people')open_(Math.max(0,A.findIndex(p=>p.id=='p-'+b)));if(v=='book'){$('book').scrollTop=0;front()}if(v=='read'){open_day(+b,h.split('/')[2]);t='December '+b}mark();
 document.title=(t?t+', ':'')+'Nevermere'}
document.querySelector('.nav .home').onclick=()=>{homeAt=0;if(H.classList.contains('on'))H.scrollTo({top:0,behavior:calm?'auto':'smooth'})};
addEventListener('hashchange',route);
addEventListener('keydown',e=>{if(e.key=='Escape'&&cur)say(null);if($('people').classList.contains('on')){if(e.key=='ArrowRight')open_(k+1);if(e.key=='ArrowLeft')open_(k-1)}});
// people
const A=[...document.querySelectorAll('.p')];let k=0;function open_(n){k=(n+A.length)%A.length;A.forEach((a,j)=>{a.classList.toggle('on',j==k);a.firstChild.setAttribute('aria-expanded',j==k)})}
A.forEach((a,j)=>a.firstChild.onclick=()=>open_(j));
// snow
const cv=$('fall'),cx=cv.getContext('2d'),fl=Array.from({length:110},()=>({x:Math.random(),y:Math.random(),r:.6+Math.random()*1.9,v:.02+Math.random()*.045,s:Math.random()*6}));let sa=0,last=0;
if(!calm)requestAnimationFrame(function fall(t){const dt=Math.min(.05,(t-last)/1000);last=t;const W=innerWidth,H=innerHeight;if(cv.width!=W||cv.height!=H){cv.width=W;cv.height=H}const wk=$('walk').classList.contains('on'),hm=B.classList.contains('onhome');sa+=(((wk&&cur&&cur.snow)||(hm&&cold)?1:0)-sa)*.03;cx.clearRect(0,0,W,H);if(sa>.02&&(wk||hm)){cx.fillStyle='#eef0f4';fl.forEach(f=>{f.y+=f.v*dt*f.r;f.x+=Math.sin(t/2600+f.s)*.00022;if(f.y>1){f.y=0;f.x=Math.random()}cx.globalAlpha=sa*.34*f.r;cx.beginPath();cx.arc((f.x-(wk?tx:0)*.012*f.r)*W,f.y*H,f.r,0,7);cx.fill()})}requestAnimationFrame(fall)});
// sound: made in the browser from filtered noise, no recordings
let ac=null,bus={},on=false;const MIX={water:{water:.5,wind:.12},wind:{wind:.5},fire:{fire:.8,water:.18},under:{under:.7},fall:{fall:.5,wind:.1}};
function noise(ctx,sec,fn){const b=ctx.createBuffer(1,ctx.sampleRate*sec,ctx.sampleRate),c=b.getChannelData(0);fn(c,ctx.sampleRate);const n=c.length,m=ctx.sampleRate*.5|0;for(let i=0;i<m;i++){const w=i/m;c[i]=c[i]*w+c[n-m+i]*(1-w)}const s=ctx.createBufferSource();s.buffer=b;s.loop=true;s.loopEnd=sec-.5;s.start();return s}
function build(ctx,dest){const out={},brown=c=>{let l=0;for(let i=0;i<c.length;i++){l=(l+.02*(Math.random()*2-1))/1.02;c[i]=l*3.2}},pink=c=>{for(let i=0;i<c.length;i++)c[i]=(Math.random()*2-1)*.35};
 const crack=(c,r)=>{let l=0;for(let i=0;i<c.length;i++){l=(l+.02*(Math.random()*2-1))/1.02;c[i]=l*.9}for(let j=0;j<c.length/r*7;j++){const p=Math.random()*c.length|0,a=.08+Math.random()**4*.6,d=r*(.001+Math.random()*.005);for(let i=0;i<d*5&&p+i<c.length;i++)c[p+i]+=(Math.random()*2-1)*a*Math.exp(-i/d)}};
 const mk=(n,fn,type,f,q,lf,dep)=>{const s=noise(ctx,9,fn),fi=ctx.createBiquadFilter(),g=ctx.createGain();fi.type=type;fi.frequency.value=f;fi.Q.value=q;g.gain.value=0;if(lf){const o=ctx.createOscillator(),d=ctx.createGain();o.frequency.value=lf;d.gain.value=dep;o.connect(d);d.connect(fi.frequency);o.start()}s.connect(fi);fi.connect(g);g.connect(dest);out[n]=g};
 mk('water',brown,'bandpass',420,.7,.17,190);mk('wind',brown,'bandpass',300,1.6,.07,170);mk('fire',crack,'highpass',140,.4);mk('under',brown,'lowpass',170,.8,.09,50);mk('fall',pink,'lowpass',1500,.3,.11,200);return out}
let here='';function sound(quiet){if(!ac)return;const m=on&&!quiet?MIX[$('read').classList.contains('on')?here:cur?cur.snd:'']||{}:{};for(const n in bus)bus[n].gain.setTargetAtTime(m[n]||0,ac.currentTime,.7)}
$('snd').onclick=$('hear').onclick=()=>{if(!ac){ac=new(window.AudioContext||webkitAudioContext);bus=build(ac,ac.destination)}ac.resume();on=!on;['snd','hear'].forEach(i=>{$(i).textContent=on?'Turn the sound off':'Turn the sound on';$(i).setAttribute('aria-pressed',on)});sound()};
// a row of buttons that changes a picture and its words
document.querySelectorAll('.v-swap').forEach(s=>{const b=[...s.querySelectorAll('.v-tabs button')];b.forEach((x,i)=>x.onclick=()=>{b.forEach((y,k)=>y.setAttribute('aria-pressed',k==i));['.st','.v-t'].forEach(q=>s.querySelectorAll(q).forEach((y,k)=>y.classList.toggle('on',k==i)))})});
// voyages: a stop lights its lamp once you have been there on this site
const V=$('voyages'),G=$('visit');
function lamps(){document.querySelectorAll('.v-lamp').forEach(l=>{const[a,b]=l.dataset.stop.split('/');l.classList.toggle('lit',a=='suburbs'?went.has(b):seen.has(a))});
 V.querySelectorAll('.v-keep').forEach(b=>{const on=trips.has(b.dataset.trip);b.setAttribute('aria-pressed',on);b.textContent=on?'Kept':'Keep this voyage'});V.querySelectorAll('.v-band em').forEach(e=>e.hidden=!trips.has(e.closest('a').dataset.trip))}
function voyage(b){const o=$('v-'+b);V.querySelector('.v-all').classList.toggle('on',!o);V.querySelectorAll('.v-one').forEach(x=>x.classList.toggle('on',x==o));lamps();V.scrollTop=o?0:allAt;if(o)B.dataset.tone='pic';return o?o.getAttribute('aria-label'):'Voyages'}
V.querySelectorAll('.v-keep').forEach(b=>b.onclick=()=>{const t=b.dataset.trip;trips.has(t)?trips.delete(t):trips.add(t);keep();lamps()});
// before you come: the list at the side follows the page
const parts=[...G.querySelectorAll('section')];
function guide(b){const o=$('g-'+b);G.scrollTo({top:o?o.offsetTop-(small()?150:110):0,behavior:'auto'});follow()}
function follow(){const y=G.scrollTop,end=y+G.clientHeight>G.scrollHeight-4,at=end?parts[parts.length-1]:parts.filter(s=>s.offsetTop<=y+G.clientHeight*.3).pop();G.querySelectorAll('.v-index a').forEach((a,i)=>{const on=parts[i]==at;if(on==(a.getAttribute('aria-current')=='true'))return;on?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current');if(on&&small())a.parentNode.scrollLeft=a.offsetLeft-20})}
G.addEventListener('scroll',follow,{passive:true});
// what this browser remembers
let sure=0;function kept(){const L=$('m-list'),row=(t,...a)=>{const d=el('div'),q=el('dd');d.append(el('dt','',t),q);a.forEach(([h,s])=>{const k=el('a','',s);k.href='#'+h;q.append(k)});L.append(d)};L.textContent='';sure=0;$('m-forget').textContent='Forget everything on this device';
 const v=[...V.querySelectorAll('.v-one')].filter(o=>trips.has(o.id.slice(2)));row('Voyages',...(v.length?v.map(o=>[ 'voyages/'+o.id.slice(2),o.getAttribute('aria-label')]):[['voyages','Choose one to keep']]));
 const n=D.filter(d=>seen.has(d.id)).length;row('The walk',by[last_]?[last_,by[last_].n+', '+n+' of '+D.length+' places so far']:['step','Start at the Step']);
 row('The journal',rd.at?['book/'+rd.at,'December '+rd.at]:['book/1','Read the first night']);$('m-forget').hidden=!(v.length||n||rd.at||went.size)}
$('m-forget').onclick=()=>{if(!sure){sure=1;$('m-forget').textContent='Press again to forget all of it';return}keep=()=>{};try{localStorage.removeItem('nevermere')}catch(e){}location.reload()};
// the journal
const R=$('read'),days=[...R.querySelectorAll('.j-day')];let day=null,paras=[],rt=0;
const wide=()=>innerWidth>=1180,topOf=e=>e.getBoundingClientRect().top-R.getBoundingClientRect().top;
function paper(){R.dataset.paper=rd.night?'night':'day';R.classList.toggle('bare',rd.bare);$('lamp').textContent=rd.night?'Read by daylight':'Read by lamplight';$('lamp').setAttribute('aria-pressed',rd.night);$('bare').textContent=rd.bare?'Show the notes':'Hide the notes';$('bare').setAttribute('aria-pressed',rd.bare)}paper();
function stay(f){const p=paras[para()],y=p&&topOf(p);f();if(p&&y<R.clientHeight)R.scrollTop+=topOf(p)-y}
$('lamp').onclick=()=>{rd.night=!rd.night;paper();keep();reading()};$('bare').onclick=()=>{stay(()=>{rd.bare=!rd.bare;paper()});keep()};
// the paragraph at the top of the page
function para(){let a=0,b=paras.length-1;while(a<b){const m=a+b+1>>1;topOf(paras[m])<R.clientHeight*.3?a=m:b=m-1}return a}
function open_day(n,p){const d=$('d'+n),same=day===d;if(!same){days.forEach(x=>x.classList.toggle('on',x==d));day=d;paras=[...d.querySelectorAll('.j-b')];d.querySelector('header').after(document.querySelector('.j-tools'))}
 const to=p!=null&&$('p'+n+'-'+p);if(!to){look_=null;const s=paras.find(x=>x.id=='p'+n+'-'+rd.pos[n]);if(s&&s!=paras[0]&&!rd.done.includes(n))R.scrollTop+=topOf(s)-R.clientHeight*.28;else R.scrollTop=0;rd.at=n}
 else{R.scrollTop+=topOf(to)-R.clientHeight*.3;to.classList.remove('hit');void to.offsetWidth;to.classList.add('hit')}
 held=Date.now()+500;B.classList.toggle('back_',R.scrollTop>90);keep();reading();stripes()}
function reading(){rt=0;if(!day)return;const i=para(),n=+day.dataset.n,y=R.scrollTop,head=y<day.querySelector('header').offsetHeight-70;B.dataset.tone=head?'pic':rd.night?'night':'day';navbg(head?'':rd.night?'#14171cf5':'#c7cad0f5');
 if(!look_){const pid=+paras[i].id.split('-')[1];if(y>60&&!(rd.done.includes(n)&&pid<(rd.pos[n]||0)))rd.pos[n]=pid;if(y+R.clientHeight>R.scrollHeight-260&&!rd.done.includes(n)&&y>400){rd.done.push(n);stripes()}clearTimeout(reading.t);reading.t=setTimeout(keep,400)}
 let s='';for(let k=i;k>=0;k--)if(paras[k].dataset.s){s=paras[k].dataset.s;break}if(s!=here){here=s;sound()}
 day.style.setProperty('--done',Math.min(1,y/Math.max(1,R.scrollHeight-R.clientHeight)))}
R.addEventListener('scroll',()=>{if(!rt)rt=requestAnimationFrame(reading)},{passive:true});hush(R);
function stripes(){document.querySelectorAll('.j-strip a,.j-cal a').forEach(a=>{const n=+a.dataset.n;a.classList.toggle('done',rd.done.includes(n));a.classList.toggle('here',n==rd.at);a.parentNode.className=='j-strip'&&(day&&n==+day.dataset.n?a.setAttribute('aria-current','true'):a.removeAttribute('aria-current'))});mark()}
function front(){stripes();const s=$('start'),n=rd.at;s.textContent=!n?'Read the first night':rd.done.includes(n)&&n<22?'Read December '+(n+1):'Go on with December '+n;s.href='#book/'+(!n?1:rd.done.includes(n)&&n<22?n+1:n)}
// words with a note: beside the page on a wide screen, opened under the paragraph on a small one
R.addEventListener('click',e=>{const w=e.target.closest('.j-w');if(w)note(w);const b=e.target.closest('.j-back');if(b&&!look_)look_=[+day.dataset.n]});
R.addEventListener('keydown',e=>{if(e.target.classList.contains('j-w')&&(e.key=='Enter'||e.key==' ')){e.preventDefault();note(e.target)}});
function note(w){const n=$(w.getAttribute('aria-controls'));if(rd.bare){stay(()=>{rd.bare=false;paper()});keep()}if(wide()){n.classList.remove('hit');void n.offsetWidth;n.classList.add('hit');return}const o=!n.classList.contains('shown');n.classList.toggle('shown',o);w.setAttribute('aria-expanded',o)}
R.addEventListener('pointerover',e=>{const w=e.target.closest('.j-w,.j-n');R.querySelectorAll('.lit_').forEach(x=>x.classList.remove('lit_'));if(w&&wide())w.closest('.j-b').classList.add('lit_')});
let wasW=innerWidth;addEventListener('resize',()=>{if(innerWidth!=wasW&&day&&R.classList.contains('on')){wasW=innerWidth;const s=$('p'+day.dataset.n+'-'+rd.pos[day.dataset.n]);if(s)R.scrollTop+=topOf(s)-R.clientHeight*.28}});
route();
