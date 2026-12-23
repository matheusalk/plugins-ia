# 4. Montagem em camadas

A ordem das chamadas é a ordem das camadas. O que é chamado depois fica na frente.

```text
6  grão e acabamento          p.grao()
5  cartões, botões, logo      p.cartao()  p.botao()  p.logo()
4  texto                      p.titulo()  p.texto()  p.palavra()
3  objetos, com sombra        p.objeto()
2  luz e véu de leitura       p.brilho()  p.veu()
1  fundo ou cena              p.fundo()   p.cena()
```

## Exemplo completo

```python
from motor import *

marca = Marca("marca.json")
luz = Luz(direcao=225, altura=50, suavidade=.5)      # a mesma do prompt

def capa():
    p = Peca(marca, "claro", "feed", luz)
    p.fundo("fundo", ate="#DDD6C8", angulo=90)
    p.logo()
    p.titulo(["Chega quente", "ou é de graça"], y=200)
    pote = recorte("imagens/pote.png", altura=720)
    p.objeto(pote, x=300, y=1240, sombra="chao", reflexo=.15)
    return p

exportar([capa()], "saida")
```

`exportar` salva os PNG, uma prévia em grade e uma faixa com todas as artes lado a lado. Se houver aviso, ele para e mostra a lista.

## Posição

- `x, y` é o canto superior esquerdo do objeto **visível**: `recorte` corta a sobra transparente.
- Com `sombra="chao"`, `y` é a **linha do piso**. Objetos no mesmo piso usam o mesmo `y`.
- O objeto pode sair do quadro: `x=-60` ou `x=800` com 400 de largura. Cortar de 10% a 30% dá escala. Evite deixar só uma lasca, entre 1% e 5%: parece erro.
- Para centralizar: `x = (p.lw - im.width) // 2`.

## Sobrepor

Sobreposição cria profundidade quando três sinais concordam:

1. **Cobertura:** o da frente cobre uma parte clara do de trás. Entre 10% e 25% parece intenção; 2% parece descuido.
2. **Sombra:** o da frente projeta sombra no de trás.
3. **Escala e nitidez:** o da frente é maior e mais nítido.

### Objeto na frente da palavra

```python
p.palavra("HÁBITO", y=830, frente=(halter, 560, 400))
```

A sombra cai **só nas letras**, porque o resto do fundo está mais longe. O motor avisa se mais de 25% da palavra ficar coberta. Cubra o topo ou a base da letra; o miolo é o que a identifica.

### Objeto atrás e na frente (sanduíche)

O objeto passa por trás de uma letra e na frente de outra. Desenhe três vezes:

```python
p.objeto(cobra, x, y, sombra="parede")                 # 1. inteiro, atrás
g = p.letras("CURVA", largura=930, cor="destaque")
colar(p.im, g, 74, 830)                                # 2. palavra
frente = cobra.crop((0, 0, cobra.width // 2, cobra.height))
p.objeto(frente, x, y, sombra="parede", pode_cobrir=True)   # 3. só a metade da frente
```

Faça o corte onde o objeto cruza a **borda de uma letra**; no meio da letra a emenda aparece.

### Objeto que sai de um cartão ou de uma tela

Desenhe o cartão, recorte o objeto na borda dele e desenhe por cima a parte que escapa:

```python
p.painel((90, 600, 990, 1150))
p.objeto(produto, 380, 430, sombra="parede", distancia=60)  # começa 170 px acima do cartão
```

## Continuidade entre artes

```python
p = Peca(marca, "claro", "feed", luz, slides=3)
corda = fio("imagens/corda.png", [(-60, 900), (900, 700), (1900, 980), (3300, 760)], (p.w, p.h), espessura=80)
p.fundo().objeto(corda, 0, 0, sombra="parede", distancia=8)
for i in range(3):
    p.logo(slide=i)
p.titulo(["Primeira", "parte"], y=200, x=p.lw * 0 + p.m)
p.titulo(["Segunda", "parte"], y=200, x=p.lw * 1 + p.m)
exportar([p])                                                # corta em três PNG
```

- O que cruza precisa **começar e terminar em algo**: mão, tomada, borda.
- Deixe a maior parte do objeto em uma arte e de 15% a 35% na vizinha.
- Texto nunca cruza a emenda.
- Fundo da mesma origem nas artes vizinhas. Dois degradês separados mostram a divisão.

## Trocar a tela de um aparelho

```python
arte = Peca(marca, "claro", (720, 1480)).fundo()           # do tamanho da tela
arte.texto(60, 200, "Saldo do mês", 48)
cena = trocar_tela("imagens/mao-celular.png", arte.im)
p.cena(cena)
```

A troca usa a cor magenta, então dedos na frente continuam na frente. Desenhe a arte na **mesma proporção** da tela, senão ela estica. Prefira texto grande: na arte final a tela tem poucos centímetros.

## Aplicar arte em superfície

Para carimbo em caixa, adesivo em carro ou texto em cartão, dê os quatro cantos na ordem: superior esquerdo, superior direito, inferior direito, inferior esquerdo.

```python
selo = perspectiva("imagens/selo.png", [(515, 944), (764, 962), (752, 1145), (502, 1116)], (p.w, p.h))
p.im.alpha_composite(selo)
```

Se a superfície for enrugada ou brilhante, use opacidade de 85% a 92% para a textura aparecer.

## Integrar o recorte à cena

Aplique nesta ordem e com moderação:

| Passo | Função | Valor inicial |
|---|---|---|
| 1. Tirar franja | `limpar_borda(im)` | 1 px, só se precisar |
| 2. Aproximar a cor | `igualar_cor(im, cena, .3)` | .2 a .4; em produto, até .15 |
| 3. Distância | `distanciar(im, "#C8D4E0", .3)` | só para o que está longe |
| 4. Foco | `desfocar(im, 4)` | 2 a 6 no fundo, 8 a 20 colado na câmera |
| 5. Luz na borda | `objeto(..., envolver=.4)` | .3 a .6, com fundo claro ou colorido |
| 6. Sombra | `objeto(..., sombra=...)` | ver a referência 5 |
| 7. Grão comum | `p.grao(1.6)` | 1 a 3, sempre por último |

O grão é o que mais une: foto, 3D e desenho passam a ter a mesma textura.

## Leitura sobre imagem

Quando o fundo atrapalha o texto, tente nesta ordem:

1. mover o texto para a área lisa;
2. gerar de novo com a zona vazia maior;
3. `p.veu(0, 500, .85, 0)`: degradê da cor do fundo, forte em cima e sumindo;
4. colocar o texto em cartão ou caixa.

Contorno e brilho na letra ficam para o último caso: quase sempre pioram.

## Avisos do motor

| Aviso | O que fazer |
|---|---|
| contraste | Trocar a cor, pôr véu ou caixa |
| texto pequeno | Cortar palavras antes de reduzir letra |
| texto fora da margem | Reduzir ou quebrar a linha |
| textos encostados | Usar o `y` que a função anterior devolve |
| objeto cobre texto | Mover; se for de propósito, `pode_cobrir=True` |
| recorte ampliado | Gerar maior; não esticar |
| cena deixa borda vazia | Aumentar o `zoom` |
| cartão estoura | Encurtar o texto ou aumentar o cartão |
| área coberta pelo aplicativo | Trazer o texto para o meio do story |
