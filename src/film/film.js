{
const $=(s,k=document)=>k.querySelector(s), $$=(s,k=document)=>[...k.querySelectorAll(s)];
const K=document.documentElement.dataset.kok||'/film/';          // görsel ve video klasörü
const WA='https://wa.me/905434309702?text=', KAYNAK=' (sayfa: '+(location.pathname||'/')+')', waLink=t=>WA+encodeURIComponent(t+KAYNAK);
const AZ=matchMedia('(prefers-reduced-motion:reduce)').matches;
const DIK=matchMedia('(max-aspect-ratio:4/5)');
const DIKEY_FILM=true;
const kis=(v,a=0,b=1)=>Math.min(b,Math.max(a,v));
const ara=(p,a,b)=>kis((p-a)/(b-a));
const yum=t=>t*t*(3-2*t);

/* ---------- işletme adı ---------- */
const VARSAYILAN='Senin İşletmen';
let ad=VARSAYILAN;
try{ad=sessionStorage.getItem('laurus-ad')||VARSAYILAN}catch(e){}
function sigdir(b,enBuyuk){           // tek satırı kutusuna tam oturt
  const k=b.parentElement; b.style.fontSize='100px';
  const g=b.offsetWidth; if(!g)return;
  b.style.fontSize=Math.min(100*k.clientWidth/g*.985,enBuyuk||innerHeight*.42)+'px';
}
function hepsiniSigdir(){
  sigdir($('.gunaydin .sig b'),innerHeight*.34);
  {const k=$('#kart .sig b');sigdir(k,innerHeight*.4/k.textContent.split('\n').length)}
  $$('.afis .sig b').forEach(b=>sigdir(b,innerHeight*.2)); tabela=son_=null; cizGerek=true; sonKur(); olc();
}
function adBas(){
  const kirik=innerWidth<860&&innerHeight>innerWidth*.8;
  $$('[data-ad]').forEach(e=>{const a0=ad===VARSAYILAN&&e.dataset.yedek||ad; let t='buyuk' in e.dataset?a0.toLocaleUpperCase('tr-TR'):a0; if(kirik&&e.closest('.sig'))t=t.replaceAll(' ','\n'); e.textContent=t});
}
function adYaz(yeni){
  ad=(yeni||'').trim().replace(/\s+/g,' ');ad=[...ad].slice(0,40).join('')||VARSAYILAN;
  try{sessionStorage.setItem('laurus-ad',ad)}catch(e){}
  adBas();
  $$('[data-bas]').forEach(e=>e.textContent=([...ad].find(h=>/[\p{L}\p{N}]/u.test(h))||[...ad][0]).toLocaleUpperCase('tr-TR'));
  const kendi=ad!==VARSAYILAN;
  { const u=Math.max(8,...ad.split(/[\s-]/).map(k=>[...k].length)), e=$('.akan .bas'); e.style.setProperty('--u',u); e.classList.toggle('uzun',u>13) }
  $$('[data-wa]').forEach(a=>a.href=waLink(a.dataset.wa));
  $$('[data-wa-ad]').forEach(a=>a.href=waLink(kendi?`Merhaba, işletmemin adı ${ad}. Ücretsiz taslak için konuşmak istiyorum.`:'Merhaba, işletmem için ücretsiz taslak konuşmak istiyorum.'));
  if(!$('#izgara').firstChild)sektorYaz(); sekTahmin(); biletYaz(); hepsiniSigdir();
}

/* ---------- sektörler ---------- */
const SEK={
 'Kafe':{v:'kafe',g:['kafe-latte','kafe-kupa','kafe-masa','kafe-sut'],slogan:'Kahven hazır, masan ayrıldı.',alt:'Her sabah taze çekirdek, ev yapımı tatlı, sakin bir köşe.',eylem:'Masa ayırt',ara:'yakınımdaki kafe',sonuc:'Kafe, şu an açık',bio:'Kahve, tatlı, sakin bir köşe',y:['Bugün ne içelim?','Pazar kahvaltısı 10.00']},
 'Kuaför':{g:['hero-salon','salon-yikama','salon-ic','salon-fon'],slogan:'Saçın bugün bize emanet.',alt:'Kesim, renk ve bakım. Randevunu telefonundan al, beklemeden gel.',eylem:'Randevu al',ara:'yakınımdaki kuaför',sonuc:'Kuaför, şu an açık',bio:'Kesim, renk, bakım',y:['Bu hafta boş saatler','Rengin kaç hafta kalır?']},
 'Otel':{v:'otel',g:['otel-havuz','otel-teras','otel-termal','otel-ic'],slogan:'Havuz sabah yediden beri senin.',alt:'Aracı site yok, komisyon yok. Odanı doğrudan otelden ayırt.',eylem:'Oda ayırt',ara:'denize yakın otel',sonuc:'Otel, doğrudan rezervasyon',bio:'Deniz, havuz, sessizlik',y:['Hafta sonu iki oda kaldı',"Kahvaltı 07.00'de başlar"]},
 'Pet':{v:'pet',g:['pet-kosan','pet-beyaz','pet-bakim','pet-yuz'],slogan:'Onu bize bırak, mis gibi al.',alt:'Tıraş, banyo ve tırnak bakımı. Öncesini sonrasını sen gör.',eylem:'Randevu al',ara:'yakınımdaki pet kuaför',sonuc:'Pet kuaför, şu an açık',bio:'Tıraş, banyo, bol bol sevgi',y:['Öncesi, sonrası','Tüy dökümü mevsimi başladı']},
 'Butik':{g:['butik-aski','butik-magaza','butik','butik-alisveris'],slogan:'Yeni sezon askıda.',alt:'Bedenini sor, ayırtalım. İster mağazadan al, ister kapına gelsin.',eylem:'Ürünlere bak',ara:'yakınımdaki butik',sonuc:'Butik, şu an açık',bio:'Yeni sezon her perşembe',y:['Üç parça, beş kombin','Perşembe yeni ürün']},
 'Klinik':{g:['dis-klinik','dis-hekim','dis-doktor','dis-ayna'],slogan:'Randevun saatinde başlar.',alt:'Muayene, tedavi ve fiyat bilgisi açık. Sorunu yaz, aynı gün dönelim.',eylem:'Randevu al',ara:'yakınımdaki diş hekimi',sonuc:'Diş kliniği, randevuyla',bio:'Muayene, tedavi, kontrol',y:['İlk muayenede ne olur?','Kontrol zamanı geldi mi?']}
};
let sek='Kafe';
// yazılan addan sektörü tahmin et ("Yıldız Kuaför" yazana kafe örneği gösterme)
const kel=(...k)=>new RegExp('(^|[\\s&-])('+k.join('|')+")(?=$|[\\s&'’.-])");
const IPUCU=[['Pet',kel('pet','pets','petshop','pati','patili','veteriner','vet')],['Otel',/(^|\s)(otel|hotel|pansiyon|resort|termal)/],['Klinik',/klini|muayene|(^|\s)(diş|dental|hekim|doktor|dr\.?(\s|$))/],['Kuaför',/kuaf|berber|(^|\s)(güzellik|hair|beauty|saç)/],['Kafe',/kafe|cafe|kahve|coffee|fincan|pastane|fırın|restoran|restaurant|lokanta/],['Butik',/(^|\s)(butik|butiğ|boutique|moda|giyim|tekstil)/]];
let sekElle='';
function sekTahmin(){ const a=ad.toLocaleLowerCase('tr-TR'), b=(IPUCU.find(x=>x[1].test(a))||[sekElle||'Kafe'])[0]; if(b===sek)return; sek=b; const r=$('#sektor').querySelector(`[value="${sek}"]`); if(r)r.checked=true; sektorYaz(); }
if(!$('#sektor input'))$('#sektor').insertAdjacentHTML('beforeend',Object.keys(SEK).map((k,i)=>`<label><input type="radio" name="sek" id="sek-${i}" value="${k}" ${i?'':'checked'}><span>${k}</span></label>`).join(''));
$('#sektor').addEventListener('change',e=>{sek=e.target.value;sekElle=sek;sektorYaz();yazmaBasla()});
function sektorYaz(){
  const s=SEK[sek];
  $$('[data-sek]').forEach(i=>{i.loading='lazy';i.decoding='async';i.src=`${K}img/${s.g[i.dataset.sek]}.webp`});
  $$('[data-sekmetin]').forEach(e=>e.textContent=s[e.dataset.sekmetin]);
  const v=$('#sitevid'); v.classList.remove('var'); v.oncanplay=()=>v.classList.add('var');
  if(s.v&&!AZ){v.src=`${K}clips/${s.v}${DIK.matches?'-m':''}.mp4`;if(oynayan===v)v.play().catch(()=>{})}else if(v.src){v.oncanplay=null;v.pause();v.removeAttribute('src');v.load()}
  $('#izgara').innerHTML=[3,'y0',1,2,0,'y1'].map((x,i)=>typeof x==='number'?`<div style="--i:${i}"><img loading="lazy" src="${K}img/${s.g[x]}.webp" alt="" style="object-position:${i===4?'80% 85%':'50% 50%'}"></div>`:`<div class="y" style="--i:${i}">${s.y[+x[1]]}</div>`).join('');
}
let yazT;
function yazmaBasla(){
  clearInterval(yazT); const h=SEK[sek].ara, k=$('#yaz'); let n=AZ?h.length:0; k.textContent=h.slice(0,n);
  if(!AZ) yazT=setInterval(()=>{k.textContent=h.slice(0,++n); if(n>=h.length)clearInterval(yazT)},55);
}

/* ---------- afişler: yalnız gerçek işler ---------- */
// afişlerin kendisi HTML'de (arama motoru ve JS'siz ziyaretçi de görsün)

/* ---------- biletler ---------- */
function biletYaz(){
  const k=ad!==VARSAYILAN;
  $$('.bilet').forEach(b=>{ b.href=waLink(`Merhaba, ${b.dataset.paket} paketi (${b.dataset.fiyat}) hakkında konuşmak istiyorum.${k?` İşletmem: ${ad}.`:''}`);
    const n=$('.kim',b); n.textContent=''; if(k){const x=document.createElement('b');x.textContent=ad;n.append(x,' için. ')} });
}

/* ---------- film: gerçek video, ad aynı karenin içinde (sahne.js) ---------- */
const tuval=$('#tuval'), sahne=new Sahne(tuval,{gren:.045}), sonSahne=new Sahne(document.createElement('canvas'),{gren:.03});
const vid=document.createElement('video'); vid.muted=true; vid.playsInline=true; vid.preload='auto'; vid.setAttribute('muted',''); vid.setAttribute('playsinline',''); vid.setAttribute('aria-hidden','true'); vid.className='kaynak'; tuval.before(vid);   // iPhone için video sayfanın içinde, tuvalin arkasında durur
const kilitAc=()=>{if(vid.src&&vid.paused)vid.play().then(()=>{if(!otoP&&!kartT)vid.pause()}).catch(()=>{})};
let P=0,J=0;
let dik=DIK.matches, Q=null, sure=18, cizGerek=true, t=0, hazir=false, yuklenen=0, W=0,H=0, kareNo=-1, istekNo=0;
const ZB=.03, ZS=.965;                                   // filmin kaydırma içindeki başı ve sonu
const pdenT=p=>ara(p,ZB,ZS)*sure, tdenP=x=>ZB+(ZS-ZB)*x/sure;
async function ilkKare(){
  const no=istekNo, ilk=new Image(); ilk.onload=()=>{if(!hazir&&no===istekNo){sahne.kaynak(ilk,ilk.naturalWidth,ilk.naturalHeight);kareNo=0;yerles();cizGerek=true}}; ilk.src=`${K}media/${dik?'m':'d'}.webp`;
  if(!Q)Q=await fetch(K+'media/quad.json').then(r=>r.json()); sure=Q.n/Q.fps; sonKur(); cizGerek=true;
}
async function filmAl(){
  const no=++istekNo; hazir=false; yuklenen=0; await ilkKare(); if(no!==istekNo)return;
  const ad_=`${K}media/${dik?'m':'d'}.mp4`;
  try{ const c=await fetch(ad_); if(!c.ok||!c.body)throw 0; const top=Q[dik?'mb':'db']||+c.headers.get('content-length')||12e6, o=c.body.getReader(), pr=[]; let al=0;
    for(;;){const{done,value}=await o.read(); if(done)break; if(no!==istekNo){o.cancel();return} pr.push(value); al+=value.length; yuklenen=kis(al/top,0,.99)}
    vid.src=URL.createObjectURL(new Blob(pr,{type:'video/mp4'})) }
  catch(e){ if(no!==istekNo)return; vid.src=ad_ }
  await new Promise(r=>{ let b=0; const ok=()=>{if(!b){b=1;r()}}; vid.onloadeddata=ok; vid.onloadedmetadata=()=>setTimeout(ok,700); setTimeout(ok,10000);
    vid.onerror=()=>{if(vid.src.startsWith('blob:')){vid.src=ad_}}; for(const z of [3000,6000])setTimeout(()=>{if(!b&&no===istekNo&&!vid.readyState)vid.load()},z); vid.play().then(()=>{if(!otoP)vid.pause();ok()}).catch(()=>{}) });
  if(no!==istekNo)return; yuklenen=1; hazir=true; t=0; hedefeGit(pdenT(P),true); if(bekleyen){const b=bekleyen;bekleyen=null;b()} isit()
}
let bekleyen=null;
/* telefonda klavye açılınca sayfa kayar; yazarken açılış yerinde kalsın, kutu klavyenin üstünde dursun */
let yaziyor=false; const yazBitir=()=>{ yaziyor=false; document.body.classList.remove('yaziyor') };
if(matchMedia('(pointer:coarse)').matches){ const g=$('#ad'), yukari=()=>{if(yaziyor)scrollTo({top:0,behavior:'instant'})};
  g.addEventListener('focus',()=>{ yaziyor=true; document.body.classList.add('yaziyor'); yukari(); setTimeout(yukari,60); setTimeout(yukari,350) });
  // kutu, dokunuş tamamlanmadan yerinden oynamasın: yoksa "Filmi başlat" dokunuşu boşa gider
  g.addEventListener('blur',()=>{ yukari(); setTimeout(()=>{ if(document.activeElement!==g)yazBitir() },350) });
  $('#form button').addEventListener('touchend',e=>{ if(!yaziyor)return; e.preventDefault(); $('#form').requestSubmit() }) }
/* her yeni video karesinde: doku + o karenin tabela köşeleri birlikte çizilir */
function kareGeldi(zaman){ if(vid.readyState<2||!vid.videoWidth)return; sahne.kaynak(vid,vid.videoWidth,vid.videoHeight); t=zaman; kareNo=kis(Math.round(zaman*Q.fps),0,Q.n-1); cizGerek=true }
if(vid.requestVideoFrameCallback){const d=(_,m)=>{kareGeldi(m.mediaTime);vid.requestVideoFrameCallback(d)};vid.requestVideoFrameCallback(d)}
let ariyor=false; vid.addEventListener('seeked',()=>{ariyor=false;if(!vid.requestVideoFrameCallback)kareGeldi(vid.currentTime)});
/* ileri kaydırma = videoyu hızını ayarlayarak oynat (akıcı), geri kaydırma = kare kare ara */
function hedefeGit(T,zorla){
  if(!hazir||otoP)return; T=kis(T,0,sure-.02); const c=vid.currentTime, f=T-c;
  if(zorla||f<-.03||f>2.5){ if(!vid.paused)vid.pause(); if(!ariyor&&Math.abs(f)>.008){ariyor=true;vid.currentTime=T} }
  else if(f>.02){ const h=kis(f*5,.25,8); if(Math.abs(vid.playbackRate-h)>.08)vid.playbackRate=h; if(vid.paused&&!ariyor)vid.play().catch(()=>{ariyor=true;vid.currentTime=T}) }
  else if(!vid.paused)vid.pause();
}
function boyut(){
  const D=Math.min(devicePixelRatio||1,innerWidth<900?2:1.5); W=tuval.clientWidth;H=tuval.clientHeight;
  const w=Math.round(W*D),h=Math.round(H*D); if(tuval.width!==w||tuval.height!==h){tuval.width=w;tuval.height=h}
  cizGerek=true; if(DIK.matches!==dik&&!otoP&&!kartT){dik=DIK.matches;if(filmIstendi)filmAl().catch(()=>{});else ilkKare()}   // film oynarken telefon dönerse aynı filmle bitir
}
/* kare tuvalde nereye oturur */
function yerles(){
  const [kw,kh]=sahne.boyutKaynak, kp=yum(ara(P,.84,.9)), s=Math.max(W/kw,H*(dik?.86+.14*kp:1)/kh), w=kw*s,h=kh*s,x=(W-w)/2,y=dik?(1-kp)*(.08*H-Math.max(0,h-.86*H)*.6)+kp*(H-h)/2:(H-h)*(.5-.4*kis((h/H-1.04)/.3)*(1-kp));
  sahne.yer=[x/W,y/H,w/W,h/H];
}
function filmCiz(){
  if(!vid.requestVideoFrameCallback&&!vid.paused)kareGeldi(vid.currentTime);
  if(dik)yerles(); else if(cizGerek)yerles();
  if(!cizGerek&&!(dik&&P>.84&&P<.9))return; cizGerek=false; sahne.q=Q?Q[dik?'m':'d'][Math.max(0,kareNo)]:null; sahne.ciz();
}
/* tabela ne zaman boş: telefonda başlık tabelanın üstündeyken; jenerik yazıları akarken */
let tabela=null, son_=null;
function tabelaYaz(){ const y=dik&&P<.05&&!otoP?'':ad; if(y!==tabela){tabela=y;sahne.yazi(y);cizGerek=true} }
function sonYaz(){ const y=J>.745?ad:''; if(y!==son_){sonKur()} }
/* final: ışığı yanan dükkân, tabelada ziyaretçinin adı; bir kez çizilir, sonra tek parça büyür */
const sonResim=new Image(); sonResim.onload=()=>sonKur(true);
function sonKur(){
  if(!Q||!Q.son)return; const a=`${K}media/son-${dik?'m':'d'}.webp`; if(!sonResim.src.endsWith(a)){sonResim.src=a;return} if(!sonResim.naturalWidth)return;
  const c=$('#sontuval'),D=Math.min(devicePixelRatio||1,2),w0=c.clientWidth,h0=c.clientHeight,kw=sonResim.naturalWidth,kh=sonResim.naturalHeight; if(!w0)return; c.width=sonSahne.t.width=w0*D;c.height=sonSahne.t.height=h0*D;
  const s=Math.max(w0/kw,h0*(dik?.76:1)/kh),w=kw*s,h=kh*s; sonSahne.kaynak(sonResim,kw,kh); sonSahne.yer=[(w0-w)/2/w0,(dik?-Math.max(0,h-.8*h0)*.5:(h0-h)*(.5-.4*kis((h/h0-1.04)/.3)))/h0,w/w0,h/h0]; sonSahne.q=Q.son[dik?'m':'d']; son_=J>.745?ad:''; sonSahne.yazi(son_); sonSahne.ciz(); c.getContext('2d').drawImage(sonSahne.t,0,0);
}
/* altyazılar film saniyesine bağlı */
const ALT={a:[1.3,3.4],b:[3.8,6.3],c:[8.4,10.9],d:[11.3,13.8],e:[14.2,16.1]};

/* ---------- tek döngü ---------- */
const film=$('#film'),perde=$('.perde'),acilis=$('#acilis'),gun=$('#gun'),ust=$('#ust'),alt=$$('#altyazi p');
const gos=$('#gosterim'),serit=$('#serit'),jen=$('#jenerik'),akan=$('#akan'),fin=$('#final'),uclu=$('#uclu'),ucPin=$('.uclu-pin'),ucF=$$('.uclu figure'),ucV=ucF.map(f=>f.firstElementChild);
const jU=$('.jenerik .ust-bant'),jA=$('.jenerik .alt-bant'),jKo=$('#karart'),sonKat=$('#sonsahne');
/* ölçüler bir kez alınır; döngü sırasında sayfa düzeni hiç okunmaz */
const yuzen=$('#yuzen');
let O={},VH=innerHeight,VW=innerWidth,bolumler=[];
function olc(){ VH=$('.perde').clientHeight||innerHeight;VW=innerWidth; const k=e=>{const r=e.getBoundingClientRect();return{t:r.top+scrollY,h:r.height}};
  O={film:k(film),uclu:k(uclu),gos:k(gos),jen:k(jen),serit:serit.scrollWidth-VW,akan:akan.offsetHeight}; bolumler=$$('main>section').map(s=>({id:s.id,...k(s)})) }
const oran=(o,y)=>kis((y-o.t)/Math.max(1,o.h-VH)), gorunur=(o,y)=>y+VH>o.t-VH*.3&&y<o.t+o.h+VH*.1;
const yz=(e,k,v)=>{const s=e._s||(e._s={});if(s[k]!==v){s[k]=v;e.style[k]=v}};     // değişmeyeni yazma
let ac0=.5,perdeT=null,U=0,G=0,sonY=scrollY,sonAn=performance.now();
const ONCE=$$('[data-klip]');
function kare(an){
  const dt=Math.min(.05,(an-sonAn)/1000); sonAn=an; const y=yaziyor?0:scrollY, k=AZ?1:1-Math.exp(-dt*9), yak=(a,b)=>Math.abs(b-a)<.00003?b:a+(b-a)*k;
  if(otoP||y<O.film.t+O.film.h){
    if(otoP&&hazir)P=tdenP(vid.currentTime); else {P=yak(P,oran(O.film,y)); hedefeGit(pdenT(P))}
    const T=hazir?pdenT(P):0, a=otoP?0:1-ara(P,.012,.05), ab=otoP?1:yum(ara(P,.02,.075)), kp=1-yum(ara(P,.87,.945)), alb=VW<860?24:18;
    yz(acilis,'opacity',a.toFixed(3)); yz(acilis,'visibility',a>.01?'visible':'hidden'); yz(acilis,'transform',`translate3d(0,${((1-a)*-40).toFixed(1)}px,0)`);
    // açılışta perde ortadan aralanır; sonra bantlar yalnız filme göre değişir
    if(perdeT!==null){const e=1-Math.pow(1-kis((an-perdeT)/1300),4);ac0=.5-.42*e;if(an-perdeT>1300)perdeT=null}
    const b0=ac0>.0801?ac0:.08*kp, b1=ac0>.0801?ac0:(.08+(alb/100-.08)*ab)*kp, go=1-ara(P,.84,.92);
    if(b0!==sahne.bant[0]||b1!==sahne.bant[1]||go!==sahne.golge){sahne.bant=[b0,b1];sahne.golge=go;cizGerek=true}
    for(const e of alt){const[s,b]=ALT[e.dataset.k],o=Math.min(ara(T,s,s+.45),1-ara(T,b-.35,b));yz(e,'opacity',o.toFixed(3));yz(e,'visibility',o>0?'visible':'hidden');yz(e,'transform',`translate3d(0,${((1-o)*12).toFixed(1)}px,0)`)}
    tabelaYaz(); filmCiz();
    yz(gun,'opacity',yum(ara(P,.94,.985)).toFixed(3));
  } else if(!vid.paused&&!otoP)vid.pause();
  if(gorunur(O.uclu,y)){
    U=yak(U,oran(O.uclu,y)); const g=1-yum(ara(y+VH-O.uclu.t,VH*.25,VH)); yz(ucPin,'clipPath',g>.001?`inset(${(12*g).toFixed(2)}% ${(20*g).toFixed(2)}%)`:'none');
    const c=[0,100-100*yum(ara(U,.3,.44)),100-100*yum(ara(U,.63,.77))];
    const Z=[[-1,-.9,.27,.31],[.42,.47,.6,.64],[.75,.8,2,3]];
    ucF.forEach((f,i)=>{yz(f,'transform',`translate3d(${c[i].toFixed(3)}%,0,0)`);yz(ucV[i],'transform',`translate3d(${(-c[i]).toFixed(3)}%,0,0)`);
      const[g1,g2,c1,c2]=Z[i],o=Math.min(ara(U,g1,g2),1-ara(U,c1,c2)),b=f.lastElementChild;yz(b,'opacity',o.toFixed(3));yz(b,'transform',`translate3d(0,${((1-ara(U,g1,g2))*26).toFixed(1)}px,0)`);
    }); ucAcik=c[2]<50?2:c[1]<50?1:0;
  }
  if(VW>860){if(gorunur(O.gos,y)){G=yak(G,oran(O.gos,y));yz(serit,'transform',`translate3d(${(-G*O.serit).toFixed(2)}px,0,0)`)}}else yz(serit,'transform','none');
  if(gorunur(O.jen,y)){
    J=yak(J,oran(O.jen,y)); yz(akan,'transform',`translate3d(0,${(-ara(J,0,.74)*(VH+O.akan)).toFixed(2)}px,0)`);
    const f=yum(ara(J,.74,.88)); yz(fin,'opacity',ara(J,.87,.94).toFixed(3)); yz(fin,'visibility',J>.865?'visible':'hidden'); sonYaz(); yz(jKo,'opacity',(.88*(1-f)).toFixed(3));
    yz(jU,'transform',`translate3d(0,${(-100+8*f).toFixed(3)}%,0)`); yz(jA,'transform',`translate3d(0,${(100-(VW<860?32:27)*f).toFixed(3)}%,0)`); yz(sonKat,'transform',`scale(${(1.14-.14*yum(ara(J,.3,1))).toFixed(5)})`);
  }
  // aynı anda yalnız TEK video oynar: ekranın ortasındaki bölümünki
  { const m=y+VH*.5, ic=o=>m>=o.t&&m<o.t+o.h, id=otoP?'':(bolumler.find(ic)||{}).id; tekOynat(id==='sabah'&&ic(O.uclu)?ucV[ucAcik]:id==='sahneler'&&acikAdim===0?$siteV:id==='gosterim'&&(VW<=860||G>.62)?$cinar:id==='kariyer'?$kariyer:null) }
  // üst çubuk
  if(Math.abs(y-sonY)>6){ust.classList.toggle('gizli',y>sonY&&y>VH*.5&&!otoP);sonY=y}
  ust.classList.toggle('sinema',!!(otoP||kartT));
  { const b=bolumler.find(s=>y+30>=s.t&&y+30<s.t+s.h)||(y>VH?{id:'alt'}:bolumler[0]), us=y+30>=O.uclu.t&&y+30<O.uclu.t+O.uclu.h, id=us?'uclu':b.id;
    ust.classList.toggle('koyu',['sabah','sahneler'].includes(id)||(id==='film'&&P>.895)); const ub={uclu:'linear-gradient(rgba(8,18,16,.9),rgba(8,18,16,.66) 62%,transparent)',kariyer:'var(--gece)',film:sabahUst(y)?'var(--gun)':'transparent',alt:'var(--gece)',jenerik:J>.72&&y<O.jen.t+O.jen.h-VH+8?'linear-gradient(rgba(8,18,16,.88),rgba(8,18,16,.6) 60%,transparent)':'var(--gece)',gise:'var(--gece)',gosterim:'var(--defne)'}[id]||'var(--gun)'; if(ust._ub!==ub){ust._ub=ub;ust.style.setProperty('--ub',ub)} }
  { const o=bolumler.find(b=>y+VH*.8>=b.t&&y+VH*.8<b.t+b.h), id=o?o.id:'alt'; yuzen.classList.toggle('var',!otoP&&!kartT&&['sabah','sahneler','gosterim','alt'].includes(id)) }
  sesAyar(dt); requestAnimationFrame(kare);
}
const sabahUst=y=>{const s=bolumler.find(b=>b.id==='sabah');return s&&y+150>=s.t};   // başlık logonun altına girmeden çubuk dolsun
function klipYukle(v){if(v._y)return;v._y=1;v.poster=`${K}clips/${v.dataset.klip}.webp`;v.src=`${K}clips/${v.dataset.klip+(DIK.matches&&!('tek' in v.dataset)?'-m':'')}.mp4`;v.load()}
const $siteV=$('#sitevid'),$cinar=$('[data-klip=cinar]'),$kariyer=$('[data-klip=kariyer]'); let ucAcik=0,oynayan=null;
function tekOynat(v){if(v===oynayan)return;if(oynayan)oynayan.pause();oynayan=v;if(v&&!AZ){if(v!==$siteV)klipYukle(v);if(v.src)v.play().catch(()=>{})}}
const adimlar=$$('#adimlar li'),katlar=$$('#ekran .kat'); let acikAdim=-1;
function adimAc(i){if(i===acikAdim)return;acikAdim=i;adimlar.forEach((l,n)=>{l.classList.toggle('acik',n===i);l.classList.toggle('gecti',n<i)});katlar.forEach((l,n)=>l.classList.toggle('acik',n===i));if(i===1)yazmaBasla()}
adimAc(0);
const go=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting)adimAc(adimlar.indexOf(e.target))}),{rootMargin:innerWidth>860?'-50% 0px -49% 0px':'-72% 0px -26% 0px'});
adimlar.forEach(l=>go.observe(l));
serit.addEventListener('focusin',e=>{if(innerWidth<=860)return;const a=e.target.closest('.afis');if(!a)return;const m=serit.scrollWidth-innerWidth,x=kis(a.offsetLeft-innerWidth*.3,0,m);scrollTo(0,O.gos.t+(O.gos.h-VH)*x/m)});

