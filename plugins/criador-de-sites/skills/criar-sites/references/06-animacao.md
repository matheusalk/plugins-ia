# 6. Animação e transições

Continua o mini-site de [montagem](05-montagem.md).

## Regras

1. Anime só `transform`, `opacity` e, com cuidado, `clip-path`. Nunca largura, altura, margem ou `top`.
2. A rolagem comanda. A pessoa volta e a cena volta junto: cada quadro depende **só** da posição, nunca do quadro anterior.
3. Deixe um descanso no fim de cada cena. O texto chega, **para**, e só depois sai.
4. O movimento começa **antes** de a seção tomar a tela. [testado] Esperar a seção chegar inteira dá a impressão de coisa travada.
5. Uma família de transições por site: 3 ou 4 tipos que se repetem.
6. Quem pede menos movimento vê tudo pronto e parado.

## Motor de rolagem [testado]

Leia todas as medidas primeiro e escreva todos os estilos depois. Misturar os dois faz o navegador recalcular a página várias vezes por quadro.

```js
// arquivo: app.js
const abertura = q('.abertura'), manifesto = q('.manifesto'), convite = q('.convite');
const escurece = q('.escurece'), trilho = q('.trilho'), palcoM = q('.palco', manifesto), cor = q('.convite-cor');
const nav = q('.nav'), secoes = qa('main > section');
let fTopo = 0;                                             // 0 = logo inteira, 1 = virou pó

function rolar() {
  // 1. lê
  const VH = innerHeight, L = innerWidth;
  const a = -abertura.getBoundingClientRect().top / VH;    // quantas telas já passaram
  const m = -manifesto.getBoundingClientRect().top / VH;
  const c = -convite.getBoundingClientRect().top / VH;

  const sob = secoes.filter(s => s.getBoundingClientRect().top <= 40).at(-1);   // seção que está atrás do menu

  // 2. escreve
  nav.classList.toggle('claro', !!sob?.classList.contains('folha'));
  fTopo = faixa(a, .15, .9);
  escurece.style.opacity = (faixa(a, .3, 1) * .6).toFixed(3);
  if (reduzido) return;

  // corte diagonal: entra enquanto a seção sobe, começando meia tela antes
  const e = suave(faixa(m, -.7, 0)) * 130;
  palcoM.style.clipPath = e >= 130 ? 'none' : `polygon(0 0, ${e}% 0, ${e - 30}% 100%, 0 100%)`;

  // frases: cada uma para no meio, descansa e só depois anda
  const n = trilho.children.length;
  let anda = 0;
  for (let i = 0; i < n - 1; i++) anda += suave(faixa(m, i + .5, i + 1));
  trilho.style.transform = `translate3d(${(-anda * L).toFixed(1)}px,0,0)`;

  // abertura em círculo: a cor cresce a partir do centro
  const z = faixa(c, -.6, .5);
  cor.style.clipPath = z >= 1 ? 'none' : `circle(${(z * z * 120).toFixed(2)}% at 50% 50%)`;
}
let pedido = 0;
const pedir = () => { pedido ||= requestAnimationFrame(() => { pedido = 0; rolar(); }); };
addEventListener('scroll', pedir, { passive: true });
addEventListener('resize', pedir);
rolar();
```

```css
/* arquivo: estilo.css */
.manifesto{height:350vh;height:350lvh;margin-top:-28px;position:relative;z-index:3;background:var(--claro)} /* cor da seção anterior: é o que aparece atrás do corte */
.manifesto .palco{background:var(--escuro)}
.trilho{position:absolute;inset:0;display:flex}
.frase{flex:0 0 100%;height:100vh;height:100svh;display:grid;place-content:center;padding:0 var(--lado);text-align:center;font-weight:300;letter-spacing:-.05em;line-height:1.06;font-size:clamp(2.1rem,min(10vw,12vh),5.4rem);text-wrap:balance}
.convite{height:200vh;height:200lvh;position:relative;z-index:3;background:var(--escuro)}
@media(prefers-reduced-motion:reduce){
  html{scroll-behavior:auto}
  .manifesto,.convite{height:auto}
  .manifesto .palco{position:static;height:auto}
  .trilho{position:static;display:block}.frase{height:auto;padding-block:12vh}
}
```

A folha que sobe não precisa de JavaScript: a seção clara tem margem negativa de uma tela e passa por cima do palco preso. O escurecimento de trás dá a profundidade.

## Texto que surge [testado]

```css
/* arquivo: estilo.css */
.anima [data-surge]{opacity:0;transform:translateY(26px);transition:opacity .7s,transform .9s var(--solta)}
.anima [data-surge].visto{opacity:1;transform:none}
```

