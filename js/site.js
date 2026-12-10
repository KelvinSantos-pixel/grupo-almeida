/* ===== Ajuste aqui ===== */
const WA  = '5531984467200';   // (31) 98446-7200
const WA2 = '5531991224323';   // (31) 99122-4323
/* ======================= */

const B = '';

/* textos das duas línguas */
const TXT = {en: {
  waMsg: 'Hello! I found you on the Grupo Almeida website.',
  pause: 'Pause video', play: 'Play video', pauseL: 'Pause background video', playL: 'Play background video',
  menuOpen: 'Open menu', menuClose: 'Close menu', railPause: 'Pause photos', railPlay: 'Play photos',
  nfErr: 'Enter the invoice number.', of: 'of', bigger: 'view larger',
  tags: {agro:'Agribusiness', ind:'Industry', indiv:'Oversized', munck:'Crane & container'},
  fotos: [
    ['Tractors on a trailer', 'Four tractors strapped down, from Lins/SP to Nova Viçosa/BA.'],
    ['Farm implements', 'Implements on the trailer, from Nova Alvorada do Sul/MS to São Mateus/ES.'],
    ['Steel structures', 'Large steel structures, from Nova Bassano/RS to São Paulo/SP.'],
    ['Containers with crane truck', 'Containers lifted by crane truck. On one job, 8 units went to the countryside of Vila Bela da Santíssima Trindade/MT, after 90 km of dirt road.'],
    ['Industrial coils', 'Wrapped coils strapped on a trailer, leaving the customer\'s warehouse.'],
    ['Box truck loading', 'Bags loaded by forklift into a box truck, protected from the weather.'],
    ['Special cargo', 'Special cargo on a lowboy, from Várzea Grande/MT to Recife/PE.'],
    ['Industrial tank', 'Large tank on a trailer, with tie-downs and signage.'],
    ['Trailer in the yard', 'Farm implements ready for the trip.'],
    ['Big bags', 'Big bags on a trailer, industrial bulk cargo.'],
    ['Timber', 'Timber load strapped on a truck.'],
    ['Crane unloading', 'Large-diameter pipes unloaded by crane truck right at the job site.'],
    ['Container on the farm', 'Container placed by crane truck on a dirt yard.'],
    ['Long pieces', 'Steel structures strapped to travel safely.'],
    ['B-double box trailer', 'B-double with a closed box for dry cargo on long trips.'],
    ['Tarped load', 'Load covered with a tarp and strapped, protected from rain.']
  ],
  rotas: {
    ba: ['Tractors, machinery and supplies', 'Jul 2025', 'Four tractors on a single trailer, from inland São Paulo to the far south of Bahia.'],
    rs: ['Steel structures', 'Jul 2026', 'Large steel structures, strapped down to cross the South to São Paulo.'],
    es: ['Farm implements', 'May 2025', 'From Mato Grosso do Sul to Espírito Santo, across Minas Gerais. Agribusiness never stops.'],
    pe: ['Special cargo on a lowboy', 'Jul 2025', 'Special cargo from the Midwest to the coast of Pernambuco.'],
    mt: ['Countryside, 90 km of dirt road', 'Jun 2024', '8 containers delivered in the countryside, after 90 km of dirt road, and placed by crane truck.', '8 containers']
  },
  stops: [
    ['Planning', 'The team studies the cargo, the route and access at the destination, and picks the right vehicle and tie-down.'],
    ['Pickup', 'Pickup is scheduled at the customer\'s address, in town or on the farm.'],
    ['Loading', 'The cargo is positioned and strapped to travel firm. For large pieces, the crane truck loads on site.'],
    ['On the road', 'The cargo follows the agreed route, supported by our bases in Curitiba, Salvador and Manaus on long trips. The customer tracks it with the invoice number.'],
    ['Delivery', 'The cargo arrives and is unloaded as agreed, checked on the spot.']
  ],
  vals: ['Doing the right thing, with clarity about what is agreed with each customer.', 'Keeping our promises and caring for the cargo as if it were ours.', 'Respect for people, for the roads and for the communities we pass through.', 'Long-term relationships with customers, drivers and partners.']
}, pt: {
  waMsg: 'Olá! Vim pelo site do Grupo Almeida.',
  pause: 'Pausar vídeo', play: 'Ver vídeo', pauseL: 'Pausar o vídeo de fundo', playL: 'Tocar o vídeo de fundo',
  menuOpen: 'Abrir menu', menuClose: 'Fechar menu', railPause: 'Pausar as fotos', railPlay: 'Girar as fotos',
  nfErr: 'Digite o número da nota fiscal.', of: 'de', bigger: 'ver maior',
  tags: {agro:'Agro', ind:'Indústria', indiv:'Indivisível', munck:'Munck e contêiner'},
  fotos: [
    ['Tratores em carreta', 'Quatro tratores amarrados com cinta, de Lins/SP para Nova Viçosa/BA.'],
    ['Implementos agrícolas', 'Implementos na carreta, de Nova Alvorada do Sul/MS para São Mateus/ES.'],
    ['Estruturas metálicas', 'Estruturas metálicas grandes, de Nova Bassano/RS para São Paulo/SP.'],
    ['Contêineres com munck', 'Contêineres içados com munck. Numa das entregas, 8 unidades foram para a zona rural de Vila Bela da Santíssima Trindade/MT, com 90 km de estrada de terra.'],
    ['Bobinas industriais', 'Bobinas embaladas e amarradas em carreta, saindo do galpão do cliente.'],
    ['Carregamento em baú', 'Sacarias carregadas com empilhadeira em caminhão baú, protegidas do tempo.'],
    ['Carga especial', 'Carga especial em prancha, de Várzea Grande/MT para Recife/PE.'],
    ['Tanque industrial', 'Tanque de grande porte em carreta, com amarração e sinalização.'],
    ['Carreta no pátio', 'Implementos agrícolas prontos para a viagem.'],
    ['Big bags', 'Big bags em carreta, carga industrial a granel.'],
    ['Madeira', 'Carga de madeira amarrada em caminhão.'],
    ['Descarga com munck', 'Tubos de grande diâmetro descarregados com munck direto na obra.'],
    ['Contêiner na fazenda', 'Contêiner posicionado com munck em terreno de chão batido.'],
    ['Peças longas', 'Estruturas metálicas amarradas para viajar seguras.'],
    ['Bitrem baú', 'Conjunto bitrem com baú fechado para carga seca em viagens longas.'],
    ['Carga enlonada', 'Carga coberta com lona e amarrada, protegida da chuva.']
  ],
  rotas: {
    ba: ['Tratores, máquinas e insumos', 'jul/2025', 'Quatro tratores numa carreta só, do interior de São Paulo ao extremo sul da Bahia.'],
    rs: ['Estruturas metálicas', 'jul/2026', 'Estruturas metálicas grandes, amarradas para atravessar o Sul até São Paulo.'],
    es: ['Implementos agrícolas', 'mai/2025', 'Do Mato Grosso do Sul ao Espírito Santo, cruzando Minas. O agro não para.'],
    pe: ['Carga especial em prancha', 'jul/2025', 'Carga especial do Centro-Oeste até o litoral de Pernambuco.'],
    mt: ['Zona rural, 90 km de terra', 'jun/2024', '8 contêineres entregues em zona rural, depois de 90 km de estrada de terra, e posicionados com munck.', '8 contêineres']
  },
  stops: [
    ['Planejamento', 'A equipe entende a carga, a rota e o acesso no destino, e define o veículo e a amarração certos.'],
    ['Coleta', 'A coleta é agendada no endereço do cliente, na cidade ou na fazenda.'],
    ['Carregamento', 'A carga é posicionada e amarrada para viajar firme. Para peças grandes, o munck carrega no local.'],
    ['Na estrada', 'A carga segue a rota combinada, com apoio das bases em Curitiba, Salvador e Manaus nas viagens longas. O cliente acompanha pelo rastreio com o número da nota fiscal.'],
    ['Entrega', 'A carga chega ao destino e é descarregada como combinado, com conferência na hora.']
  ],
  vals: ['Fazer o certo, com clareza no que é combinado com cada cliente.', 'Cumprir o que foi prometido e cuidar da carga como se fosse nossa.', 'Respeito às pessoas, às estradas e às comunidades por onde a gente passa.', 'Relação de longo prazo com clientes, motoristas e parceiros.']
}};
let T = TXT.pt;

