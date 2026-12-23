# 10. Erros e soluções

A maioria aconteceu no projeto de origem ou nos testes deste plugin. As linhas com * são causas conhecidas, incluídas por prevenção.

## Animação

| Sintoma | Causa | Solução |
|---|---|---|
| Efeito parado até a seção ocupar a tela | o progresso era preso em 0 enquanto a seção ainda entrava | use a posição crua, que fica negativa antes da chegada, e comece em −1 |
| Primeira rolagem engasga | shader e textura preparados no meio da rolagem | `compileAsync`, texturas aos poucos e cenas criadas nas folgas (reduz muito, não zera) |
| Partículas dobram seco na lateral | todos os grãos fazem a curva no mesmo ponto | sorteie um alcance diferente para cada fio |
| Elemento não aparece, embora o JavaScript mande | `visibility = ''` devolve o `hidden` do CSS | escreva `'visible'` |
| * Volta da rolagem deixa a cena errada | o estado dependia do quadro anterior | calcule tudo só pela posição |
| Texto passa rápido demais | sem descanso entre as frases | reserve metade do trecho para a frase parada |

## Layout

| Sintoma | Causa | Solução |
|---|---|---|
| Corte entre seções quase não aparece | atrás do corte está a cor escura da própria seção | dê à seção o fundo da **anterior**; a cor nova fica só no palco |
| Marca do menu some no fundo claro | `mix-blend-mode` não atravessa um menu fixo com `z-index` | troque a cor por classe, conforme a seção que está atrás |
| Palavra, destaque e ponto em linhas separadas | `display: grid` no parágrafo transforma cada pedaço em um item | envolva tudo em um `<span>` |
| Terceira frase fora do centro no celular | larguras em `vw` contam a barra de rolagem | use `flex: 0 0 100%` do próprio trilho |
| Cartão passa por trás da logo em tela pequena | conteúdo mais alto que a tela | esmaeça o topo com `mask-image` ou reduza o conteúdo |
| * `sticky` não prende | algum pai com `overflow: hidden` | troque por `overflow: clip` |
| * Faixa vazia embaixo no celular | altura em `vh` | `lvh` no palco e `svh` no conteúdo |

## Imagens e vídeo

| Sintoma | Causa | Solução |
|---|---|---|
| Imagem nova não aparece | o navegador guardou a antiga | mude o `?v=` do arquivo |
| Fotos bonitas que não explicam o serviço | cena genérica | mostre o trabalho na tela, na mão ou na mesa |
| Tela dentro da foto com texto embaralhado | gerador não escreve interface | técnica da tela verde, em [imagens](04-imagens-e-videos.md) |
| Vídeo não avança no teste local | servidor sem suporte a trechos | use o `servidor.py` de [publicação](08-seo-e-publicacao.md) |
| Botão de tocar em cima da legenda | legenda queimada no quadro de capa | use outro quadro ou limpe a faixa |

## Teste

| Sintoma | Causa | Solução |
|---|---|---|
| Print cinza ou sem um elemento | captura feita antes de a página desenhar | espere e repita antes de concluir que é defeito |
| Tela cheia recusada | o navegador automático bloqueia | teste um botão simples; se também falhar, peça o clique à pessoa |
| Quadros por segundo baixos sem motivo | aba escondida ou computador ocupado | meça de novo com a aba visível |
| Página de teste não abre | o servidor local caiu | religue e confira o endereço antes de mexer no código |

## Direção

| Sintoma | Causa | Solução |
|---|---|---|
| Direção inteira recusada | tema inventado, sem perguntar o que a pessoa não gosta | pergunte antes e mostre só o topo |
| Cor da marca "não ficou legal" num elemento grande | cor forte em área grande de fundo | volte ao neutro e deixe a cor no detalhe |
| "Dois botões muito próximos" | repetição da ação na mesma tela | deixe só um, perto de quem o cita |
| Texto grande demais | tamanho escolhido só no computador | comece menor e confira a 390 px |
