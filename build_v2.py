#!/usr/bin/env python3
"""Turnes Hostel v2. Referencia Jiro Build free: Furniture Showroom Landing Page (H&G)
ritmo editorial de moradia, hero com imagem grande, secoes arejadas.
Componentes adaptados de React Bits (DavidHDev/react-bits): SplitText, BlurText,
ShinyText, SpotlightCard, TiltedCard, ScrollReveal/AnimatedContent, Magnet,
StarBorder, Aurora, Particles, marquee tipo VelocityText. Implementacao vanilla
leve, sem dependencias, 60fps, failsafe e prefers-reduced-motion."""
import base64, io, os
from PIL import Image, ImageEnhance, ImageFilter
BASE=os.path.dirname(os.path.abspath(__file__))
def img(name, box, w=720, bright=1.14):
    im=Image.open(os.path.join(BASE,'fotos',name)).convert('RGB')
    W,H=im.size; im=im.crop((int(box[0]*W),int(box[1]*H),int(box[2]*W),int(box[3]*H)))
    im=ImageEnhance.Brightness(im).enhance(bright)
    im=ImageEnhance.Contrast(im).enhance(1.07)
    im=ImageEnhance.Color(im).enhance(1.12)
    im=ImageEnhance.Sharpness(im).enhance(1.5)
    if im.width<w: im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
    im=im.filter(ImageFilter.UnsharpMask(2,80,3))
    b=io.BytesIO(); im.save(b,'JPEG',quality=70,optimize=True)
    return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