/* foto do texto em português antes de qualquer mudança, para poder voltar */
const I18N = window.I18N_EN;
const TEXTNODES = (() => { const out = [], w = document.createTreeWalker(document.documentElement, NodeFilter.SHOW_TEXT, {acceptNode: n => (n.parentElement.closest('script,style') || !n.nodeValue.trim()) ? NodeFilter.FILTER_REJECT : NodeFilter.FILTER_ACCEPT}); while (w.nextNode()) out.push(w.currentNode); return out; })();
const PT_TEXT = TEXTNODES.map(n => n.nodeValue);
const ELS = [...document.querySelectorAll('*')];
const PT_ATTR = I18N ? ELS.map(e => I18N.attrs.map(a => e.getAttribute(a))) : [];
const I18N_OK = !!I18N && TEXTNODES.length === I18N.n && ELS.length >= I18N.attr.length;
if (I18N && !I18N_OK) console.warn('i18n: estrutura mudou, rode docs/build_i18n.py', TEXTNODES.length, I18N.n);

const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
const wa = (msg, n) => `https://wa.me/${n == 2 ? WA2 : WA}?text=${encodeURIComponent(msg)}`;
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
const bindWa = () => $$('.wa-link').forEach(a => { a.href = wa(a.dataset.msg || T.waMsg, a.dataset.num); a.target = '_blank'; a.rel = 'noopener'; });
bindWa();
$('#ano').textContent = new Date().getFullYear();

