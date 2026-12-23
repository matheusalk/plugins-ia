# 5. Montagem em código

Os trechos deste capítulo e do [próximo](06-animacao.md) formam um **mini-site completo**. Cada bloco começa com `arquivo: nome`. Junte os blocos do mesmo arquivo, na ordem, e abra. [testado]

HTML, CSS e JavaScript puros bastam para uma landing page: não há instalação nem etapa de build, e qualquer hospedagem serve. Use um framework só se o projeto já usa um ou se houver muitas páginas. [testado sem framework]

## Ordem

1. Monte o site **parado**, com todos os textos e imagens. Ele já precisa ser bom assim.
2. Confira a 390 px.
3. Só então entre na animação.

## Pastas

```text
site/
  index.html
  estilo.css
  app.js
  po.js            (só se usar partículas)
  assets/          imagens .webp e vídeo
  vendor/          bibliotecas guardadas junto do site
```

## Página

```html
<!-- arquivo: index.html -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Marca | O que faz, em poucas palavras</title>
<meta name="description" content="Uma frase que diz o que a marca faz e para quem.">
<meta name="theme-color" content="#101214">
<link rel="stylesheet" href="estilo.css?v=1">
</head>
<body>
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<header class="nav">
  <a class="marca" href="#topo">Marca</a>
  <a class="botao pequeno" href="#convite">Pedir orçamento</a>
</header>

<main id="conteudo">
  <section class="abertura" id="topo">
    <div class="palco">
      <canvas class="po" aria-hidden="true"></canvas>
      <img class="logo" src="assets/logo.webp" alt="Marca" width="1200" height="400">
      <div class="cena topo-texto">
        <p class="rotulo">Categoria do serviço</p>
        <h1>Título curto que vai até o <em>resultado</em>.</h1>
        <p class="apoio">Uma ou duas frases com os serviços pelo nome que o cliente usa.</p>
        <a class="botao" data-whats href="#convite">Pedir orçamento</a>
      </div>
      <div class="escurece" aria-hidden="true"></div>
    </div>
  </section>

  <section class="folha" id="solucoes">
    <h2 data-surge>O que a gente <em>faz</em></h2>
    <ul class="lista">
      <li data-surge><h3>Primeiro serviço</h3><p>Uma frase do que é e o que a pessoa recebe.</p></li>
      <li data-surge><h3>Segundo serviço</h3><p>Uma frase do que é e o que a pessoa recebe.</p></li>
      <li data-surge><h3>Terceiro serviço</h3><p>Uma frase do que é e o que a pessoa recebe.</p></li>
    </ul>
  </section>

  <section class="manifesto" aria-label="No que acreditamos">
    <div class="palco">
      <div class="trilho">
        <p class="frase"><span>Primeira frase <em>curta</em>.</span></p>
        <p class="frase"><span>Segunda frase <em>curta</em>.</span></p>
        <p class="frase"><span>Terceira frase <em>curta</em>.</span></p>
      </div>
    </div>
  </section>

  <section class="convite" id="convite">
    <div class="palco">
      <div class="convite-cor">
        <div class="cena convite-cena">
          <div><h2>Comece por uma <em>conversa</em>.</h2><p>Você chama, conta o que precisa e recebe uma proposta.</p></div>
          <div>
            <div class="player">
              <video playsinline preload="metadata"></video>
              <button type="button" class="p-capa"><span aria-hidden="true">▶</span> Assistir ao vídeo</button>
              <div class="p-barra">
                <button type="button" class="p-toca" aria-label="Pausar">❚❚</button>
                <input class="p-linha" type="range" min="0" max="1000" value="0" aria-label="Posição do vídeo">
                <button type="button" class="p-som" aria-label="Tirar o som">Som</button>
                <button type="button" class="p-cheia" aria-label="Tela cheia">⛶</button>
              </div>
            </div>
            <a class="botao" data-whats href="#convite">Chamar no WhatsApp</a>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="folha" id="duvidas">
    <h2>Dúvidas</h2>
    <details><summary>Quanto custa?</summary><p>Depende do que entra. A proposta vem por escrito.</p></details>
    <details><summary>Atende a minha cidade?</summary><p>[preencher]</p></details>
  </section>
</main>
<footer class="rodape"><p>Marca</p></footer>
<script type="module" src="app.js?v=1"></script>
</body>
</html>
```

## Estilo

