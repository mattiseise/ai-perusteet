// ===== AI · Perusteet — yhteinen sivulogiikka (v2) =====

// ---- GA4 (G-4ZLJF4THGV): basic consent mode, view-dimensio joka tapahtumaan ----
window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}
var GA_ID='G-4ZLJF4THGV';
function loadGA(){if(window.__gaLoaded)return;window.__gaLoaded=true;
  gtag('consent','default',{'analytics_storage':'granted','ad_storage':'denied','ad_user_data':'denied','ad_personalization':'denied'});
  gtag('js',new Date());gtag('config',GA_ID);
  var s=document.createElement('script');s.async=true;s.src='https://www.googletagmanager.com/gtag/js?id='+GA_ID;document.head.appendChild(s);}
function trackEvent(n,p){p=p||{};if(window.CI&&window.CI.view&&p.view==null)p.view=window.CI.view;
  if(window.__gaLoaded&&typeof gtag==='function')gtag('event',n,p);}
function consentChoice(v){try{localStorage.setItem('bcai-consent',v)}catch(e){}var b=document.getElementById('consent-banner');if(b)b.remove();if(v==='granted')loadGA();}
function initConsent(){var c=null;try{c=localStorage.getItem('bcai-consent')}catch(e){}
  if(c==='granted'){loadGA();}else if(c!=='denied'){var b=document.getElementById('consent-banner');if(b)b.style.display='flex';}}

// ---- Edistyminen (bcai-new): sama avain ja id-muoto (lesson-NN) kuin v1:ssä ----
function getDone(){try{return JSON.parse(localStorage.getItem('bcai-new')||'[]')}catch(e){return[]}}
function setDone(a){try{localStorage.setItem('bcai-new',JSON.stringify(a))}catch(e){}}
function isDone(id){return getDone().indexOf(id)>=0}
function toggleDone(id){var a=getDone(),i=a.indexOf(id);
  if(i>=0){a.splice(i,1);}else{a.push(id);var ai=(window.CI&&window.CI.allIds)?window.CI.allIds.indexOf(id):-1;trackEvent('lesson_complete',ai>=0?{lesson_id:id,lesson_num:ai+1}:{lesson_id:id});}
  setDone(a);updProg();updCards();updDoneBtn(id);}
function updDoneBtn(id){var d=isDone(id);
  document.querySelectorAll('.done-btn').forEach(function(btn){
    btn.classList.toggle('marked',d);btn.textContent=d?'✓ Suoritettu':'Merkitse suoritetuksi';});}

function allIds(){
  if(window.CI&&window.CI.allIds)return window.CI.allIds;
  var els=document.querySelectorAll('[data-lessonid]');
  return Array.prototype.map.call(els,function(e){return e.getAttribute('data-lessonid')});
}
function updProg(){
  var ids=allIds();if(!ids.length)return;
  var done=getDone(),n=ids.filter(function(id){return done.indexOf(id)>=0}).length;
  var pb=document.getElementById('pb'),pt=document.getElementById('pt');
  if(pb)pb.style.width=(n/ids.length*100)+'%';
  if(pt)pt.textContent=n+'/'+ids.length;
  var dc=document.getElementById('done-cnt');if(dc)dc.textContent=Math.round(n/ids.length*100)+'%';
}
// Moduulikohtaiset edistymispalkit ja tuntirivien suoritusmerkit (yleiskuva/moduulisivut)
function updCards(){
  var done=getDone();
  document.querySelectorAll('[data-ospfill]').forEach(function(pf){
    var osp=pf.getAttribute('data-ospfill');
    var ids=(pf.getAttribute('data-ids')||'').split(',').filter(Boolean);
    var c=ids.filter(function(id){return done.indexOf(id)>=0}).length;
    pf.style.width=(ids.length?c/ids.length*100:0)+'%';
    var pt=document.querySelector('[data-osptxt="'+osp+'"]');
    if(pt)pt.textContent=c+' / '+ids.length;
  });
  document.querySelectorAll('[data-doneid]').forEach(function(el){
    el.classList.toggle('done',done.indexOf(el.getAttribute('data-doneid'))>=0);
  });
}