/* klipler: iki ekran önceden indir, yalnız ekrandayken oynat */
const yk=new IntersectionObserver(l=>l.forEach(e=>{if(e.isIntersecting){klipYukle(e.target);yk.unobserve(e.target)}}),{rootMargin:innerWidth<900?'90% 0px':'200% 0px'});
ONCE.forEach(v=>yk.observe(v));

/* film inince, boş anlarda aşağıdaki her şeyi sırayla ısıt: görsel çözülür, video kod çözücüsü açılır; kaydırırken iş kalmaz */
let isindi=false;
async function isit(){
  if(isindi)return; isindi=true; const bos=()=>new Promise(r=>(window.requestIdleCallback||(f=>setTimeout(f,60)))(r,{timeout:900})), masa=innerWidth>=900;
  if(!masa)await new Promise(r=>{const f=()=>{if(scrollY>O.film.h*.6){removeEventListener('scroll',f);r()}};addEventListener('scroll',f,{passive:true});f()});   // telefonda, ziyaretçi filmi geçmeden veri harcama
  for(const u of new Set(Object.values(SEK).flatMap(k=>k.g))){await bos();const i=new Image();i.src=`${K}img/${u}.webp`;(isit.k||(isit.k=[])).push(i);await i.decode().catch(()=>{})}
  for(const i of $$('main img')){i.loading='eager';await bos();await i.decode().catch(()=>{})}
  if(AZ||!masa)return;
  for(const v of [$siteV,...ONCE]){ await bos(); if(v!==$siteV)klipYukle(v);else{v.preload='auto';v.load()} if(masa&&v!==oynayan){ await new Promise(r=>{v.readyState>2?r():(v.addEventListener('canplay',r,{once:true}),setTimeout(r,4000))}); if(v!==oynayan){await v.play().catch(()=>{}); await new Promise(r=>setTimeout(r,120)); if(v!==oynayan)v.pause()} } }
}
/* ---------- filmi başlat ---------- */
let otoP=null,kartT=0,oncekiP=0;
const arka=a=>{$$('main>section:not(#film),footer').forEach(e=>e.inert=a)};
function durdur(){ if(!otoP)return; otoP=null; arka(false); if(!vid.paused)vid.pause(); vid.playbackRate=1; const p=tdenP(vid.currentTime); P=p; scrollTo({top:O.film.t+p*(O.film.h-VH),behavior:'instant'}); perde.classList.remove('tam') }
function bitir(){ otoP=null; arka(false); vid.pause(); P=1; scrollTo({top:O.film.t+O.film.h-VH,behavior:'instant'}); perde.classList.remove('tam'); const y0=O.film.t+O.film.h-VH,y1=$('#sabah').getBoundingClientRect().top+scrollY,t0=performance.now(); kayT=1; (function kay(n){if(!kayT)return;const u=kis((n-t0)/1500),e=u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2;scrollTo(0,y0+(y1-y0)*e);if(u<1)requestAnimationFrame(kay);else{kayT=0;yenile()}})(t0) }
/* telefon (düşük güç modu gibi) kendiliğinden oynatmaya izin vermezse tek dokunuş iste */
function dokunIste(){ if(!otoP)return; otoP=null; arka(false); perde.classList.remove('tam'); const k=$('#kart'); k.classList.remove('cik','oyna'); k.classList.add('bekle'); $('#kart i').textContent='Dokun, film başlasın.';
  const ac=e=>{ e.preventDefault(); k.removeEventListener('touchend',ac); k.removeEventListener('click',ac); $('#kart i').textContent=''; k.classList.remove('bekle'); k.classList.add('cik'); scrollTo(0,O.film.t); P=ZB; oto(1) };
  k.addEventListener('touchend',ac); k.addEventListener('click',ac) }