I={
 'hero':img('DhL8ntsNvv_.jpg',(0,.56,1,1),1000,1.28),
 'park':img('DchQqkasX1R.jpg',(.68,0,1,.82),700,1.16),
 'man':img('DchQqkasX1R.jpg',(0,0,.44,.78),700,1.15),
 'office':img('DchQqkasX1R.jpg',(0,.05,.34,.9),700,1.15),
 'air1':img('DgQ2S34NTeK.jpg',(.68,0,1,.9),700,1.13),
 'air2':img('DgI0fUvxGpe.jpg',(0,0,.34,.92),700,1.13),
 'air3':img('DgdsT-OKEfu.jpg',(.68,0,1,.92),700,1.13),
 'air4':img('DgVVcUBtzsv.jpg',(.68,0,1,.9),700,1.13),
 'kilk':img('DhL8ntsNvv_.jpg',(0,.64,1,1),900,1.25),
 'night':img('DgYzYzdIS5L.jpg',(.66,.34,1,.66),800,1.18),
 'drive':img('DgirQ9ZKELA.jpg',(.68,.08,1,.92),700,1.14),
}
WA='https://wa.me/353831169270?text=Ol%C3%A1%2C%20Rafael%21%20Vi%20a%20p%C3%A1gina%20do%20Turnes%20Hostel%20e%20quero%20saber%20sobre%20moradia%20na%20Irlanda.'
html=r'''<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Turnes Hostel | Moradia na Irlanda para brasileiros</title>
<meta name="description" content="Casas, apartamentos, quartos, suítes, estúdios e chalés pet friendly na Irlanda, com suporte em português para quem está chegando. Fale com o Turnes Hostel no WhatsApp.">
<link rel="canonical" href="https://turnes-hostel-dublin.vercel.app/">
<meta property="og:title" content="Turnes Hostel | Moradia na Irlanda">
<meta property="og:description" content="Conforto, praticidade e suporte em português na sua chegada à Irlanda. Pet friendly.">
<meta property="og:type" content="website"><meta property="og:url" content="https://turnes-hostel-dublin.vercel.app/">
<meta name="theme-color" content="#0c3b2e">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"LodgingBusiness","name":"Turnes Hostel","description":"Moradia na Irlanda para brasileiros: casas, apartamentos, quartos, suítes, estúdios e chalés pet friendly, com suporte em português.","telephone":"+353831169270","address":{"@type":"PostalAddress","addressLocality":"Dublin","addressCountry":"IE"},"sameAs":["https://www.instagram.com/turnes_hostel/"]}</script>
<style>
:root{--green:#0c3b2e;--green2:#14532d;--gold:#c9a24b;--gold2:#e8c97a;--cream:#faf6ec;--paper:#fffdf7;--ink:#17231d;--mut:#5c6b62;--line:#e7ddc8;--r:22px}
*{box-sizing:border-box;margin:0}html{scroll-behavior:smooth}body{font-family:Georgia,'Times New Roman',serif;color:var(--ink);background:var(--cream);overflow-x:hidden}
.sans{font-family:system-ui,-apple-system,'Segoe UI',Roboto,sans-serif}
#loader{position:fixed;inset:0;background:var(--green);z-index:99;display:grid;place-items:center;color:var(--gold2);transition:opacity .7s;font-size:clamp(28px,6vw,54px);letter-spacing:.04em}
#loader.done{opacity:0;pointer-events:none;visibility:hidden}
nav{position:fixed;top:14px;left:50%;transform:translateX(-50%);width:min(1180px,calc(100% - 24px));z-index:50;display:flex;align-items:center;justify-content:space-between;gap:12px;padding:10px 14px;border-radius:18px;background:rgba(255,253,247,.78);backdrop-filter:blur(14px);border:1px solid rgba(201,162,75,.45);box-shadow:0 12px 40px rgba(12,59,46,.16)}
.logo{font-size:22px;color:var(--green);font-weight:700;white-space:nowrap}.logo b{color:var(--gold)}
.navlinks{display:flex;gap:20px}.navlinks a{color:var(--ink);text-decoration:none;font:600 14px system-ui}
.btn{display:inline-flex;align-items:center;gap:9px;background:var(--green);color:#fff;text-decoration:none;padding:15px 24px;border-radius:14px;font:700 16px system-ui;box-shadow:0 14px 34px rgba(12,59,46,.35);transition:transform .25s,box-shadow .25s;position:relative}
.btn:hover{transform:translateY(-3px);box-shadow:0 20px 44px rgba(12,59,46,.42)}
.btn.gold{background:linear-gradient(120deg,var(--gold),var(--gold2),var(--gold));background-size:200% 100%;color:#241a05;animation:shine 3.2s linear infinite}
@keyframes shine{to{background-position:200% 0}}
.btn.small{padding:10px 16px;font-size:14px;border-radius:12px}
.hero{position:relative;min-height:100svh;padding:128px 20px 56px;display:grid;place-items:center;overflow:hidden}
.aurora{position:absolute;inset:-20%;background:radial-gradient(45% 40% at 18% 20%,rgba(232,201,122,.55),transparent 70%),radial-gradient(40% 45% at 85% 15%,rgba(20,83,45,.35),transparent 70%),radial-gradient(50% 40% at 60% 90%,rgba(201,162,75,.35),transparent 70%);filter:blur(30px);animation:aur 12s ease-in-out infinite alternate}
@keyframes aur{to{transform:translate(3%,2%) scale(1.08) rotate(2deg)}}
#particles{position:absolute;inset:0;pointer-events:none}
.hero-grid{position:relative;width:min(1180px,100%);display:grid;grid-template-columns:1.05fr .95fr;gap:42px;align-items:center}
.eyebrow{display:inline-flex;gap:8px;align-items:center;background:rgba(255,255,255,.75);border:1px solid var(--line);padding:8px 13px;border-radius:12px;font:700 13px system-ui;color:var(--green);letter-spacing:.06em;text-transform:uppercase}
h1{font-size:clamp(44px,7.2vw,86px);line-height:.98;color:var(--green);font-weight:500;margin:20px 0}
h1 .w{display:inline-block;opacity:0;transform:translateY(34px) rotate(2deg);filter:blur(8px);animation:split .75s cubic-bezier(.2,.8,.2,1) both}
@keyframes split{to{opacity:1;transform:none;filter:none}}
h1.done .w{opacity:1!important;transform:none!important;filter:none!important;animation:none!important}
h1 em{color:var(--gold);font-style:italic}
.sub{font:400 clamp(17px,2.2vw,20px)/1.6 system-ui;color:#33463b;max-width:560px}
.chips{display:flex;flex-wrap:wrap;gap:10px;margin:24px 0}
.chip{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 14px;font:600 14px system-ui;color:var(--green);box-shadow:0 6px 18px rgba(12,59,46,.08)}
.cta-row{display:flex;flex-wrap:wrap;gap:14px;align-items:center}
.proof{font:600 14px system-ui;color:var(--mut)}
.hero-media{position:relative;min-height:560px}
.hero-main{position:absolute;inset:0 0 90px 40px;border-radius:28px;overflow:hidden;box-shadow:0 34px 80px rgba(12,59,46,.35);border:6px solid #fff}
.hero-main img,.hero-card img{width:100%;height:100%;object-fit:cover;display:block;animation:breath 9s ease-in-out infinite alternate}
@keyframes breath{from{transform:scale(1)}to{transform:scale(1.07)}}
.hero-card{position:absolute;left:0;bottom:0;width:46%;aspect-ratio:3/4;border-radius:22px;overflow:hidden;border:6px solid #fff;box-shadow:0 26px 60px rgba(12,59,46,.35);transform:rotate(-3deg)}
.glass{position:absolute;right:6px;bottom:34px;background:rgba(255,253,247,.82);backdrop-filter:blur(14px);border:1px solid rgba(201,162,75,.6);border-radius:18px;padding:16px 18px;max-width:270px;box-shadow:0 20px 50px rgba(12,59,46,.25);animation:float 5s ease-in-out infinite}
@keyframes float{50%{transform:translateY(-10px)}}
.glass b{color:var(--green);font-size:19px}.glass p{font:400 14px/1.5 system-ui;color:#3c4f44;margin-top:4px}
.marquee{background:var(--green);color:var(--gold2);overflow:hidden;padding:16px 0;transform:rotate(-1deg) scale(1.02)}
.marquee-track{display:flex;gap:44px;width:max-content;animation:mq 26s linear infinite;font-size:20px;white-space:nowrap}
@keyframes mq{to{transform:translateX(-50%)}}
section{padding:96px 20px}.wrap{width:min(1180px,100%);margin:auto}
.kicker{font:800 13px system-ui;letter-spacing:.14em;text-transform:uppercase;color:var(--gold)}
h2{font-size:clamp(34px,5vw,58px);line-height:1.05;color:var(--green);font-weight:500;margin:14px 0 16px}
.lead{font:400 18px/1.65 system-ui;color:#3c4f44;max-width:720px}
.reveal{opacity:0;transform:translateY(42px);filter:blur(6px);transition:opacity .9s,transform .9s cubic-bezier(.2,.8,.2,1),filter .9s}
.reveal.in{opacity:1;transform:none;filter:none}
.grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px;margin-top:44px}
.spot{position:relative;background:var(--paper);border:1px solid var(--line);border-radius:var(--r);overflow:hidden;transition:transform .35s,box-shadow .35s;transform-style:preserve-3d;will-change:transform}
.spot:hover{box-shadow:0 28px 60px rgba(12,59,46,.22)}
.spot::after{content:"";position:absolute;inset:0;background:radial-gradient(420px circle at var(--mx,50%) var(--my,50%),rgba(232,201,122,.35),transparent 45%);opacity:0;transition:opacity .3s;pointer-events:none}
.spot:hover::after{opacity:1}
.spot img{width:100%;height:230px;object-fit:cover;display:block;transition:transform .8s}
.spot:hover img{transform:scale(1.07)}
.spot div{padding:22px}.spot h3{font-size:25px;color:var(--green);margin-bottom:8px}
.spot p{font:400 15.5px/1.6 system-ui;color:var(--mut)}
.split{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:center}
.split-img{border-radius:28px;overflow:hidden;box-shadow:0 30px 70px rgba(12,59,46,.28);border:6px solid #fff}
.split-img img{width:100%;height:520px;object-fit:cover;display:block;animation:breath 10s ease-in-out infinite alternate}
.steps{display:grid;gap:16px;margin-top:30px}
.step{display:flex;gap:16px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px;box-shadow:0 10px 30px rgba(12,59,46,.07)}
.num{flex:0 0 46px;height:46px;border-radius:14px;background:var(--green);color:var(--gold2);display:grid;place-items:center;font:800 19px system-ui}
.step h3{color:var(--green);font-size:21px}.step p{font:400 15px/1.55 system-ui;color:var(--mut);margin-top:3px}
.dark{background:var(--green);color:#f4ecd9;position:relative;overflow:hidden}
.dark h2{color:#fff}.dark .lead{color:#d8e2d5}
.searchbox{background:#fff;color:var(--ink);border-radius:24px;padding:26px;box-shadow:0 34px 80px rgba(0,0,0,.35);max-width:760px;margin:44px auto 0;text-align:left}
.searchbar{display:flex;align-items:center;gap:12px;border:1px solid #dfe3e6;border-radius:14px;padding:15px 18px;font:400 17px system-ui;box-shadow:0 4px 18px rgba(0,0,0,.08)}
.caret{width:2px;height:22px;background:var(--green);animation:blink 1s steps(1) infinite}
@keyframes blink{50%{opacity:0}}
.result{margin-top:24px;padding:20px;border-radius:16px;background:#f4f8f2;border:1px solid #cfe0cd;opacity:0;transform:translateY(16px);transition:.7s}
.result.show{opacity:1;transform:none}
.result small{font:600 13px system-ui;color:var(--mut)}
.result h3{color:#1a0dab;font:500 23px system-ui;margin:5px 0}
.result p{font:400 15px/1.55 system-ui;color:#3c4043}
.gallery{display:flex;gap:18px;overflow-x:auto;scroll-snap-type:x mandatory;padding:44px 4px 18px;scrollbar-width:none}
.gallery figure{flex:0 0 min(340px,82vw);scroll-snap-align:center;border-radius:22px;overflow:hidden;position:relative;box-shadow:0 22px 50px rgba(12,59,46,.22)}
.gallery img{width:100%;height:430px;object-fit:cover;display:block}
.gallery figcaption{position:absolute;left:14px;right:14px;bottom:14px;background:rgba(255,253,247,.88);backdrop-filter:blur(10px);border-radius:14px;padding:12px 14px;font:600 14.5px system-ui;color:var(--green)}
.faq{display:grid;gap:14px;margin-top:40px}
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:20px 22px}
summary{cursor:pointer;font-size:20px;color:var(--green);font-weight:700}
details p{font:400 15.5px/1.65 system-ui;color:var(--mut);margin-top:10px}
.final{text-align:center;position:relative;overflow:hidden}
.final .wrap{position:relative}
footer{background:#082a20;color:#cfe0cd;padding:44px 20px;text-align:center;font:400 14.5px/1.7 system-ui}
footer b{color:var(--gold2);font-family:Georgia,serif;font-size:20px}
.sound{position:fixed;right:16px;bottom:16px;z-index:60;border:1px solid var(--line);background:rgba(255,253,247,.9);backdrop-filter:blur(10px);border-radius:12px;padding:10px 13px;font:700 13px system-ui;color:var(--green);cursor:pointer}
.wa-float{position:fixed;left:16px;bottom:16px;z-index:60}
@media(max-width:900px){.navlinks{display:none}.hero-grid,.split{grid-template-columns:1fr}.grid{grid-template-columns:1fr 1fr}.hero{padding-top:112px}.hero-media{min-height:480px}.split-img img{height:420px}}
@media(max-width:560px){.grid{grid-template-columns:1fr}section{padding:70px 16px}.hero{padding:104px 16px 44px}h1{font-size:47px}.hero-media{min-height:430px}.hero-main{inset:0 0 76px 18px}.hero-card{width:48%}.glass{max-width:225px;bottom:18px}.btn{width:100%;justify-content:center}.cta-row .proof{width:100%;text-align:center}.logo{font-size:19px}nav .btn{width:auto}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.reveal,h1 .w,.result{opacity:1!important;transform:none!important;filter:none!important}html{scroll-behavior:auto}}
</style></head><body>
<div id="loader">Turnes <span style="color:#fff">Hostel</span></div>
<nav><div class="logo">Turnes <b>Hostel</b></div><div class="navlinks"><a href="#moradias">Moradias</a><a href="#chegada">Sua chegada</a><a href="#como">Como funciona</a><a href="#faq">Perguntas</a></div><a class="btn gold small magnet" href="__WA__">WhatsApp</a></nav>

<header class="hero"><div class="aurora"></div><canvas id="particles"></canvas>
<div class="hero-grid">
<div>
<span class="eyebrow">Moradia na Irlanda · suporte em português</span>
<h1 id="split">Chegue na Irlanda e já tenha <em>onde morar.</em></h1>
<p class="sub">Casas, apartamentos, quartos, suítes, estúdios e chalés pet friendly, com conforto, praticidade e gente que fala a sua língua cuidando da sua chegada.</p>
<div class="chips"><span class="chip">Pet friendly</span><span class="chip">Suporte em português</span><span class="chip">Empresa legalizada na Irlanda</span></div>
<div class="cta-row"><a class="btn gold magnet" href="__WA__">Falar com o Rafael no WhatsApp</a><span class="proof">Resposta direta, sem formulário</span></div>
</div>
<div class="hero-media">
<div class="hero-main"><img src="__hero__" alt="Vista clara de vila irlandesa em dia de céu azul, foto do Turnes Hostel"></div>
<div class="hero-card"><img src="__park__" alt="Parque verde perto de unidade do Turnes Hostel"></div>
<div class="glass"><b>Conforto e praticidade</b><p>Quartos, casas e hostel para você começar a vida na Irlanda com segurança.</p></div>
</div></div></header>

<div class="marquee"><div class="marquee-track" id="mq"></div></div>

<section id="moradias"><div class="wrap">
<p class="kicker reveal">Moradias para cada momento</p>
<h2 class="reveal">Um lar para a sua <em style="color:var(--gold)">nova fase</em> na Irlanda</h2>
<p class="lead reveal">Do primeiro quarto compartilhado à casa para a família inteira, o Turnes Hostel tem opções para quem está chegando e para quem já está construindo a vida por aqui.</p>
<div class="grid" id="cards"></div>
</div></section>

<section id="chegada" style="background:#fff"><div class="wrap split">
<div class="split-img reveal"><img src="__air1__" alt="Rafael recebendo brasileiro na chegada à Irlanda"></div>
<div>
<p class="kicker reveal">Sua chegada</p>
<h2 class="reveal">Você não chega sozinho. Chega <em style="color:var(--gold)">acolhido.</em></h2>
<p class="lead reveal">Quem já passou pelo frio na barriga de desembarcar em outro país sabe: ter alguém esperando, falando português e com a moradia encaminhada muda tudo.</p>
<div class="steps">
<div class="step reveal"><div class="num">1</div><div><h3>Conversa em português</h3><p>Você conta quando chega, com quem vem e o que procura. Sem burocracia e sem letra miúda.</p></div></div>
<div class="step reveal"><div class="num">2</div><div><h3>Opções reais para o seu perfil</h3><p>Casas, quartos, suítes, estúdios e chalés, inclusive pet friendly para quem traz o companheiro de quatro patas.</p></div></div>
<div class="step reveal"><div class="num">3</div><div><h3>Começo com segurança</h3><p>Empresa legalizada na Irlanda e alerta constante contra o golpe da casa barata que tanto prejudica brasileiros.</p></div></div>
</div></div></div></section>

<section class="dark"><div class="aurora"></div><div class="wrap" style="position:relative;text-align:center">
<p class="kicker reveal">É assim que o cliente encontra você</p>
<h2 class="reveal">Quem procura moradia,<br>encontra o Turnes primeiro</h2>
<p class="lead reveal" style="margin:auto">Todos os dias brasileiros pesquisam onde morar na Irlanda. Com estrutura profissional, é o seu nome que aparece, com confiança, e o pedido cai direto no seu WhatsApp.</p>
<div class="searchbox reveal">
<div class="searchbar"><span aria-hidden="true">⌕</span><span id="typed"></span><span class="caret"></span></div>
<div class="result" id="result"><small>turnes-hostel-dublin.vercel.app</small><h3>Turnes Hostel · Moradia na Irlanda para brasileiros</h3><p>Casas, quartos, suítes, estúdios e chalés pet friendly, com suporte em português na chegada. Fale direto no WhatsApp.</p></div>
</div></div></section>

<section id="como"><div class="wrap split">
<div>
<p class="kicker reveal">Como funciona</p>
<h2 class="reveal">Simples, direto e <em style="color:var(--gold)">humano</em></h2>
<div class="steps">
<div class="step reveal"><div class="num">1</div><div><h3>Chame no WhatsApp</h3><p>Conte sua data de chegada, quantas pessoas vêm e se traz pet.</p></div></div>
<div class="step reveal"><div class="num">2</div><div><h3>Receba as opções</h3><p>Veja o que combina com o seu momento e tire todas as dúvidas em português.</p></div></div>
<div class="step reveal"><div class="num">3</div><div><h3>Chegue tranquilo</h3><p>Moradia encaminhada e suporte de quem conhece o caminho das pedras na Irlanda.</p></div></div>
</div>
<p style="margin-top:26px" class="reveal"><a class="btn gold magnet" href="__WA__">Começar pelo WhatsApp</a></p>
</div>
<div class="split-img reveal"><img src="__office__" alt="Escritório do Turnes Hostel com bandeiras do Brasil e da Irlanda"></div>
</div></section>

<section style="background:#fff;padding-bottom:60px"><div class="wrap">
<p class="kicker reveal">Momentos reais</p>
<h2 class="reveal">A Irlanda pelos olhos de quem <em style="color:var(--gold)">vive aqui</em></h2>
<div class="gallery" id="gallery"></div>
</div></section>

<section class="dark"><div class="wrap split">
<div>
<p class="kicker reveal">Alerta importante</p>
<h2 class="reveal">Cuidado com o golpe da casa barata</h2>
<p class="lead reveal">Casas sublocadas sem autorização fazem brasileiros perderem caução, mobília e o teto de um dia para o outro. Antes de fechar qualquer moradia, verifique quem é o dono e se há autorização. O Turnes Hostel é empresa legalizada na Irlanda.</p>
<p style="margin-top:26px" class="reveal"><a class="btn gold magnet" href="__WA__">Tirar dúvida com o Rafael</a></p>
</div>
<div class="split-img reveal"><img src="__kilk__" alt="Rua de pedra molhada levando ao castelo de Kilkenny, Irlanda"></div>
</div></section>

<section id="faq"><div class="wrap">
<p class="kicker reveal">Perguntas frequentes</p>
<h2 class="reveal">Antes de chamar, <em style="color:var(--gold)">tire a dúvida</em></h2>
<div class="faq">
<details class="reveal"><summary>Vocês aceitam pet?</summary><p>Sim. O Turnes Hostel trabalha com opções pet friendly, para você não precisar deixar seu companheiro para trás. Conte no WhatsApp o porte do seu pet para receber as opções certas.</p></details>
<details class="reveal"><summary>Que tipos de moradia vocês têm?</summary><p>Casas, apartamentos, quartos compartilhados, suítes, estúdios e chalés. A disponibilidade muda rápido, então o melhor é chamar no WhatsApp com a sua data de chegada.</p></details>
<details class="reveal"><summary>Estou chegando agora. Vocês ajudam?</summary><p>Sim, o suporte a quem chega faz parte do trabalho do Turnes, com atendimento em português e orientação de quem já viveu esse começo.</p></details>
<details class="reveal"><summary>Como sei que é seguro?</summary><p>O Turnes Hostel é empresa legalizada na Irlanda e alerta publicamente contra golpes de moradia. Você conversa direto com o Rafael pelo WhatsApp oficial.</p></details>
</div></div></section>

<section class="final dark"><div class="aurora"></div><div class="wrap">
<p class="kicker reveal">Sua nova fase começa aqui</p>
<h2 class="reveal">Pronto para morar bem<br>na Irlanda?</h2>
<p class="lead reveal" style="margin:0 auto 30px">Chame agora e conte quando você chega. A resposta vem em português, direto de quem cuida da sua moradia.</p>
<a class="btn gold magnet reveal" href="__WA__" style="font-size:18px;padding:18px 32px">Falar com o Turnes Hostel</a>
</div></section>

<footer><b>Turnes Hostel</b><br>Moradia na Irlanda · conforto e praticidade · pet friendly<br>WhatsApp +353 83 116 9270 · @turnes_hostel</footer>
<a class="btn gold small wa-float magnet" href="__WA__">WhatsApp</a>
<button class="sound" id="sound" aria-pressed="false">Som: desligado</button>
<script>
const WA="__WA__";
const cards=[
["Casas","Espaço para a família inteira recomeçar com conforto e privacidade.","__park__"],
["Apartamentos","Praticidade para quem quer independência perto de tudo.","__hero__"],
["Quartos","O primeiro passo de quem chega, com custo que cabe no começo.","__air2__"],
["Suítes","Mais privacidade para casais e para quem trabalha de casa.","__air3__"],
["Estúdios","Seu canto completo, do seu jeito, sem dividir com ninguém.","__drive__"],
["Chalés pet friendly","Natureza, sossego e seu pet junto, como tem que ser.","__kilk__"]];
document.getElementById('cards').innerHTML=cards.map(c=>`<article class="spot tilt reveal"><img src="${c[2]}" alt="${c[0]} do Turnes Hostel na Irlanda" loading="lazy"><div><h3>${c[0]}</h3><p>${c[1]}</p></div></article>`).join('');
const gal=[["__air1__","Recepção de quem está chegando"],["__hero__","Dias claros na Irlanda"],["__park__","Parque perto de casa"],["__office__","Brasil e Irlanda, lado a lado"],["__kilk__","Kilkenny e sua história"],["__night__","Dublin à noite"],["__air4__","Chegadas que viram recomeço"]];
document.getElementById('gallery').innerHTML=gal.map(g=>`<figure class="reveal"><img src="${g[0]}" alt="${g[1]}" loading="lazy"><figcaption>${g[1]}</figcaption></figure>`).join('');
const mq="Casas ✦ Apartamentos ✦ Quartos ✦ Suítes ✦ Estúdios ✦ Chalés ✦ Pet friendly ✦ Suporte em português ✦ ";
document.getElementById('mq').innerHTML=`<span>${mq.repeat(2)}</span><span>${mq.repeat(2)}</span>`;
// SplitText (React Bits adaptado)
const h=document.getElementById('split');let idx=0;
h.innerHTML=h.innerHTML.split(/(<em>.*?<\/em>)/g).map(part=>{
 if(part.startsWith('<em>')){const t=part.replace(/<\/?em>/g,'');return t.split(' ').map(w=>`<span class="w" style="animation-delay:${idx++*90}ms"><em>${w}</em></span>`).join(' ')}
 return part.split(' ').filter(Boolean).map(w=>`<span class="w" style="animation-delay:${idx++*90}ms">${w}</span>`).join(' ')}).join(' ');
setTimeout(()=>h.classList.add('done'),1900);
// Loader fade
addEventListener('load',()=>setTimeout(()=>document.getElementById('loader').classList.add('done'),350));
setTimeout(()=>{const l=document.getElementById('loader');l.classList.add('done');setTimeout(()=>l.remove(),800)},1600);
// ScrollReveal + failsafe
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{threshold:.12});
document.querySelectorAll('.reveal').forEach(el=>io.observe(el));
setTimeout(()=>document.querySelectorAll('.reveal').forEach(el=>el.classList.add('in')),3500);
// SpotlightCard + TiltedCard
document.querySelectorAll('.spot').forEach(card=>{
 card.addEventListener('pointermove',e=>{const r=card.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height;
 card.style.setProperty('--mx',x*100+'%');card.style.setProperty('--my',y*100+'%');
 card.style.transform=`perspective(900px) rotateX(${(0.5-y)*7}deg) rotateY(${(x-0.5)*7}deg) translateY(-4px)`});
 card.addEventListener('pointerleave',()=>card.style.transform='')});
// Magnet CTA
document.querySelectorAll('.magnet').forEach(b=>{
 b.addEventListener('pointermove',e=>{const r=b.getBoundingClientRect();b.style.transform=`translate(${(e.clientX-r.left-r.width/2)*.18}px,${(e.clientY-r.top-r.height/2)*.28}px)`});
 b.addEventListener('pointerleave',()=>b.style.transform='')});
// Particles douradas leves
const cv=document.getElementById('particles'),ctx=cv.getContext('2d');let W,H,ps=[];
function resize(){W=cv.width=cv.offsetWidth;H=cv.height=cv.offsetHeight}
resize();addEventListener('resize',resize);
for(let i=0;i<55;i++)ps.push({x:Math.random(),y:Math.random(),r:Math.random()*2.2+.6,s:Math.random()*.00045+.00015,o:Math.random()*.55+.2});
(function tick(){ctx.clearRect(0,0,W,H);ps.forEach(p=>{p.y-=p.s;if(p.y<0)p.y=1;ctx.beginPath();ctx.arc(p.x*W,p.y*H,p.r,0,7);ctx.fillStyle=`rgba(201,162,75,${p.o})`;ctx.fill()});requestAnimationFrame(tick)})();
// Busca Google digitando
const q="moradia na Irlanda para brasileiros",typed=document.getElementById('typed'),res=document.getElementById('result');let started=false;
new IntersectionObserver((es,o)=>{if(es[0].isIntersecting&&!started){started=true;o.disconnect();let i=0;
 const t=setInterval(()=>{typed.textContent=q.slice(0,++i);if(i>=q.length){clearInterval(t);setTimeout(()=>res.classList.add('show'),450)}},55)}}).observe(typed);
setTimeout(()=>{if(!started){typed.textContent=q;res.classList.add('show')}},9000);
// Som opcional desligado
let audio=null;const sb=document.getElementById('sound');
sb.onclick=()=>{if(!audio){audio=new (window.AudioContext||window.webkitAudioContext)();
 const o=audio.createOscillator(),g=audio.createGain();o.type='sine';o.frequency.value=196;g.gain.value=0;
 o.connect(g).connect(audio.destination);o.start();audio._g=g}
 const on=sb.getAttribute('aria-pressed')!=='true';sb.setAttribute('aria-pressed',on);
 sb.textContent='Som: '+(on?'ligado':'desligado');audio._g.gain.linearRampToValueAtTime(on?.015:0,audio.currentTime+.6)};
</script></body></html>'''
for k,v in I.items(): html=html.replace('__'+k+'__',v)
html=html.replace('__WA__',WA)
open(os.path.join(BASE,'index.html'),'w').write(html)
print('index',len(html))