/* cabeçalho, menu, vídeo */
const hdr = $('header'), mbar = $('#mbar');
const onScroll = () => { hdr.classList.toggle('scrolled', scrollY > 30); mbar.classList.toggle('show', scrollY > innerHeight * .6); };
addEventListener('scroll', onScroll, {passive:true}); onScroll();
const burger = $('.burger'), menu = $('#menu');
const setMenu = open => { menu.classList.toggle('open', open); burger.classList.toggle('open', open); burger.setAttribute('aria-expanded', open); burger.setAttribute('aria-label', open ? T.menuClose : T.menuOpen); document.body.style.overflow = open ? 'hidden' : ''; };
burger.addEventListener('click', () => setMenu(!menu.classList.contains('open')));
menu.addEventListener('click', e => { if (e.target.closest('a')) setMenu(false); });

const vid = $('#hero-v'), vt = $('#vtoggle');
const setVid = play => { play ? vid.play().catch(() => {}) : vid.pause(); vt.querySelector('use').setAttribute('href', play ? '#i-pause' : '#i-play'); vt.querySelector('span').textContent = play ? T.pause : T.play; vt.setAttribute('aria-label', play ? T.pauseL : T.playL); };
setVid(!reduce);
vt.addEventListener('click', () => setVid(vid.paused));

/* abas */
$$('[role=tablist]').forEach(list => {
  const btns = [...list.querySelectorAll('[role=tab]')];
  const pick = (b, focus) => { btns.forEach(x => { const on = x === b; x.setAttribute('aria-selected', on); x.tabIndex = on ? 0 : -1; document.getElementById(x.getAttribute('aria-controls')).hidden = !on; }); if (focus) b.focus(); };
  btns.forEach((b, i) => {
    b.addEventListener('click', () => pick(b));
    b.addEventListener('keydown', e => { const d = {ArrowRight:1, ArrowLeft:-1}[e.key]; if (d) { e.preventDefault(); pick(btns[(i + d + btns.length) % btns.length], true); } });
  });
});

/* rastreio */
$('#track-form').addEventListener('submit', e => {
  const i = $('#t-nf'), v = i.value.replace(/\D/g, '');
  if (!v) { e.preventDefault(); $('#t-err').textContent = T.nfErr; i.setAttribute('aria-invalid', 'true'); i.focus(); return; }
  i.value = v; i.removeAttribute('aria-invalid'); $('#t-err').textContent = '';
});