// ---- Välilehdet (ankkuri valitsee) ----
function showTab(name,pushHash){
  var panels=document.querySelectorAll('#lesson-panels .panel');
  var tabs=document.querySelectorAll('.lesson-tabs .tab-btn');
  var found=false;
  panels.forEach(function(p){var on=p.getAttribute('data-tab')===name;p.classList.toggle('active',on);p.hidden=!on;if(on)found=true;});
  tabs.forEach(function(t){var on=t.getAttribute('data-tab')===name;t.classList.toggle('active',on);t.setAttribute('aria-selected',on?'true':'false');t.tabIndex=on?0:-1;});
  if(!found){return false;}
  if(pushHash!==false){try{history.replaceState(null,'','#'+name);}catch(e){location.hash=name;}
    scrollToTabs();}
  var lp=document.getElementById('lesson-panels');if(lp)lp.scrollTop=0;
  runMermaid();
  return true;
}
// Välilehden vaihto vierittää uuden sisällön alkuun. Sivu vierittyy dokumentti-
// tasolla (lesson-panels ei ole vieritysalue), joten pelkkä scrollTop=0 ei riitä:
// alalaidasta (esim. teorian lopun Harjoittele-sillasta) vaihtava jäi katsomaan
// uuden paneelin loppua. Vieritetään VAIN ylöspäin, ettei sivun yläosassa oleva
// käyttäjä hyppää alaspäin tabia vaihtaessaan. Sticky-yläpalkin korkeus vähennetään.
function scrollToTabs(){
  var tabs=document.getElementById('lesson-tabs');if(!tabs||!window.scrollTo)return;
  var bar=document.querySelector('.topbar');
  var off=(bar&&getComputedStyle(bar).position==='sticky')?bar.getBoundingClientRect().height:0;
  var y=window.scrollY+tabs.getBoundingClientRect().top-off;
  if(y<0)y=0;
  if(y>=window.scrollY)return;
  var rm=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  try{window.scrollTo({top:y,behavior:rm?'auto':'smooth'});}catch(e){window.scrollTo(0,y);}
}
function initTabs(){var list=document.querySelector('.lesson-tabs[role="tablist"]');if(!list)return;
  list.addEventListener('keydown',function(e){var tabs=Array.prototype.slice.call(list.querySelectorAll('[role="tab"]'));var i=tabs.indexOf(document.activeElement);if(i<0)return;var n=i;
    if(e.key==='ArrowRight')n=(i+1)%tabs.length;else if(e.key==='ArrowLeft')n=(i-1+tabs.length)%tabs.length;else if(e.key==='Home')n=0;else if(e.key==='End')n=tabs.length-1;else return;
    e.preventDefault();tabs[n].focus();showTab(tabs[n].getAttribute('data-tab'));
  });
}
function initDemoKeyboard(){document.querySelectorAll('.ai-demo[data-demo-kind="interactive"] label[for]').forEach(function(label){
  var input=document.getElementById(label.htmlFor);if(input){input.addEventListener('focus',function(){label.classList.add('demo-focus');});input.addEventListener('blur',function(){label.classList.remove('demo-focus');});}
  });
}
function initL20Quiz(){
  var wrap=document.querySelector('.l20q-wrap');if(!wrap)return;
  var rounds=[1,2,3].map(function(i){return wrap.querySelector('.l20q-round.r'+i);});
  var prog=wrap.querySelector('.l20q-prog');
  var live=document.createElement('span');live.className='sr-only';live.setAttribute('role','status');live.setAttribute('aria-live','polite');wrap.appendChild(live);
  function show(i,focus){
    rounds.forEach(function(r,ix){if(!r)return;if(ix+1===i){r.removeAttribute('hidden');}else{r.setAttribute('hidden','');}});
    if(prog)prog.textContent='tilanne '+i+'/3';
    live.textContent='';
    if(focus){var sc=rounds[i-1]&&rounds[i-1].querySelector('.l20q-sc');if(sc)sc.focus();}
  }
  rounds.forEach(function(r,ix){
    if(!r)return;
    var btn=r.querySelector('.l20q-next');
    r.querySelectorAll('.l20q-in').forEach(function(inp){
      inp.addEventListener('change',function(){
        if(btn)btn.disabled=false;
        var lab=r.querySelector('label[for="'+inp.id+'"]');
        var cls=inp.id.replace('l20q-','f');
        var fb=r.querySelector('.l20q-fb.'+cls);
        live.textContent=fb?fb.textContent:'';
      });
    });
    if(btn)btn.addEventListener('click',function(){
      if(btn.classList.contains('l20q-restart')){
        wrap.querySelectorAll('.l20q-in').forEach(function(inp){inp.checked=false;});
        rounds.forEach(function(rr){var b=rr&&rr.querySelector('.l20q-next');if(b)b.disabled=true;});
        show(1,true);
      }else{
        show(ix+2,true);
      }
    });
  });
  show(1,false);
}
function initScrollableRegions(){document.querySelectorAll('.panel table').forEach(function(table){table.tabIndex=0;});}
function tabFromHash(){
  var h=location.hash.replace(/^#/,'');
  if(h&&showTab(h,false))return;
  var first=document.querySelector('#lesson-panels .panel');
  if(first)showTab(first.getAttribute('data-tab'),false);
}

// ---- Näkymävaihtaja (bcai-view) ----
function rememberView(v){try{localStorage.setItem('bcai-view',v)}catch(e){}}
function initViewSwitch(){
  document.querySelectorAll('[data-view]').forEach(function(a){
    a.addEventListener('click',function(){rememberView(a.getAttribute('data-view'));});
  });
  // Valintasivu: korosta muistettu ovi
  var remembered=null;try{remembered=localStorage.getItem('bcai-view')}catch(e){}
  if(remembered){var door=document.querySelector('.door[data-view="'+remembered+'"]');if(door)door.classList.add('door--remembered');}
}

// ---- Diaesitys (koko näyttö) ----
function deckFull(btn){var w=btn.closest('.deck-wrap');if(!w)return;
  var fs=document.fullscreenElement||document.webkitFullscreenElement;
  if(!fs){(w.requestFullscreen||w.webkitRequestFullscreen).call(w);}
  else{(document.exitFullscreen||document.webkitExitFullscreen).call(document);}}
function deckFullSync(){var fs=document.fullscreenElement||document.webkitFullscreenElement;
  document.querySelectorAll('.deck-full-btn').forEach(function(b){b.textContent=fs?'⤢ Poistu koko näytöstä':'⛶ Koko näyttö';b.setAttribute('aria-label',fs?'Poistu diaesityksen koko näytön tilasta':'Avaa diaesitys koko näytön tilaan');});}
document.addEventListener('fullscreenchange',deckFullSync);
document.addEventListener('webkitfullscreenchange',deckFullSync);
document.addEventListener('keydown',function(e){
  var fe=document.fullscreenElement||document.webkitFullscreenElement;
  if(!fe||!fe.classList||!fe.classList.contains('deck-wrap'))return;
  var d=fe.querySelector('.deck');if(!d)return;
  if(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' '){d.scrollBy({left:d.clientWidth,behavior:'smooth'});e.preventDefault();}
  else if(e.key==='ArrowLeft'||e.key==='PageUp'){d.scrollBy({left:-d.clientWidth,behavior:'smooth'});e.preventDefault();}
});

// ---- Section-head-kortit + Suositeltu/Syventävä-pillit ----
function enhancePanels(){
  var root=document.getElementById('lesson-panels');if(!root)return;
  root.querySelectorAll('.task-card').forEach(function(c){
    var body=c.querySelector(':scope > .task-card-body');
    if(body&&body.children.length===0&&body.textContent.trim()===''){c.classList.add('is-sectionhead');}
  });
  root.querySelectorAll('h1,h2,h3,h4').forEach(function(h){
    if(!/SUOSITELTU|SYVENT[ÄA]V[ÄA]/.test(h.textContent))return;
    h.innerHTML=h.innerHTML
      .replace(/(?:🟢️?\s*)?SUOSITELTU/g,'<span class="pill pill--rec">Suositeltu</span>')
      .replace(/(?:🟣️?\s*)?SYVENT[ÄA]V[ÄA]/g,'<span class="pill pill--adv">Syventävä</span>');
  });
}

// ---- Mermaid ----
function runMermaid(){if(window.mermaid){try{mermaid.run({querySelector:'#lesson-panels .panel.active .mermaid'});}catch(e){}}}
function initMermaid(){if(!window.mermaid)return;
  mermaid.initialize({startOnLoad:false,theme:'base',fontFamily:'Hanken Grotesk, system-ui, sans-serif',
    themeVariables:{primaryColor:'#EEF1FD',primaryTextColor:'#15171E',primaryBorderColor:'#5B68C6',
      lineColor:'#6B5B73',secondaryColor:'#EFEAFB',tertiaryColor:'#E9F7F0',noteBkgColor:'#FFF6E6',
      noteTextColor:'#15171E',noteBorderColor:'#D9930B',fontSize:'14px',edgeLabelBackground:'#FDFCFA'}});}

// ---- Kopioi-linkki (opettaja: jaa opiskelijoille) ----
function copyShare(btn){var url=btn.getAttribute('data-url');var abs=location.origin+url;
  function ok(){var t=btn.textContent;btn.textContent='✓ Kopioitu';setTimeout(function(){btn.textContent=t;},1600);}
  if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(abs).then(ok,function(){prompt('Kopioi linkki:',abs);});}
  else{prompt('Kopioi linkki:',abs);}}