```css
/* arquivo: estilo.css */
:root{
  --escuro:#101214;--claro:#efece6;--tinta:#14161a;--marca:#c2461f;--marca-luz:#ff8a5c;
  --solta:cubic-bezier(.22,1,.36,1);--lado:clamp(22px,5vw,88px);
  --texto:system-ui,sans-serif;--serifa:Georgia,serif;
}
*{box-sizing:border-box;margin:0}
html{background:var(--escuro);overflow-x:clip;-webkit-text-size-adjust:100%;scroll-behavior:smooth}
body{font:400 17px/1.55 var(--texto);color:var(--claro);-webkit-font-smoothing:antialiased}
h1,h2{font-weight:300;letter-spacing:-.045em;line-height:1.04;text-wrap:balance}
h1{font-size:clamp(2.5rem,7vw,5.6rem)} h2{font-size:clamp(2rem,4.6vw,4rem)} h3{font-weight:500}
em{font-family:var(--serifa);color:var(--marca-luz)} .folha em{color:var(--marca)}
a{color:inherit} img,video{max-width:100%}
:focus-visible{outline:2px solid currentColor;outline-offset:4px}
.pular{position:fixed;left:12px;top:-80px;z-index:50;padding:12px 18px;background:#fff;color:#000}.pular:focus{top:12px}
.rotulo{font-size:12px;letter-spacing:.08em;text-transform:uppercase;opacity:.75}
.botao{display:inline-flex;align-items:center;justify-content:center;min-height:52px;padding:0 26px;border-radius:99px;background:var(--claro);color:var(--tinta);font-weight:600;text-decoration:none;transition:transform .2s}
.botao:active{transform:scale(.97)} .botao.pequeno{min-height:44px;padding:0 18px;font-size:14px}
.nav{position:fixed;inset:0 0 auto;z-index:20;display:flex;justify-content:space-between;align-items:center;padding:calc(16px + env(safe-area-inset-top)) var(--lado) 16px;pointer-events:none}
.nav>*{pointer-events:auto}.marca{font-weight:600;text-decoration:none}
.nav.claro{background:rgba(239,236,230,.94)}.nav.claro .marca{color:var(--tinta)}.nav.claro .botao{background:var(--tinta);color:var(--claro)}

/* palco preso: a seção é alta, a tela dentro dela fica parada */
.abertura{height:200vh;height:200lvh}
.palco{position:sticky;top:0;height:100vh;height:100lvh;overflow:hidden}
.cena{position:absolute;inset:0 0 auto;height:100vh;height:100svh;padding:90px var(--lado) 32px}
.po{position:absolute;inset:0;width:100%;height:100%}
.logo{position:absolute;left:50%;top:32%;width:min(66vw,560px);height:auto;transform:translate(-50%,-50%)}
@media(max-height:640px){.logo{top:24%;width:min(52vw,420px)}}
.topo-texto{display:flex;flex-direction:column;justify-content:flex-end;align-items:flex-start;gap:16px}
.apoio{max-width:46ch}
.escurece{position:absolute;inset:0;background:#000;opacity:0;pointer-events:none}

/* folha que sobe por cima do palco anterior */
.folha{position:relative;z-index:2;margin-top:-28px;padding:110px var(--lado);border-radius:28px 28px 0 0;background:var(--claro);color:var(--tinta)}
#solucoes{margin-top:-100vh;margin-top:-100lvh}
.lista{list-style:none;padding:0;margin-top:48px}.lista li{padding:26px 0;border-top:1px solid rgba(0,0,0,.14)}
details{border-top:1px solid rgba(0,0,0,.16)}summary{padding:22px 0;cursor:pointer;font-size:1.15rem}details p{padding:0 0 24px;max-width:60ch}

.convite-cor{position:absolute;inset:0;background:var(--marca)} .convite em{color:#fff}
.convite-cena{display:grid;gap:24px;align-content:center}
.convite .botao{width:100%;margin-top:14px}
.rodape{padding:40px var(--lado);position:relative;z-index:2;background:var(--escuro)}
@media(min-width:900px){.convite-cena{grid-template-columns:1fr 1.3fr;gap:60px;align-items:center}}
```

As cores acima são de exemplo. Troque pelas da marca.

## Por que `lvh` e `svh`

No celular, a barra do navegador some ao rolar e a altura da tela muda. [testado em tamanho simulado]

- **Palco preso:** `100lvh` (a tela maior), para nunca aparecer uma faixa vazia embaixo.
- **Texto e botão dentro dele:** `100svh` (a tela menor), para nunca ficarem atrás da barra.
- Escreva antes o valor em `vh`, para navegador antigo.

## Base do JavaScript