/* galeria */
const IMGS = [['hero-tratores','agro'],['agro-implementos','agro'],['estrutura-rs','indiv'],['conteiner-rural','munck'],['bobinas','ind'],['bau-carga','ind'],['prancha-pe','indiv'],['hero-tanque','indiv'],['agro-implementos-2','agro'],['bigbags','ind'],['madeira','ind'],['munck-tubos','munck'],['conteiner-rural-2','munck'],['estrutura-rs-2','indiv'],['bitrem','ind'],['lona','ind']];
let FOTOS;
const rail = $('#rail');
const renderRail = () => { FOTOS = IMGS.map(([img, f], i) => [img, f, ...T.fotos[i]]); const pb = $('.filters [aria-pressed="true"]'); const fil = pb ? pb.dataset.f : ''; rail.innerHTML = FOTOS.map(([img, f, t, d], i) => `<button type="button" class="shot" data-i="${i}" data-f="${f}" aria-label="${t}: ${T.bigger}"><img src="${B}img/${img}.webp" alt="${d}" loading="lazy"><span class="tag">${T.tags[f]}</span><span class="cap"><b>${t}</b>${d.split('.')[0].slice(0, 64)}</span></button>`).join(''); $$('.shot').forEach(s => s.hidden = !!fil && s.dataset.f !== fil); };
renderRail();
const lb = $('#lb'); let lbI = 0;
const visiveis = () => $$('.shot').filter(s => !s.hidden).map(s => +s.dataset.i);
const lbShow = i => { lbI = i; const [img, , t, d] = FOTOS[i]; $('#lb-img').src = `${B}img/${img}.webp`; $('#lb-img').alt = d; $('#lb-t').textContent = t; $('#lb-d').textContent = d; const v = visiveis(); $('#lb-n').textContent = `${v.indexOf(i) + 1} ${T.of} ${v.length}`; };
const lbStep = d => { const v = visiveis(); lbShow(v[(v.indexOf(lbI) + d + v.length) % v.length]); };
rail.addEventListener('click', e => { const s = e.target.closest('.shot'); if (!s) return; lbShow(+s.dataset.i); lb.showModal(); });
$('#lb-prev').addEventListener('click', () => lbStep(-1));
$('#lb-next').addEventListener('click', () => lbStep(1));
lb.addEventListener('keydown', e => { if (e.key === 'ArrowRight') lbStep(1); if (e.key === 'ArrowLeft') lbStep(-1); });
$('#lb-x').addEventListener('click', () => lb.close());
lb.addEventListener('click', e => { if (e.target === lb) lb.close(); });
$$('.filters button').forEach(b => b.addEventListener('click', () => {
  $$('.filters button').forEach(x => x.setAttribute('aria-pressed', x === b));
  $$('.shot').forEach(s => s.hidden = !!b.dataset.f && s.dataset.f !== b.dataset.f);
  rail.scrollTo({left: 0, behavior: reduce ? 'auto' : 'smooth'});
}));
const railStep = () => Math.min(rail.clientWidth * .8, 760);
$('#rail-prev').addEventListener('click', () => rail.scrollBy({left: -railStep(), behavior: reduce ? 'auto' : 'smooth'}));
$('#rail-next').addEventListener('click', () => rail.scrollBy({left: railStep(), behavior: reduce ? 'auto' : 'smooth'}));

/* galeria girando sozinha: para com o mouse em cima, com foco, com toque, com a foto aberta,
   fora da tela e com "reduzir movimento"; o botão do meio pausa de vez */