function oto(dokundu){
  otoP=1; arka(true); perde.classList.add('tam'); vid.pause(); vid.playbackRate=1; if(vid.currentTime>.05)vid.currentTime=0;
  let sonT=-1,sonZ=performance.now(),durt=0;
  const bas=()=>{ vid.play().catch(e=>{ if(e.name==='NotAllowedError'&&!dokundu)dokunIste(); else if(e.name!=='AbortError'&&otoP)bitir() }); (function izle(){ if(!otoP)return;
      const n=performance.now(); if(vid.currentTime!==sonT||document.hidden){sonT=vid.currentTime;sonZ=n;if(durt&&sonT>durt+.3)durt=0} else if(n-sonZ>1100&&!durt&&vid.readyState>1){durt=sonT+.04;vid.pause();vid.currentTime=durt;vid.play().catch(()=>{});sonT=durt;sonZ=n} else if(n-sonZ>(vid.readyState>1?5000:9000)){bitir();return}
      if(vid.ended||vid.currentTime>=sure-.03){bitir();return}
      requestAnimationFrame(izle) })() };
  if(vid.currentTime<=.05)bas(); else { let b=0; const o=()=>{if(!b){b=1;bas()}}; vid.addEventListener('seeked',o,{once:true}); setTimeout(o,700) }
}
let kayT=0;
const birak=()=>{ if(yaziyor){const v=$('#ad').value.trim();yazBitir();$('#ad').blur();if(v&&v!==ad)adYaz(v)} kayT=0; durdur(); if(kartT){clearTimeout(kartT);kartT=0;bekleyen=null;$('#kart').classList.remove('oyna');$('#gec').hidden=true} $('#kart').classList.remove('bekle') };
addEventListener('wheel',birak,{passive:true});
let dokY=0; addEventListener('touchstart',e=>{dokY=e.touches[0].clientY},{passive:true}); addEventListener('touchmove',e=>{if(Math.abs(e.touches[0].clientY-dokY)>12)birak()},{passive:true});
addEventListener('keydown',e=>{if(['ArrowDown','ArrowUp','PageDown','PageUp','Home','End',' ','Escape'].includes(e.key)&&!(e.key!=='Escape'&&e.target.closest&&e.target.closest('a,button,input')))birak()});
$('#form').addEventListener('submit',e=>{
  e.preventDefault(); const g=$('#ad'); g.blur(); yazBitir(); scrollTo({top:0,behavior:'instant'}); adYaz(g.value); filmIste();
  if(AZ){scrollTo(0,O.film.t+(O.film.h-VH)*tdenP(9.5));return}
  const k=$('#kart'),bek=$('#kart i'); k.classList.remove('oyna','cik','bekle'); void k.offsetWidth; k.classList.add('oyna'); sesBaslat(true); kilitAc();
  kartT=setTimeout(()=>{ const git=()=>{kartT=0;bek.textContent='';$('#gec').hidden=true;scrollTo(0,O.film.t);P=ZB;oto();k.classList.add('cik');k.classList.remove('oyna')};
    if(hazir)git(); else {bekleyen=git;const bas0=performance.now(); (function yz(){if(!bekleyen)return; if(performance.now()-bas0>5000)$('#gec').hidden=false;bek.textContent=`Film yükleniyor, %${Math.round(yuklenen*100)}`;setTimeout(yz,200)})()} },2100);
});