// ---- Skaalaa animoidut figuurit mahtumaan kapealle näytölle (ei leikkausta/vieritystä) ----
// Fallback reflow-järjestelmän rinnalla: interaktiivisilla demoilla (data-demo-kind=
// "interactive") on oma aito mobiilitaitto ja ne ohitetaan; staattisilla skaalaus
// kattaa 431-680 px -välin, ja <=430 px reflow-kortti (.ai-demo__mobile-model, joka
// jätetään stagen suoraksi lapseksi) korvaa skaalatun sisällön kokonaan.
function fitAiDemos(){
  var stages=document.querySelectorAll('.ai-demo__stage');
  for(var i=0;i<stages.length;i++){(function(st){
    var fig=st.closest?st.closest('.ai-demo'):null;
    if(fig&&fig.getAttribute('data-demo-kind')==='interactive')return;
    var fit=st.querySelector(':scope > .ai-demo__fit');
    if(!fit){
      var cs=st.style;
      fit=document.createElement('div'); fit.className='ai-demo__fit';
      fit.style.cssText='display:'+(cs.display||'flex')+';align-items:'+(cs.alignItems||'center')
        +';justify-content:'+(cs.justifyContent||'center')+';gap:'+(cs.gap||'0')
        +';padding:'+(cs.padding||'0')+';flex-shrink:0;box-sizing:border-box';
      var kids=[],c;
      for(c=st.firstChild;c;c=c.nextSibling){kids.push(c);}
      for(var j=0;j<kids.length;j++){
        c=kids[j];
        if(c.nodeType===1&&c.classList&&c.classList.contains('ai-demo__mobile-model'))continue;
        fit.appendChild(c);
      }
      st.insertBefore(fit,st.firstChild);
      st.style.padding='0';
      if(parseFloat(cs.height))st.dataset.h0=parseFloat(cs.height);
    }
    if(!(+st.dataset.natw>0)){
      var fr=fit.getBoundingClientRect();
      if(fr.width<10)return; // piilossa (<=430 px reflow-tila) — mitataan kun tulee nakyviin
      st.dataset.natw=Math.round(fr.width); st.dataset.nath=Math.round(fr.height);
      if(!st.dataset.h0)st.dataset.h0=Math.round(fr.height);
    }
    var natW=+st.dataset.natw, natH=+st.dataset.nath, h0=+st.dataset.h0||natH, avail=st.clientWidth;
    var s=avail>0?Math.min(1, avail/natW):1;
    if(s<0.999){
      fit.style.transformOrigin='center center';
      fit.style.transform='scale('+s+')';
      st.style.height=Math.ceil(Math.max(natH,h0)*s)+'px';
    }else{
      fit.style.transform='none'; st.style.height=h0+'px';
    }
    if(fig)fig.classList.add('is-fitted');
  })(stages[i]);}
}
var __fitT; function fitAiDemosDebounced(){clearTimeout(__fitT);__fitT=setTimeout(fitAiDemos,120);}