const rp = $('#rail-play');
let railOn = !reduce, railHold = false, railSeen = false, railIdle = 0;
const setRailPlay = () => { rp.querySelector('use').setAttribute('href', railOn ? '#i-pause' : '#i-play'); rp.setAttribute('aria-label', railOn ? T.railPause : T.railPlay); rp.setAttribute('aria-pressed', !railOn); };
setRailPlay();
rp.addEventListener('click', () => { railOn = !railOn; setRailPlay(); });
const railSec = $('#frota');
railSec.addEventListener('mouseenter', () => railHold = true);
railSec.addEventListener('mouseleave', () => railHold = false);
railSec.addEventListener('focusin', () => railHold = true);
railSec.addEventListener('focusout', () => railHold = false);
rail.addEventListener('pointerdown', () => railIdle = Date.now() + 8000);
/* arrastar com o mouse (no celular o dedo já desliza) */
let drag = null, dragged = false;
rail.addEventListener('pointerdown', e => { if (e.pointerType !== 'mouse' || e.button !== 0) return; drag = {x: e.clientX, left: rail.scrollLeft}; dragged = false; });
addEventListener('pointermove', e => {
  if (!drag) return;
  const dx = e.clientX - drag.x;
  if (!dragged && Math.abs(dx) > 6) { dragged = true; rail.classList.add('dragging'); }
  if (dragged) { rail.scrollLeft = drag.left - dx; railIdle = Date.now() + 8000; }
});
addEventListener('pointerup', () => { if (!drag) return; drag = null; rail.classList.remove('dragging'); });
rail.addEventListener('click', e => { if (dragged) { e.stopPropagation(); e.preventDefault(); dragged = false; } }, true);
rail.addEventListener('dragstart', e => e.preventDefault());
rail.addEventListener('touchstart', () => railIdle = Date.now() + 8000, {passive:true});
rail.addEventListener('keydown', e => { const d = {ArrowRight:1, ArrowLeft:-1}[e.key]; if (d) { e.preventDefault(); rail.scrollBy({left: d * railStep(), behavior: reduce ? 'auto' : 'smooth'}); railIdle = Date.now() + 8000; } });
rail.addEventListener('wheel', () => railIdle = Date.now() + 8000, {passive:true});
new IntersectionObserver(es => railSeen = es[0].isIntersecting, {threshold:.3}).observe(rail);
setInterval(() => {
  if (!railOn || railHold || !railSeen || lb.open || document.hidden || Date.now() < railIdle) return;
  const card = rail.querySelector('.shot:not([hidden])'); if (!card) return;
  const step = card.offsetWidth + 16;
  if (rail.scrollLeft + rail.clientWidth >= rail.scrollWidth - 8) rail.scrollTo({left: 0, behavior: 'smooth'});
  else rail.scrollBy({left: step, behavior: 'smooth'});
}, 3200);