$('#gec').addEventListener('click',()=>{ bekleyen=null; kartT=0; $('#gec').hidden=true; $('#kart i').textContent=''; $('#kart').classList.remove('oyna'); $('#kart').classList.add('cik'); bitir() });

/* ---------- ses ---------- */
const mu=$('#muzik'),ya=$('#yagmur'),sesD=$('#ses'); let sesAcik=false;
let ac_=null,gM,gY,hedefM=0,hedefY=0;
function sesBaslat(ac){sesAcik=ac;sesD.setAttribute('aria-pressed',ac);sesD.setAttribute('aria-label',ac?'Sesi kapat':'Sesi aç');$('span',sesD).textContent=ac?'Sesi kapat':'Sesi aç';
  if(!ac){mu.pause();ya.pause();return}
  try{ if(!ac_){const A=window.AudioContext||window.webkitAudioContext;ac_=new A();gM=ac_.createGain();gY=ac_.createGain();gM.gain.value=gY.gain.value=0;ac_.createMediaElementSource(mu).connect(gM).connect(ac_.destination);ac_.createMediaElementSource(ya).connect(gY).connect(ac_.destination)} ac_.resume() }catch(e){}
  Promise.all([mu.play(),ya.play()]).catch(()=>{if(mu.paused)sesBaslat(false)})}