```js
// arquivo: app.js
if (!reduzido) document.documentElement.classList.add('anima');
const olho = new IntersectionObserver(es => {
  for (const e of es) if (e.isIntersecting) { e.target.classList.add('visto'); olho.unobserve(e.target); }
}, { rootMargin: '0px 0px -12% 0px' });
qa('[data-surge]').forEach(el => olho.observe(el));
```

A classe `anima` é posta pelo JavaScript. Se ele falhar, o texto aparece normalmente.

## Catálogo de transições

| Transição | O que se vê | Quando usar | Situação |
|---|---|---|---|
| Folha que sobe | seção de cantos redondos cobre a anterior, que escurece | troca de escuro para claro | testado |
| Corte diagonal | a nova cena entra por uma lâmina no ângulo da logo | entrada de manifesto | testado |
| Frases na horizontal | a rolagem vertical passa frases de lado | 2 a 4 frases curtas | testado |
| Abertura em círculo | um ponto cresce até virar a tela | chegada ao convite | testado |
| Aproximação | a câmera entra no último item, que vira a próxima seção | fim de uma lista de etapas | testado |
| Pó que troca de forma | uma imagem se desfaz e o mesmo pó monta a próxima | logo e serviços | testado |
| Volta de cor | a foto surge em preto e branco e uma linha de luz devolve a cor | fotos de serviço | testado |
| Janela que abre | a imagem cresce de um retângulo até a tela cheia | foto forte | recomendação |

"Testado" aqui quer dizer usado no site de origem. O mini-site traz o código das quatro primeiras e de uma versão simples do pó.

## Partículas que formam a logo

Funciona porque o pó **sai de algo real**: cada grão tem a cor e o lugar de um ponto da logo. Partículas soltas, sem relação com a marca, foram recusadas. [testado]

A logo nítida é a própria imagem. O pó só aparece enquanto ela se desfaz.

