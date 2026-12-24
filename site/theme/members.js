
// ---------- members
// Nothing is connected yet, so the form is switched off and no one can type into it.
// To open membership, put your sign-in service here, with these five. Each returns a promise, and rejects with new Error('what to tell them'):
//   me()                       who is signed in on this device: {name}, or null
//   signIn({email,password})   {name}
//   join({name,email})         asks for a membership
//   forgot({email})            sends a way to set a new password
//   signOut()
// This page only opens the door. Anything meant for members must come from the service after it has checked who is asking: whatever is built into this site can be read by anybody.
const MEMBERS=null;
const mf=$('m-form'),MODES={in:['Sign in','Signing in…'],join:['Ask to join','Sending…'],forgot:['Send me a new one','Sending…']};let mode='in',me=null;
function modes(m){mode=m;mf.querySelectorAll('[data-in]').forEach(l=>{l.hidden=!l.dataset.in.split(' ').includes(m);l.firstElementChild.disabled=l.hidden});$('m-go').textContent=MODES[m][0];$('m-say').textContent='';document.querySelectorAll('#m-modes button').forEach(b=>b.hidden=b.dataset.mode==m)}
function door(){const open=!!MEMBERS;$('m-shut').hidden=open;mf.firstElementChild.disabled=!open;$('m-modes').hidden=!open||!!me;mf.hidden=!!me;$('m-here').hidden=!me;$('m-hello').textContent=me?'You are signed in as '+me.name+'.':''}
document.querySelectorAll('#m-modes button').forEach(b=>b.onclick=()=>{modes(b.dataset.mode);mf.querySelector('label:not([hidden]) input').focus()});
mf.onsubmit=async e=>{e.preventDefault();if(!MEMBERS)return;const f=Object.fromEntries(new FormData(mf)),was=mode,set=mf.firstElementChild;set.disabled=true;$('m-say').textContent='';$('m-go').textContent=MODES[was][1];let say='';
 try{if(was=='in')me=await MEMBERS.signIn(f);else{await MEMBERS[was](f);say=was=='join'?'Thank you. We will write to '+f.email+'.':'Look for an email at '+f.email+'.'}mf.reset()}catch(x){say=x.message||'That did not work. Try it again.'}
 door();modes(was);$('m-say').textContent=say;if(me)$('m-out').focus()};
$('m-out').onclick=async()=>{try{await MEMBERS.signOut();me=null;$('m-hello').textContent='';door();modes('in')}catch(x){$('m-hello').textContent=x.message||'That did not work. Try it again.'}};
modes('in');door();if(MEMBERS)MEMBERS.me().then(m=>{me=m;door()},()=>{});