/* mapa de rotas */
const P = ([lon, lat]) => [((lon + 75) * 11 + 12).toFixed(1), ((6 - lat) * 11 + 12).toFixed(1)];
const BR = [[-73.9,-7.3],[-72.9,-9.4],[-70.5,-11],[-68.7,-11.1],[-65.4,-9.8],[-64.4,-12.4],[-61,-13.5],[-60.2,-15.1],[-58.3,-16.3],[-58.2,-19.8],[-57.8,-22.1],[-55.7,-22.6],[-54.6,-25.6],[-53.7,-26.3],[-55.8,-28.2],[-57.6,-30.2],[-56,-31],[-53.4,-33.7],[-52.1,-32.1],[-50.7,-30.4],[-48.6,-28.5],[-48.5,-26],[-47.9,-25],[-46.3,-24],[-44.7,-23.3],[-42,-22.9],[-41,-22],[-40.3,-20.3],[-39.7,-19],[-39,-17.5],[-39,-14.5],[-38.5,-13],[-37,-11],[-35.2,-9],[-34.8,-7.2],[-35.2,-5.5],[-37.2,-4.8],[-38.5,-3.7],[-41,-2.9],[-44.3,-2.5],[-48.5,-1],[-50,0],[-51.2,4.4],[-52.5,2.3],[-54.5,2.3],[-56.5,1.9],[-58.5,1.3],[-59.8,2.4],[-60,5.2],[-61.3,4.5],[-62.8,3.6],[-64.1,3.9],[-64.8,2],[-66.9,1.2],[-67.8,2],[-69.5,1.1],[-69.4,-1.1],[-69.9,-4.3],[-72.9,-5.1]];
const BASES = [['Contagem', [-44.05,-19.93], 'hq'], ['Curitiba', [-49.27,-25.43]], ['Salvador', [-38.5,-12.97]], ['Manaus', [-60.02,-3.12]]];
const ROTAS0 = [
  {id:'ba', de:'Lins/SP', para:'Nova Viçosa/BA', a:[-49.75,-21.67], b:[-39.37,-17.89], img:'hero-tratores'},
  {id:'rs', de:'Nova Bassano/RS', para:'São Paulo/SP', a:[-51.7,-28.73], b:[-46.63,-23.55], img:'estrutura-rs'},
  {id:'es', de:'Nova Alvorada do Sul/MS', para:'São Mateus/ES', a:[-54.38,-21.46], b:[-39.86,-18.72], img:'agro-implementos'},
  {id:'pe', de:'Várzea Grande/MT', para:'Recife/PE', a:[-56.13,-15.65], b:[-34.9,-8.05], img:'prancha-pe'},
  {id:'mt', de:'', para:'Vila Bela da S. Trindade/MT', a:null, b:[-59.95,-15], img:'conteiner-rural'}
];
let ROTAS, rotaAtual = 'ba';
const mkRotas = () => { ROTAS = ROTAS0.map(r => { const [carga, q, txt, de] = T.rotas[r.id]; return {...r, carga, q, txt, de: de || r.de}; }); };
mkRotas();
const NS = 'http://www.w3.org/2000/svg', map = $('#map');
const el = (tag, attrs, parent = map) => { const n = document.createElementNS(NS, tag); for (const k in attrs) n.setAttribute(k, attrs[k]); parent.appendChild(n); return n; };
el('polygon', {points: BR.map(p => P(p).join(',')).join(' '), class:'br'});
const routeEls = {};
ROTAS.forEach(r => {
  const b = P(r.b);
  if (r.a) {
    const a = P(r.a), mx = (+a[0] + +b[0]) / 2, my = (+a[1] + +b[1]) / 2, dx = b[0] - a[0], dy = b[1] - a[1];
    routeEls[r.id] = el('path', {d:`M${a[0]},${a[1]} Q${mx - dy * .25},${my + dx * .25} ${b[0]},${b[1]}`, class:'rpath'});
    el('circle', {cx:a[0], cy:a[1], r:4, class:'pt'});
  }
  el('circle', {cx:b[0], cy:b[1], r:4, class:'pt'});
});
BASES.forEach(([n, c, k]) => {
  const [x, y] = P(c);
  if (k) { el('circle', {cx:x, cy:y, r:9, fill:'#1f6bd6', class:'pulse'}); el('circle', {cx:x, cy:y, r:7, class:'hq'}); }
  else el('circle', {cx:x, cy:y, r:6, class:'base'});
  el('text', {x: +x + 11, y: +y + 4, class:'lbl'}).textContent = n;
});
const labels = el('g', {});
const renderRotas = () => { $('#rt-list').innerHTML = ROTAS.map(r => `<button type="button" class="rt-btn" aria-pressed="false" data-id="${r.id}"><b>${r.de} → ${r.para}</b><small>${r.carga}</small><span class="when">${r.q}</span></button>`).join(''); };
renderRotas();
function pickRota(id, draw = true){
  rotaAtual = id;
  const r = ROTAS.find(x => x.id === id);
  $$('.rt-btn').forEach(b => b.setAttribute('aria-pressed', b.dataset.id === id));
  Object.entries(routeEls).forEach(([k, p]) => { p.classList.toggle('on', k === id); p.classList.remove('draw'); });
  const p = routeEls[id];
  if (p && !reduce && draw) { p.style.setProperty('--len', Math.ceil(p.getTotalLength())); void p.getBBox(); p.classList.add('draw'); }
  labels.innerHTML = '';
  [[r.a, r.de], [r.b, r.para]].forEach(([c, n]) => { if (!c) return; const [x, y] = P(c); el('text', {x: +x - 6, y: +y - 9, class:'lbl', 'text-anchor':'end'}, labels).textContent = n.split('/')[0]; });
  $('#rt-card').innerHTML = `<img src="${B}img/${r.img}.webp" alt="${r.carga}"><div><h3>${r.de} → ${r.para}</h3><p>${r.txt}</p></div>`;
}
$('#rt-list').addEventListener('click', e => { const b = e.target.closest('.rt-btn'); if (b) pickRota(b.dataset.id); });
pickRota('ba');

