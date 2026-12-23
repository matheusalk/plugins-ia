# 5. Luz, sombra e física

Montagem parece falsa quando a física não fecha: sombra para dois lados, objeto que não encosta, tudo com o mesmo desfoque. Aqui está como fechar.

## Uma luz para a arte toda

```python
luz = Luz(direcao=225, altura=50, suavidade=.5, forca=.45, cor="#101828")
```

| Parâmetro | Significa | Efeito |
|---|---|---|
| `direcao` | De onde a luz vem: 225 alto à esquerda, 270 de cima, 315 alto à direita | A sombra cai do lado oposto |
| `altura` | Graus acima do plano | 75 dá sombra curta; 25 dá sombra longa |
| `suavidade` | Tamanho da fonte de luz | 0 tem borda nítida; 1 é difusa |
| `forca` | Opacidade máxima | .3 a .5 em fundo claro; .6 a .9 em fundo escuro |
| `cor` | Cor da sombra | A cor do fundo bem escurecida, nunca preto puro |

**Receitas de luz**

| Clima | Valores |
|---|---|
| Estúdio limpo | `Luz(225, 55, .6, .4)` |
| Sol forte | `Luz(315, 40, .08, .55)` |
| Fim de tarde | `Luz(200, 22, .25, .45, "#3A2010")` |
| Dramático | `Luz(300, 35, .3, .85, "#000000")` |
| Nublado, suave | `Luz(270, 75, 1, .3)` |
| Contraluz (objeto no chão) | `Luz(110, 40, .4, .45)` |

## As três leis da sombra

1. **Distância desloca.** Quanto mais longe do plano, mais a sombra se afasta: deslocamento = distância ÷ tangente(altura).
2. **Distância desfoca.** Perto é nítida, longe é difusa. O tamanho da fonte multiplica esse efeito.
3. **Distância clareia.** A luz do ambiente entra por baixo.

O motor aplica as três a partir de `distancia`. Por isso basta dizer **a que altura o objeto está**.

| Situação | `distancia` |
|---|---|
| Papel colado, fita | 2 a 4 |
| Foto impressa, adesivo grosso | 6 a 10 |
| Cartão de interface | 12 a 20 |
| Recorte solto | 24 a 40 |
| Objeto flutuando | 60 a 120 |

Dois objetos na mesma altura usam a mesma `distancia`. O que está por cima de outro usa um valor maior.

### Fazer à mão, sem o motor

Para luz a 50 graus e suavidade média, vinda do alto à esquerda:

| Altura | Deslocar X, Y | Desfoque | Opacidade |
|---|---|---|---|
| 3 px | 2, 2 | 2 | 44% |
| 10 px | 6, 6 | 4 | 42% |
| 24 px | 14, 14 | 8 | 39% |
| 80 px | 47, 47 | 26 | 30% |

## Parede ou chão

Pergunte: **o que está recebendo a sombra?**

- **Plano de frente** (parede, folha, fundo): `sombra="parede"`. A sombra tem a mesma forma do objeto, deslocada.
- **Piso** (objeto em pé): `sombra="chao"`. A sombra se deita a partir do ponto de apoio.
- **Nada por perto** (céu, espaço, fundo abstrato): `sombra=None`. Sem superfície, não existe sombra.

Usar sombra de parede em objeto que está em pé é o erro mais comum.

### A sombra no chão tem duas partes

1. **Contato:** linha escura e estreita onde o objeto toca. Sem ela, ele flutua. O motor encontra cada pé, roda ou base sozinho, inclusive quando um está mais ao fundo.
2. **Projetada:** a silhueta deitada, nítida no pé e difusa na ponta.

```python
p.objeto(cadeira, x=300, y=1180, sombra="chao", chao=.35)
```

`chao` é a inclinação da câmera: .15 com a câmera no chão, .35 na altura da mesa, .6 olhando de cima. Use o mesmo valor em todos os objetos da cena e combine com a câmera do prompt.

**Limites:** a projeção usa a silhueta de frente. Fica ótima em objeto em pé e razoável em pessoa. Para objeto muito profundo, como um carro em três quartos, use luz alta (`altura` acima de 60) para a sombra ficar curta, ou peça a cena inteira com a sombra pronta.

## Reflexo

```python
p.objeto(frasco, 400, 1150, sombra="chao", reflexo=.25)
```

- Só em superfície lisa: vidro, piso polido, água, metal.
- De .1 a .2 parece piso encerado; de .3 a .5, espelho.
- Reflexo e sombra existem juntos. O reflexo desce reto; a sombra segue a luz.

## Luz do ambiente no objeto

- **`envolver`** faz a claridade do fundo vazar na borda. Use .3 a .6 quando o fundo é claro ou colorido. Objeto com partes finas pede menos.
- **`brilho`** soma luz colorida ao fundo. Se há um objeto aceso, ponha o brilho no centro dele, antes de desenhá-lo.
- A luz que um objeto emite também ilumina os vizinhos: aplique um `brilho` fraco (.1 a .2) por cima, depois dos objetos e **antes dos textos**, para não tingir a letra.

```python
p = Peca(marca, "escuro", "feed", luz)                      # tema de letra clara
p.fundo("#0B0F14").brilho(540, 620, 480, "#FF9A3C", .45)   # atrás
p.objeto(lampada, 420, 420, sombra=None)
p.brilho(540, 620, 260, "#FF9A3C", .15)                    # vaza na frente
p.titulo(["Uma ideia", "por dia"], y=980)                  # letra limpa
```

## Peso, gravidade e movimento

A sombra convence o olho, mas é a pose que conta a física. Resolva no prompt:

| Quero passar | Como mostrar |
|---|---|
| Peso | Superfície cede, dedos apertam, corda estica, contato largo |
| Leveza | Poucos pontos de contato, tecido solto, sombra longe e difusa |
| Queda | Inclinação de 15 a 30 graus, partes soltas atrasadas, espaço vazio embaixo |
| Velocidade | Inclinado para a frente, fundo com desfoque na direção do movimento |
| Impacto | Fragmentos maiores perto do centro e menores longe, em raios |
| Tensão | O instante **antes**: o dedo quase toca, a tampa quase cai |

**Equilíbrio:** trace uma linha do centro do objeto para baixo. Se ela cai fora da base, ele está caindo; ou incline de propósito, ou dê um apoio.

**Fragmentos:** varie tamanho (grande, médio, pequeno, na proporção 1:3:9), giro e foco. Todos iguais parecem carimbo.

## Escala e perspectiva

- Objetos na mesma cena precisam da **mesma altura de câmera**. Um visto de cima e outro de frente não combinam, por melhor que seja a sombra.
- No mesmo piso, o que está mais longe fica menor **e mais alto** no quadro.
- Mais longe também é mais claro, menos contrastado e mais azulado: `distanciar`.
- Exagero de escala é um recurso, desde que seja grande. Objeto 5 vezes maior é ideia; 1,3 vez é erro.

## Diagnóstico rápido

| Parece... | Causa provável | Correção |
|---|---|---|
| Adesivo colado | Borda dura, sem luz do fundo | `envolver`, grão comum |
| Flutuando | Falta contato | `sombra="chao"` e conferir o `y` do piso |
| Dois sóis | Brilho e sombra discordam | Ajustar `direcao` ao brilho do objeto |
| Sujo | Sombra preta demais | Cor da sombra puxada do fundo, `forca` menor |
| Plano | Tudo na mesma altura | Variar `distancia` entre camadas |
| Colagem sem querer | Cor e grão diferentes | `igualar_cor`, `grao` |
