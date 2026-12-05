(function(){
var WA='923165747212';
document.documentElement.classList.remove('nojs');
var mb=document.getElementById('mb'),nav=document.getElementById('nav');
if(mb&&nav){mb.addEventListener('click',function(){var o=nav.classList.toggle('open');mb.setAttribute('aria-expanded',o);mb.textContent=o?'Close':'Menu';});
document.addEventListener('keydown',function(e){if(e.key==='Escape'&&nav.classList.contains('open')){nav.classList.remove('open');mb.setAttribute('aria-expanded','false');mb.textContent='Menu';mb.focus();}});}
var rv=document.querySelectorAll('.rv');
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target);}});},{threshold:.12});rv.forEach(function(el){io.observe(el);});}else{rv.forEach(function(el){el.classList.add('in');});}
var y=document.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
var f=document.getElementById('enq');if(!f)return;
var d=f.elements['date'];if(d){d.min=new Date().toISOString().slice(0,10);}
var q=new URLSearchParams(location.search).get('service');
if(q&&f.elements['service']){Array.prototype.forEach.call(f.elements['service'].options,function(o){if(o.dataset.slug===q)o.selected=true;});}
function err(el,m){var s=document.getElementById('e-'+el.name);if(s)s.textContent=m;if(m){el.setAttribute('aria-invalid','true');}else{el.removeAttribute('aria-invalid');}}
var req={name:'Enter your full name.',country:'Enter your country.',email:'Enter a valid email address.',service:'Choose a service.',message:'Describe your project in a few lines.'};
function valid(){var ok=true,first=null;Object.keys(req).forEach(function(k){var el=f.elements[k],v=(el.value||'').trim(),bad=!v||(k==='email'&&!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v));err(el,bad?req[k]:'');if(bad){ok=false;if(!first)first=el;}});if(first)first.focus();return ok;}
f.addEventListener('input',function(e){if(e.target.name&&req[e.target.name]&&e.target.getAttribute('aria-invalid'))err(e.target,'');});
var MAIL='info@perfectdigitalservices.com',SUBJ='New project enquiry – Perfect Digital Services';
function fl(){return Array.prototype.slice.call(f.elements['files']?f.elements['files'].files:[]);}
function fnames(){return fl().map(function(x){return x.name;}).join(', ');}
function filesOk(){var a=fl(),t=a.reduce(function(n,x){return n+x.size;},0),el=f.elements['files'],m='';if(a.length>10)m='Choose up to 10 files.';else if(t>20*1024*1024)m='Files are larger than 20 MB in total. Choose fewer or smaller files.';if(el){err(el,m);if(m)el.focus();}return !m;}
function compose(){var g=function(n){return(f.elements[n].value||'').trim()||'Not provided';};
var b=g('budget'),cur=f.elements['currency'].value;
return ['*New project enquiry – Perfect Digital Services*','','*Full name:* '+g('name'),'*Country:* '+g('country'),'*Business name:* '+g('business'),'*Email:* '+g('email'),'*Service required:* '+g('service'),'*Estimated budget:* '+(b==='Not provided'?b:b+' '+cur),'*Expected completion:* '+g('date'),'','*Project description:*',g('message'),'','*Additional requirements:*',g('extra')].concat(fl().length?['','*Attached files:* '+fnames()+' (sent separately in this chat)']:[]).join('\n');}
function show(kind){
var text=compose(),out=document.getElementById('fo'),url,btn,note,files=fl(),canShare=!!(files.length&&navigator.canShare&&navigator.canShare({files:files})),fnote='',extra='';
if(kind==='mail'){url='mailto:'+MAIL+'?subject='+encodeURIComponent(SUBJ)+'&body='+encodeURIComponent(text.replace(/\*/g,''));btn='Open email app';note='Send the email from your email app to complete your enquiry. If it does not open, copy the message and email it to <strong>'+MAIL+'</strong>.';if(files.length)fnote=' Email links cannot attach files, so please attach these in your email app: '+fnames()+'.';}
else{url='https://wa.me/'+WA+'?text='+encodeURIComponent(text);btn='Open WhatsApp';note='Send the message in WhatsApp to complete your enquiry.';if(files.length)fnote=canShare?' Your share sheet should open with your files. Choose WhatsApp and the chat to send them. If it does not, tap Share files below.':' WhatsApp links cannot attach files. After the chat opens, tap the paperclip and attach: '+fnames()+'.';if(canShare)extra='<button type="button" class="btn o" id="sh">Share files</button>';}
out.innerHTML='<h3>Your enquiry is ready</h3><p>'+note+fnote+' Nothing is stored on this website.</p><pre></pre><div class="row" style="margin-top:6px"><a class="btn '+(kind==='mail'?'':'wa')+'" '+(kind==='mail'?'':'target="_blank" rel="noopener" ')+'href="'+url+'">'+btn+'</a>'+extra+'<button type="button" class="btn o" id="cp">Copy message</button></div><p id="cpm" role="status" style="margin-top:10px"></p>';
out.querySelector('pre').textContent=kind==='mail'?text.replace(/\*/g,''):text;out.classList.add('on');
document.getElementById('cp').addEventListener('click',function(){var m=document.getElementById('cpm');if(navigator.clipboard){navigator.clipboard.writeText(text).then(function(){m.textContent='Message copied.';},function(){m.textContent='Copy failed. Select the text above and copy it.';});}else{m.textContent='Select the text above and copy it.';}});
var sh=document.getElementById('sh');if(sh){sh.addEventListener('click',function(){navigator.share({files:files,text:text}).catch(function(){});});}
out.setAttribute('tabindex','-1');out.focus();
if(kind==='mail'){window.location.href=url;}else if(canShare){navigator.share({files:files,text:text}).catch(function(){});}else{window.open(url,'_blank','noopener');}}
f.addEventListener('submit',function(e){e.preventDefault();if(valid()&&filesOk())show('wa');});
var mb2=document.getElementById('sendmail');if(mb2){mb2.addEventListener('click',function(){if(valid()&&filesOk())show('mail');});}
})();