// ---- Demo-ohjaimet: nakyvyyskaynnistys, Pysayta/Jatka, Toista alusta ----
function adSetPaused(fig,paused){
  fig.classList.toggle('ad-paused',paused);
  var b=fig.querySelector('.ad-toggle');
  if(b&&!b.disabled){b.textContent=paused?'Jatka':'Pysäytä';}
}
function adEnd(fig){
  fig.classList.add('ad-ended');
  var b=fig.querySelector('.ad-toggle');
  if(b){b.disabled=true;b.textContent='Valmis';}
}
function adArmEnd(fig){
  if(!fig.querySelector('[data-once]'))return;
  clearTimeout(fig.__adT);
  var wrap=fig.querySelector('[data-once]');
  var dur=parseFloat(getComputedStyle(wrap).animationDuration)||0;
  if(dur>0){var left=Math.max(0,dur-(fig.__adEl||0));var t0=Date.now();
    fig.__adT=setTimeout(function(){fig.__adEl=dur;adEnd(fig);},left*1000+200);
    fig.__adT0=t0;}
}
function adHold(fig){clearTimeout(fig.__adT);
  if(fig.__adT0){fig.__adEl=(fig.__adEl||0)+(Date.now()-fig.__adT0)/1000;fig.__adT0=null;}}