addEventListener('visibilitychange',()=>{if(document.hidden){mu.pause();ya.pause();if(otoP)vid.pause()}else{if(sesAcik){mu.play().catch(()=>{});ya.play().catch(()=>{})}if(otoP)vid.play().catch(durdur)}});
sesD.addEventListener('click',()=>sesBaslat(!sesAcik));
function sesAyar(){if(!sesAcik)return;const g=ara(P,.35,.97),hy=.5*(1-g),hm=.18+.42*g; if(gM){gY.gain.value+=(hy-gY.gain.value)*.03;gM.gain.value+=(hm-gM.gain.value)*.03}else{ya.volume=kis(ya.volume+(hy-ya.volume)*.03);mu.volume=kis(mu.volume+(hm-mu.volume)*.03)}}

/* ---------- menü ---------- */
const mAc=$('#menuac'), mPan=$('#menu');
function menuYaz(a){ mPan.hidden=!a; mAc.setAttribute('aria-expanded',a); $('span',mAc).textContent=a?'Kapat':'Menü'; document.documentElement.classList.toggle('menude',a); if(a){birak();$('a',mPan).focus({preventScroll:true})} }
mAc.addEventListener('click',()=>menuYaz(mPan.hidden));
addEventListener('keydown',e=>{ if(mPan.hidden)return; if(e.key==='Escape'){menuYaz(false);mAc.focus()} if(e.key==='Tab'){const l=[mAc,...$$('a',mPan)],i=l.indexOf(document.activeElement); if(e.shiftKey&&i<=0){e.preventDefault();l[l.length-1].focus()}else if(!e.shiftKey&&i===l.length-1){e.preventDefault();l[0].focus()}} });
mPan.addEventListener('click',e=>{if(e.target.closest('a'))menuYaz(false)}); addEventListener('pageshow',()=>menuYaz(false)); addEventListener('resize',()=>{if(innerWidth>1000&&!mPan.hidden)menuYaz(false)});