```js
// arquivo: app.js
const q = (s, e = document) => e.querySelector(s), qa = (s, e = document) => [...e.querySelectorAll(s)];
const lim = v => Math.min(1, Math.max(0, v));              // prende entre 0 e 1
const suave = t => t * t * (3 - 2 * t);                    // começa e termina devagar
const faixa = (v, a, b) => lim((v - a) / (b - a));         // de a até b, vira 0 até 1
const mix = (a, b, t) => a + (b - a) * t;
const reduzido = matchMedia('(prefers-reduced-motion: reduce)').matches;
const cel = matchMedia('(max-width: 899px)').matches;

// WhatsApp: código do país + DDD + número, só dígitos. Vazio, o botão leva ao convite
const WHATS = '';
const MENSAGEM = 'Olá! Vim pelo site e quero um orçamento. Eu preciso de:';
for (const a of qa('[data-whats]')) {
  if (!WHATS) continue;
  a.href = `https://wa.me/${WHATS}?text=${encodeURIComponent(MENSAGEM)}`;
  a.target = '_blank'; a.rel = 'noopener';
}
```

O motor de rolagem, as transições e o vídeo estão em [animação](06-animacao.md).

## Player de vídeo [testado]

O player próprio mantém a cara da marca. Precisa de tocar, avançar, som e tela cheia, e tem que funcionar pelo teclado.

```css
/* arquivo: estilo.css */
.player{position:relative;aspect-ratio:16/9;overflow:hidden;border-radius:14px;background:#000}
.player video{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.p-capa{position:absolute;inset:0;border:0;background:rgba(0,0,0,.35);color:#fff;font:500 1.05rem var(--texto);cursor:pointer}
.comecou .p-capa{display:none}
.p-barra{position:absolute;inset:auto 0 0;display:none;gap:6px;align-items:center;padding:24px 8px 6px;background:linear-gradient(transparent,rgba(0,0,0,.8))}
.comecou .p-barra{display:flex}
.p-barra button{min-width:44px;min-height:44px;border:0;background:none;color:#fff;cursor:pointer}
.p-linha{flex:1;min-width:0}
.player:fullscreen{aspect-ratio:auto;border-radius:0;width:100%;height:100%}
```

```js
// arquivo: app.js
const VIDEO = { src: 'assets/video.mp4', capa: 'assets/capa.webp' };
const player = q('.player'), vid = q('video', player), linha = q('.p-linha', player);
const alternar = () => vid.paused ? vid.play().catch(() => {}) : vid.pause();
q('.p-capa', player).addEventListener('click', () => { player.classList.add('comecou'); alternar(); q('.p-toca', player).focus({ preventScroll: true }); });
q('.p-toca', player).addEventListener('click', alternar);
vid.addEventListener('click', alternar);
vid.addEventListener('play', () => { player.classList.add('comecou'); q('.p-toca', player).setAttribute('aria-label', 'Pausar'); });
vid.addEventListener('pause', () => q('.p-toca', player).setAttribute('aria-label', 'Tocar'));
vid.addEventListener('timeupdate', () => { if (vid.duration) linha.value = vid.currentTime / vid.duration * 1000; });
linha.addEventListener('input', () => { if (vid.duration) vid.currentTime = linha.value / 1000 * vid.duration; });
q('.p-som', player).addEventListener('click', e => { vid.muted = !vid.muted; e.currentTarget.setAttribute('aria-label', vid.muted ? 'Ligar o som' : 'Tirar o som'); });
q('.p-cheia', player).addEventListener('click', () => {
  if (document.fullscreenElement) document.exitFullscreen();
  else if (player.requestFullscreen) player.requestFullscreen().catch(() => {});
  else vid.webkitEnterFullscreen?.();                      // iPhone: só o próprio vídeo abre em tela cheia
});
// o arquivo só entra quando a pessoa chega perto
new IntersectionObserver(([e], o) => {
  if (!e.isIntersecting) return;
  o.disconnect(); vid.poster = VIDEO.capa; vid.src = VIDEO.src;
}, { rootMargin: '100% 0px' }).observe(player);
// saiu da tela, para de tocar
new IntersectionObserver(([e]) => { if (!e.isIntersecting && !vid.paused) vid.pause(); }).observe(player);
```

**Situação dos testes:** tocar, som e avançar funcionaram. A tela cheia **não pôde ser confirmada**, porque o navegador automático bloqueia essa função. Peça para a pessoa clicar uma vez.

**Botão embaixo do vídeo:** se o vídeo diz "toque no botão aqui embaixo", o botão precisa estar logo abaixo dele, e ser o único por perto. [testado]