function adRestart(fig){
  var st=fig.querySelector('.ai-demo__stage');
  fig.classList.remove('ad-ended');fig.__adEl=0;fig.__adUser=false;
  var b=fig.querySelector('.ad-toggle');
  if(b){b.disabled=false;}
  st.classList.add('ad-reset');void st.offsetHeight;st.classList.remove('ad-reset');
  adSetPaused(fig,false);adArmEnd(fig);
}
function initDemoCtrls(){
  if(window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches)return;
  var figs=document.querySelectorAll('.ai-demo');
  var io=('IntersectionObserver' in window)?new IntersectionObserver(function(es){
    es.forEach(function(e){var fig=e.target;
      if(fig.classList.contains('ad-ended')||fig.__adUser)return;
      if(e.isIntersecting){adSetPaused(fig,false);adArmEnd(fig);}
      else{adSetPaused(fig,true);adHold(fig);}
    });
  },{threshold:0.3}):null;
  for(var i=0;i<figs.length;i++){(function(fig){
    var st=fig.querySelector('.ai-demo__stage');if(!st)return;
    if(!fig.querySelector('[data-once]'))return;
    if(fig.getAttribute('data-demo-kind')==='interactive')return;
    var bar=document.createElement('div');bar.className='ai-demo__ctrl';
    var tg=document.createElement('button');tg.type='button';tg.className='ad-btn ad-toggle';
    tg.textContent='Jatka';
    var rs=document.createElement('button');rs.type='button';rs.className='ad-btn ad-restart';rs.textContent='Toista alusta';
    bar.appendChild(tg);bar.appendChild(rs);
    var cap=fig.querySelector('figcaption');
    fig.insertBefore(bar,cap||null);
    tg.addEventListener('click',function(){
      var p=!fig.classList.contains('ad-paused');
      fig.__adUser=p;adSetPaused(fig,p);
      if(p)adHold(fig);else adArmEnd(fig);
    });
    rs.addEventListener('click',function(){adRestart(fig);});
    adSetPaused(fig,true);
    if(io)io.observe(fig);else{adSetPaused(fig,false);adArmEnd(fig);}
  })(figs[i]);}
}