/* ---------- başlat ---------- */
function yukseklik(){ gos.style.height=innerWidth>860?`calc(${serit.scrollWidth-innerWidth}px + 100svh)`:'' }
let sonW=0,sonH=0;
function yenile(){ if(innerWidth===sonW&&Math.abs(innerHeight-sonH)<120&&innerWidth<900)return olc(); sonW=innerWidth;sonH=innerHeight; boyut();yukseklik();adBas();hepsiniSigdir() }
document.body.classList.add('acilmamis');
olc(); adYaz(ad); if(ad!==VARSAYILAN)$('#ad').value=ad;
yenile(); ilkKare().catch(()=>{});
let filmIstendi=false; const filmIste=()=>{ if(filmIstendi)return; filmIstendi=true; filmAl().catch(()=>{}) };
const tasarruf=!!(navigator.connection&&(navigator.connection.saveData||/2g|3g/.test(navigator.connection.effectiveType||'')));
if(!tasarruf){ const sonra=()=>(window.requestIdleCallback||(f=>setTimeout(f,300)))(filmIste,{timeout:1500}); document.readyState==='complete'?sonra():addEventListener('load',sonra) }
for(const t of ['pointerdown','keydown','wheel','touchstart'])addEventListener(t,filmIste,{once:true,passive:true});
addEventListener('resize',yenile); new ResizeObserver(()=>olc()).observe(document.body);
const perdeAc=()=>setTimeout(()=>{if(!document.body.classList.contains('acilmamis'))return;document.body.classList.remove('acilmamis');perdeT=performance.now();if(AZ)ac0=.08,perdeT=null},AZ?0:200);
Promise.all([document.fonts.load('700 100px Archivo'),document.fonts.ready]).then(()=>{sonW=0;yenile();perdeAc()}); setTimeout(perdeAc,2500);
requestAnimationFrame(kare);
/* ?ad=Mavi Fincan ile gelen bağlantı: film o adla kendiliğinden başlar (müşteriye kendi filmini göndermek için) */
{ const q=new URLSearchParams(location.search).get('ad'); if(q&&q.trim()){ $('#ad').value=[...q.trim()].slice(0,40).join(''); adYaz(q); if(!location.hash)setTimeout(()=>{if(scrollY<40&&!otoP&&!kartT)$('#form').requestSubmit()},1500) } }
}