Precisa da biblioteca [three.js](https://threejs.org), licença MIT. Guarde o módulo pronto em `vendor/`; a versão testada foi a r170.

```js
// arquivo: po.js
import * as THREE from './vendor/three.module.min.js';

// estado() devolve 0 (forma inteira) a 1 (tudo pó)
export async function criarPo({ palco, canvas, logo, estado, N }) {
  await logo.decode();
  const R = new THREE.WebGLRenderer({ canvas, alpha: true, antialias: false, powerPreference: 'high-performance' });
  R.outputColorSpace = THREE.LinearSRGBColorSpace;

  // sorteia pontos dentro do desenho da logo e guarda a cor de cada um
  const w = 480, h = Math.round(w * logo.naturalHeight / logo.naturalWidth);
  const c = Object.assign(document.createElement('canvas'), { width: w, height: h });
  const g = c.getContext('2d', { willReadFrequently: true }); g.drawImage(logo, 0, 0, w, h);
  const px = g.getImageData(0, 0, w, h).data, cheios = [];
  for (let i = 0; i < w * h; i++) if (px[i * 4 + 3] > 130) cheios.push(i);
  if (!cheios.length) throw new Error('A logo precisa ter fundo transparente');
  const casa = new Float32Array(N * 3), cor = new Float32Array(N * 3), sorte = new Float32Array(N * 4);
  for (let i = 0; i < N; i++) {
    const k = cheios[(Math.random() * cheios.length) | 0];
    casa[i * 3] = (k % w + Math.random()) / w; casa[i * 3 + 1] = (Math.floor(k / w) + Math.random()) / h;
    for (let j = 0; j < 3; j++) cor[i * 3 + j] = px[k * 4 + j] / 255;
    for (let j = 0; j < 4; j++) sorte[i * 4 + j] = Math.random();
  }
  const geo = new THREE.BufferGeometry();
  geo.setAttribute('position', new THREE.BufferAttribute(casa, 3));
  geo.setAttribute('cor', new THREE.BufferAttribute(cor, 3));
  geo.setAttribute('sorte', new THREE.BufferAttribute(sorte, 4));

  const U = { uF: { value: 0 }, uT: { value: 0 }, uPx: { value: 1 }, uTela: { value: new THREE.Vector2(1, 1) }, uCaixa: { value: new THREE.Vector4() }, uRato: { value: new THREE.Vector3(-999, -999, 0) } };
  const pontos = new THREE.Points(geo, new THREE.ShaderMaterial({
    uniforms: U, transparent: true, depthTest: false,
    vertexShader: `
      attribute vec3 cor; attribute vec4 sorte; varying vec4 vCor;
      uniform float uF,uT,uPx; uniform vec2 uTela; uniform vec4 uCaixa; uniform vec3 uRato;
      void main(){
        float i = clamp(uF*1.7 - position.x*.45 - sorte.x*.25, 0., 1.);      // desfaz da esquerda para a direita
        vec2 p = uCaixa.xy + position.xy*uCaixa.zw;
        float fio = floor(sorte.y*40.)/40.;                                 // grãos do mesmo fio ondulam juntos
        p.x += i*i*uTela.x*(.25+sorte.z*.55);
        p.y += i*(sin(p.x*.006+uT*.5+fio*6.)*70.*(.4+fio) + (fio-.5)*uTela.y*.35);
        vec2 d = p-uRato.xy; float L = max(length(d),1.);
        p += d/L*max(0.,70.-L)*uRato.z*(.5+sorte.w)*step(.001,i);            // foge do mouse
        gl_Position = vec4(p.x/uTela.x*2.-1., 1.-p.y/uTela.y*2., 0., 1.);
        gl_PointSize = uPx*mix(2.1,1.3,i);
        vCor = vec4(cor, step(.001,i)*(1.-smoothstep(.55,1.,i)));
      }`,
    fragmentShader: `varying vec4 vCor; void main(){ if(vCor.a<.01) discard; gl_FragColor=vCor; }`
  }));
  pontos.frustumCulled = false;
  const cena = new THREE.Scene(), cam = new THREE.Camera(); cena.add(pontos);

  function medir() {
    const W = palco.clientWidth, H = palco.clientHeight, d = Math.min(devicePixelRatio || 1, 2);
    R.setPixelRatio(d); R.setSize(W, H, false); U.uPx.value = d; U.uTela.value.set(W, H);
    const a = logo.getBoundingClientRect(), b = palco.getBoundingClientRect();
    U.uCaixa.value.set(a.left - b.left, a.top - b.top, a.width, a.height);
  }
  new ResizeObserver(medir).observe(palco); medir();

  let alvo = 0;
  addEventListener('pointermove', e => {
    if (e.pointerType !== 'mouse') return;
    const b = palco.getBoundingClientRect(); U.uRato.value.x = e.clientX - b.left; U.uRato.value.y = e.clientY - b.top; alvo = 1;
  }, { passive: true });
  document.documentElement.addEventListener('pointerleave', () => { alvo = 0; });

  if (R.compileAsync) await R.compileAsync(cena, cam);      // prepara o shader antes da primeira rolagem
  let antes = -1, visivel = true;
  new IntersectionObserver(([e]) => { visivel = e.isIntersecting; }).observe(palco);
  R.setAnimationLoop(t => {
    if (!visivel) return;                                    // fora da tela não gasta nada
    const f = estado();
    if (f === antes && (f === 0 || f === 1)) return;         // parado, não redesenha
    antes = f; U.uF.value = f; U.uT.value = t / 1000; U.uRato.value.z += (alvo - U.uRato.value.z) * .12;
    // a imagem some pela mesma frente em que o pó nasce
    const frente = Math.max(0, f * 1.7 / .45) * 100;
    logo.style.maskImage = logo.style.webkitMaskImage = f ? `linear-gradient(90deg, transparent ${frente - 55}%, #000 ${frente}%)` : '';
    R.render(cena, cam);
  });
}
```

```js
// arquivo: app.js
if (!reduzido) import('./po.js?v=1')
  .then(({ criarPo }) => criarPo({ palco: q('.abertura .palco'), canvas: q('.po'), logo: q('.logo'), estado: () => fTopo, N: cel ? 26000 : 80000 }))
  .catch(e => console.warn('Sem partículas, a logo fica parada:', e));
```

Se o WebGL falhar, a logo parada continua lá. Nada depende do efeito.

### O caminho do pó [testado]

- **Anel ou círculo** em volta da logo parece efeito pronto. Foi recusado.
- **Onda** funciona: o pó cruza para um lado, volta para o outro, dá uma volta e fecha na logo.
- Espalhe os grãos nas curvas. Se todos viram no mesmo ponto, aparece uma dobra seca.
- Comece quando a seção **aponta** embaixo, não quando ela chega.
- Mostre o texto só depois de a forma estar pronta.

## Bibliotecas prontas

Se o projeto já usa GSAP, o plugin ScrollTrigger faz o papel do motor acima. A documentação oficial está em [gsap.com/docs](https://gsap.com/docs/v3/Plugins/ScrollTrigger/). [recomendação] O projeto de origem não precisou dele.