// ---- AI-startin käyttäjän ohjaamat havainnollistukset ----
// Ei ajastuksia eikä automaattista liikettä: jokainen muutos käynnistyy napista.
function initStarttiVisuals(){
  document.querySelectorAll('[data-startti-viz="steps"]').forEach(function(viz){
    var steps=Array.prototype.slice.call(viz.querySelectorAll('[data-viz-step]'));
    var next=viz.querySelector('[data-viz-next]'),reset=viz.querySelector('[data-viz-reset]');
    var status=viz.querySelector('[data-viz-status]'),index=0;
    function show(i){
      index=i;
      steps.forEach(function(step,si){
        step.classList.toggle('is-current',si===index);
        step.classList.toggle('is-done',si<index);
      });
      if(next){next.disabled=index>=steps.length-1;next.textContent=index>=steps.length-1?'Ketju valmis':'Seuraava vaihe';}
      if(status&&steps[index]){
        var title=steps[index].querySelector('strong');
        status.textContent='Vaihe '+(index+1)+' / '+steps.length+': '+(title?title.textContent:'');
      }
    }
    if(next)next.addEventListener('click',function(){if(index<steps.length-1)show(index+1);});
    if(reset)reset.addEventListener('click',function(){show(0);if(next)next.focus();});
    show(0);
  });

  document.querySelectorAll('[data-startti-viz="conditions"]').forEach(function(viz){
    var button=viz.querySelector('[data-viz-check]'),status=viz.querySelector('[data-viz-status]');
    if(!button)return;
    button.addEventListener('click',function(){
      var checked=Array.prototype.slice.call(viz.querySelectorAll('input:checked')).map(function(input){return input.value;});
      var correct=checked.indexOf('three')>=0&&checked.indexOf('format')>=0&&checked.indexOf('time')<0;
      if(status){
        status.className='startti-viz__status '+(correct?'is-ok':'is-alert');
        status.textContent=correct
          ?'Oikein. Kolme ruokaa ja taulukkomuoto toteutuvat, mutta 45 minuutin ruoka rikkoo aikarajan.'
          :'Vertaa vielä jokaista kohtaa vastaukseen: 45 minuutin ruoka ei täytä 30 minuutin ehtoa.';
      }
    });
  });

  document.querySelectorAll('[data-startti-viz="compare"]').forEach(function(viz){
    var buttons=viz.querySelectorAll('[data-viz-view]'),panels=viz.querySelectorAll('[data-viz-panel]');
    var status=viz.querySelector('[data-viz-status]');
    buttons.forEach(function(button){button.addEventListener('click',function(){
      var view=button.getAttribute('data-viz-view');
      buttons.forEach(function(other){var active=other===button;other.classList.toggle('is-active',active);other.setAttribute('aria-pressed',active?'true':'false');});
      panels.forEach(function(panel){panel.hidden=panel.getAttribute('data-viz-panel')!==view;});
      if(status)status.textContent=view==='original'?'Näytetään alkuperäinen teksti.':(view==='edited'?'Näytetään muokattu teksti.':'Näytetään kaksi merkitysmuutosta.');
    });});
  });

  document.querySelectorAll('[data-startti-viz="evidence"]').forEach(function(viz){
    var buttons=viz.querySelectorAll('[data-viz-claim]'),result=viz.querySelector('[data-viz-result]');
    var status=viz.querySelector('[data-viz-status]');
    var answers={
      direct:['Löytyy aineistosta','Havainto: alkamisaika lukee aineistossa suoraan.'],
      infer:['Voidaan päätellä aineistosta','Perusteltu tulkinta: kello 13:n ja 17:n väli on neljä tuntia.'],
      added:['Tekoäly lisäsi itse','Perusteeton lisäys: aineistossa ei nimetä Veeraa tai muutakaan vastuuhenkilöä.']
    };
    buttons.forEach(function(button){button.addEventListener('click',function(){
      var answer=answers[button.getAttribute('data-viz-claim')];if(!answer||!result)return;
      buttons.forEach(function(other){other.classList.toggle('is-active',other===button);other.setAttribute('aria-pressed',other===button?'true':'false');});
      result.hidden=false;result.innerHTML='<strong>'+answer[0]+'</strong><span>'+answer[1]+'</span>';
      if(status)status.textContent=answer[0]+'. '+answer[1];
    });});
  });

  // Täydentävien tehtävien kopiointinapit: data-copy-target osoittaa
  // elementtiin, jonka teksti kopioidaan leikepöydälle.
  document.querySelectorAll('.startti-copy[data-copy-target]').forEach(function(button){
    var original=button.textContent;
    button.addEventListener('click',function(){
      var target=document.querySelector(button.getAttribute('data-copy-target'));
      if(!target)return;
      var text=target.textContent.replace(/\s+/g,' ').trim();
      function done(){
        button.textContent='Kopioitu';button.classList.add('is-copied');
        setTimeout(function(){button.textContent=original;button.classList.remove('is-copied');},2000);
      }
      function fallback(){
        var area=document.createElement('textarea');area.value=text;
        area.style.position='fixed';area.style.left='-9999px';
        document.body.appendChild(area);area.focus();area.select();
        try{document.execCommand('copy');}catch(err){}
        document.body.removeChild(area);done();
      }
      if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(text).then(done).catch(fallback);}
      else{fallback();}
    });
  });
}