/* linha do tempo */
const stops = $$('.stop'), fill = $('#road-fill');
let stopAtual = 0;
const setStop = i => {
  stopAtual = i;
  stops.forEach((s, k) => s.setAttribute('aria-pressed', k === i));
  $('#sc-n').textContent = String(i + 1).padStart(2, '0'); $('#sc-t').textContent = T.stops[i][0]; $('#sc-d').textContent = T.stops[i][1];
  fill.style.width = (i / (T.stops.length - 1) * 84) + '%';
};
stops.forEach((s, i) => s.addEventListener('click', () => setStop(i)));
setStop(0);

/* valores */
const vbtns = $$('.values button');
let valAtual = 0;
const setVal = i => { valAtual = i; vbtns.forEach((b, k) => b.setAttribute('aria-pressed', k === i)); $('#val-txt').textContent = T.vals[i]; };
vbtns.forEach((b, i) => b.addEventListener('click', () => setVal(i)));
setVal(0);

/* dúvidas: busca */
const norm = s => s.normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase();
const faqs = $$('.faq details');
$('#faq-q').addEventListener('input', e => {
  const q = norm(e.target.value.trim()); let n = 0;
  faqs.forEach(d => { const hit = !q || norm(d.textContent).includes(q); d.hidden = !hit; if (hit) n++; d.open = !!q && hit && n <= 2; });
  $('#faq-empty').hidden = n > 0;
});

/* troca de língua na mesma página */
const langBtn = $('#lang');
function setLang(l, push = true){
  if (!I18N_OK) return;
  const en = l === 'en';
  TEXTNODES.forEach((n, i) => { n.nodeValue = en && I18N.text[i] != null ? I18N.text[i] : PT_TEXT[i]; });
  ELS.forEach((e, i) => { const row = en ? I18N.attr[i] : null; I18N.attrs.forEach((a, k) => { const v = row && row[k] != null ? row[k] : PT_ATTR[i][k]; if (v != null) e.setAttribute(a, v); }); });
  document.documentElement.lang = en ? 'en' : 'pt-BR';
  langBtn.lang = en ? 'pt-BR' : 'en';
  T = TXT[en ? 'en' : 'pt'];
  bindWa(); renderRail(); mkRotas(); renderRotas(); pickRota(rotaAtual, false); setStop(stopAtual); setVal(valAtual); setVid(!vid.paused); setRailPlay();
  $('#ano').textContent = new Date().getFullYear();
  burger.setAttribute('aria-label', menu.classList.contains('open') ? T.menuClose : T.menuOpen);
  $('#t-err').textContent = '';
  if (lb.open) lbShow(lbI);
  if (push) history.replaceState(null, '', (en ? '?lang=en' : location.pathname) + location.hash);
}
if (I18N_OK) {
  langBtn.addEventListener('click', () => setLang(document.documentElement.lang === 'en' ? 'pt' : 'en'));
  const q = new URLSearchParams(location.search).get('lang');
  const quer = q || ((navigator.languages || [navigator.language]).some(x => /^pt/i.test(x)) ? 'pt' : 'en');
  if (quer === 'en') setLang('en', !!q);
} else langBtn.hidden = true;
/* link direto para uma seção (#rotas etc.): a página muda de altura ao carregar (língua, fotos), então volta para a seção no fim */
{
  const alvo = location.hash.length > 1 && document.getElementById(location.hash.slice(1));
  if (alvo) addEventListener('load', () => setTimeout(() => alvo.scrollIntoView({behavior: 'instant'}), 0), {once: true});
}

addEventListener('keydown', e => { if (e.key === 'Escape' && menu.classList.contains('open')) { setMenu(false); burger.focus(); } });

/* aparecer ao rolar */
const io = new IntersectionObserver(es => es.forEach(en => { if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); } }), {threshold:.12});
$$('[data-reveal]').forEach(n => io.observe(n));
