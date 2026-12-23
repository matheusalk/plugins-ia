# 7. Celular, desempenho e acessibilidade

## Celular

- **Confira a 390×844 e a 320×568.** O segundo é apertado de propósito: se funciona nele, funciona em quase todos. [testado]
- **Nada passa da largura.** Compare `scrollWidth` com `clientWidth`. Use `overflow-x: clip` no `html`; `hidden` quebra o `position: sticky`. [testado]
- **Botão com 44 px de altura ou mais.** [testado]
- **Vídeo e botão cabem juntos na tela**, se um fala do outro. [testado]
- **O que o mouse faz, o dedo também faz**, ou o efeito anda sozinho. Nunca esconda informação atrás do mouse.
- **Duas colunas viram uma.** Pense de novo a ordem: no celular, o texto costuma vir antes da imagem.
- **Texto perto de bordas presas:** dê respiro embaixo do menu fixo. Se o conteúdo passa por trás da logo, esmaeça a borda com `mask-image`. [testado]

### Página para ver os dois tamanhos de uma vez [testado]

Coloque na pasta do site enquanto trabalha e apague antes de publicar.

```html
<!-- arquivo: teste-celular.html -->
<!DOCTYPE html><meta charset="utf-8">
<body style="margin:0;background:#222;display:flex;gap:10px">
<iframe src="index.html" style="width:390px;height:844px;border:0"></iframe>
<iframe src="index.html" style="width:320px;height:568px;border:0"></iframe>
<script>
// no console: await ir('#convite', 0.5)  → leva os dois a meia tela depois do começo da seção
// devolve quantos pixels sobram para o lado em cada um; o certo é [0, 0]
window.ir = async (seletor, telas = 0) => {
  const sobra = [];
  for (const f of document.querySelectorAll('iframe')) {
    const w = f.contentWindow, d = f.contentDocument;
    w.scrollTo({ top: d.querySelector(seletor).getBoundingClientRect().top + w.scrollY + telas * w.innerHeight, behavior: 'instant' });
    sobra.push(d.documentElement.scrollWidth - d.documentElement.clientWidth);
  }
  await new Promise(r => setTimeout(r, 1500));
  return sobra;
};
</script>
```

Isto simula **só o tamanho**. Barra do navegador, toque, som e velocidade precisam de um aparelho de verdade. Diga isso à pessoa.

## Desempenho

### O que mais pesa, em ordem

1. imagens grandes demais;
2. vídeo carregado sem necessidade;
3. cenas 3D criadas todas ao abrir;
4. leitura e escrita misturadas na rolagem.

### Metas [recomendação]

| Medida | Meta |
|---|---|
| Primeira tela, sem vídeo | até 1 MB |
| Imagem do topo | até 200 KB |
| Maior elemento visível (LCP) | até 2,5 s |
| Pulo de layout (CLS) | até 0,1 |
| Quadros por segundo na rolagem | 60 no computador, 50 ou mais no celular |

### O que resolveu no projeto de origem [testado]

- **WebP** em dois tamanhos: um para celular, outro para computador.
- `width` e `height` em toda imagem, para a página não pular.
- `loading="lazy"` abaixo da primeira tela, e **nunca** na imagem do topo.
- Vídeo só recebe o arquivo quando a pessoa chega perto.
- Cena 3D nasce **uma de cada vez**, nas folgas, depois da abertura.
- `renderer.compileAsync` antes do primeiro uso, para o shader não travar a rolagem.
- Texturas enviadas aos poucos, uma por quadro.
- Canvas fora da tela para de desenhar.
- Densidade de pixels limitada a 2 no celular e 1,75 no computador.
- Menos grãos no celular: cerca de um terço.

Com as cenas criadas aos poucos, a primeira rolagem foi de cerca de 50 para cerca de 90 quadros por segundo no computador usado. Ainda sobrou um engasgo ocasional logo no começo, que não foi eliminado.

### Medir a rolagem

```js
// arquivo: medir.js — cole no console com a página aberta
(async () => {
  const t = []; let y = 0, antes = performance.now();
  scrollTo({ top: 0, behavior: 'instant' });
  await new Promise(fim => requestAnimationFrame(function passo(agora) {
    t.push(agora - antes); antes = agora; y += 24; scrollTo({ top: y, behavior: 'instant' });
    y < document.documentElement.scrollHeight - innerHeight && t.length < 1200 ? requestAnimationFrame(passo) : fim();
  }));
  const s = t.slice(2).sort((a, b) => a - b), media = s.reduce((a, b) => a + b) / s.length;
  return { quadrosPorSegundo: Math.round(1000 / media), pior: Math.round(s.at(-1)) + ' ms', acimaDe33ms: s.filter(x => x > 33).length };
})()
```

Meça com a aba visível. Aba escondida roda devagar e engana.

## Acessibilidade

- [ ] Um `h1` por página; `h2` e `h3` em ordem.
- [ ] `lang` certo no `html`.
- [ ] Imagem com informação tem `alt`. Decoração tem `alt=""` ou `aria-hidden="true"`.
- [ ] Tudo funciona com Tab, Enter e Espaço, e o foco aparece.
- [ ] Botão só com ícone tem `aria-label`, que muda junto com o estado (Tocar e Pausar).
- [ ] Dúvidas em `details` e `summary`: já nascem acessíveis.
- [ ] Contraste de 4,5:1 no texto comum.
- [ ] `prefers-reduced-motion` mostra **tudo**, parado. Confira que nenhuma seção ficou vazia.
- [ ] Vídeo com fala tem legenda.
- [ ] Conteúdo repetido para rolar em faixa tem a cópia com `aria-hidden="true"`.

Lista de [recomendação], baseada na WCAG. No projeto de origem foram usados o movimento reduzido, os rótulos, os textos alternativos e o `details`. Não foi feita auditoria com leitor de tela.