// ---- Init ----
function ciInit(){
  initConsent();
  initMermaid();
  updProg();updCards();
  initViewSwitch();
  initTabs();
  initDemoKeyboard();
  initL20Quiz();
  initScrollableRegions();
  if(window.CI&&window.CI.lid){
    window.cid=window.CI.lid; // twReflect (practice.js) lukee bcai-reflect-avaimen tästä
    enhancePanels();
    tabFromHash();
    trackEvent('lesson_open',{lesson_id:window.CI.lid,lesson_num:window.CI.num,lesson_title:window.CI.title||window.CI.lid});
    if(window.CI.ptasks)initPractice(window.CI.lid,window.CI.ptasks);
    // Myös ilman Harjoittele-lohkoa (esim. luokan arviointitunnit 18/27) sivulla
    // voi olla ketjukortteja, joten ohjaustila päivitetään aina.
    else if(window.updatePracticeGuide)updatePracticeGuide();
    runMermaid();
  }
  if(window.CI&&window.CI.starttiTaskSets){
    initStarttiPractice(window.CI.starttiTaskSets);
    initStarttiVisuals();
    trackEvent('startti_open',{startti_view:window.CI.view||'verkko'});
  }
  fitAiDemos();
  initDemoCtrls();
}
if(document.readyState==='loading'){document.addEventListener('DOMContentLoaded',ciInit);}else{ciInit();}
window.addEventListener('load',fitAiDemos);
window.addEventListener('resize',fitAiDemosDebounced);
