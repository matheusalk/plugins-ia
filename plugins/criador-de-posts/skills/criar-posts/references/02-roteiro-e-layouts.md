# 2. Roteiro e layouts

## Formatos

| Formato | Tamanho | Cuidado |
|---|---|---|
| `feed` | 1080 × 1350 | A grade do perfil corta as laterais ou o topo: mantenha o essencial no centro |
| `quadrado` | 1080 × 1080 | Menos texto: título, imagem e uma linha |
| `stories` | 1080 × 1920 | O motor reserva 250 px no topo e 340 px na base, onde costuma ficar a interface |
| `paisagem` | 1200 × 628 | Imagem de um lado, texto do outro |

Outro tamanho: passe `formato=(largura, altura)`. Confirme as medidas do canal no dia da publicação, porque elas mudam.

## Estruturas

Escolha pela intenção, não pelo costume.

| Intenção | Sequência |
|---|---|
| Notícia | Capa, o que mudou, para quem vale, o que fazer, limite ou condição, chamada |
| Ensinar | Capa com o resultado, erro comum, passos, exemplo, chamada |
| Vender | Capa com o problema, custo do problema, solução, prova, oferta, chamada |
| Lista | Capa com o número, um item por arte, resumo, chamada |
| História | Capa com a cena, antes, virada, depois, lição, chamada |
| Post único | Uma promessa, uma imagem, uma chamada |

De cinco a oito artes cobrem a maioria dos carrosséis. Se um slide pode sair sem fazer falta, tire.

## Texto

- **Capa:** até 7 palavras. Uma palavra ou duas concentram o peso.
- **Título interno:** até 2 linhas, cerca de 18 letras por linha.
- **Corpo:** até 25 palavras por bloco.
- **A segunda arte precisa funcionar sozinha:** o aplicativo pode mostrá-la para quem passou direto pela capa.
- **Chamada:** um verbo e uma ação só.

## Tamanhos mínimos (1080 px de largura)

| Elemento | Tamanho |
|---|---|
| Palavra gigante | 130 a 420 px de altura |
| Título | 72 a 130 |
| Texto | 32 a 40 |
| Texto de cartão | 26 a 30 |
| Crédito | 22 |

## Layouts

Nunca repita o mesmo em artes vizinhas.

1. **Capa com palavra gigante:** objeto nos 60% de cima, frase curta, palavra enorme, apoio.
2. **Título em cima, objeto embaixo:** o padrão mais legível.
3. **Coluna:** texto em 45% da largura, objeto alto do outro lado, podendo sair do quadro.
4. **Foto com cartões:** foto larga no meio, dois cartões na base.
5. **Dado gigante:** um número ocupa meia arte; o objeto passa na frente.
6. **Passos:** até quatro linhas numeradas.
7. **Título embaixo:** imagem respira em cima. Bom para quebrar o ritmo.
8. **Chamada:** pergunta curta, botão, perfil.

## Ficha por arte

Preencha antes de gerar qualquer imagem. É ela que vira prompt e código.

```text
ARTE 3 de 6
Função: provar que o prazo é curto
Título: SEU PRAZO / ACABA HOJE
Texto: Pedidos feitos até as 18h saem no mesmo dia.
Layout: coluna, texto à esquerda
Objeto: ampulheta quase vazia, em pé, à direita, x 52-98%, y 38-100%
Apoio: chão (sombra="chao")
Receita: objeto que sai do quadro + reflexo
Emenda: a areia escorre para a arte 4
```
