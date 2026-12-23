# 3. Prompt de geração de imagem

Um bom prompt descreve **o que a câmera vê**, com medidas. Adjetivo como "bonito", "incrível" ou "profissional" não muda a imagem.

## Antes: decidir o tipo de arquivo

| Tipo | Quando | Fundo |
|---|---|---|
| **Cena inteira** | O ambiente conta a história, ou há vidro, fumaça, água e luz forte | Opaco, com área vazia para o texto |
| **Recorte** | O objeto vai ser movido, repetido ou passar na frente do texto | Transparente de verdade |
| **Faixa** | Cabo, fita ou corda que atravessa artes | Transparente, reta, na horizontal |
| **Tela** | Celular, TV ou placa que vai receber sua arte | Área em magenta puro #FF00FF |

**Regras de ouro**

- Um objeto por geração. Prancha com seis objetos dá a cada um um sexto dos pixels.
- Gere maior do que vai usar: 2K para capa e objeto principal.
- Fundo transparente **na geração**. Recortar fundo branco depois deixa franja em objeto claro.
- Vidro, fumaça, cabelo solto e água recortam mal: prefira a cena inteira.

## Modelo

```text
PEÇA: [capa / cena inteira / recorte / faixa / tela], [proporção].
IDEIA EM MINIATURA: [uma frase: o que se entende em um segundo].

LINGUAGEM: [uma só para a série].
COR DE DESTAQUE: [cor], só em [um objeto].

SUJEITO: [o que é], [forma], [material], [cor com #hex], [tamanho real], [um detalhe único].
AÇÃO: [um verbo], [direção], [inclinação em graus], [o que toca em quê].

CENÁRIO: [superfície], [fundo], [profundidade]   OU   fundo TRANSPARENTE real.

ENQUADRAMENTO (em % do quadro):
  Sujeito: x __ a __%, y __ a __%.
  Vazio para a logo: y 0 a 11%.
  Vazio para o título: x __ a __%, y __ a __%.
  Sai do quadro por: [lado, ou "nada sai"].

CÂMERA: lente [mm], altura [baixa / dos olhos / de cima, em graus], foco [tudo nítido / fundo desfocado].
LUZ: principal vinda de [alto à esquerda], a [50] graus, [suave / dura]; recorte [cor], de [lado].
ACABAMENTO: [técnica], [duas ou três texturas nomeadas].

[Se for recorte] Objeto inteiro com 6% de margem. Vãos transparentes. Sem chão, sem sombra projetada, sem halo.
[Se tiver tela] Tela lisa em magenta puro #FF00FF, sem reflexo colorido, com as quatro bordas visíveis.

NÃO INCLUIR: letras, números, logotipos, interface, marca d'água, [os riscos desta cena].
```

## Por que cada parte existe

| Parte | Problema que evita |
|---|---|
| Ideia em miniatura | Cena bonita que ninguém entende no celular |
| Material e detalhe único | Objeto genérico com cara de banco de imagem |
| Porcentagens | Objeto em cima do lugar do texto |
| Câmera | Objetos de gerações diferentes com perspectivas que não se encaixam |
| Luz com direção | Sombra do código para um lado e brilho do objeto para outro |
| Sem sombra projetada | Duas sombras na montagem |
| Não incluir | Letra inventada, marca falsa, mão extra |

## A luz do prompt e a do código são a mesma

| No código | No prompt |
|---|---|
| `direcao=225` | "luz principal do alto à esquerda" |
| `direcao=270` | "luz principal de cima, no centro" |
| `direcao=315` | "luz principal do alto à direita" |
| `direcao=90` a `135` | "contraluz, fonte atrás do objeto", com `sombra="chao"` |
| `altura=70` | "luz quase a pino, sombra curta" |
| `altura=30` | "luz rasante de fim de tarde, sombra longa" |
| `suavidade=.8` | "softbox grande, sombra difusa" |
| `suavidade=.1` | "luz dura, sombra de borda nítida" |

Se a imagem veio com outra luz, **mude o código**, não a imagem: olhe onde está o brilho no objeto e ajuste `direcao`.

## Manter o mesmo personagem ou objeto

Use a primeira imagem como referência e escreva três listas:

```text
REFERÊNCIA 1 = identidade.
MANTER: [forma, cor, material, detalhe único].
MUDAR: [pose, ângulo, objeto na mão].
NÃO TRAZER: [fundo, objetos e luz da referência].
```

Com mais de uma referência, dê uma função a cada arquivo: identidade, roupa, logo, cenário.

## Exemplos

### Recorte: delivery de sopa, tema "chega quente"

```text
PEÇA: recorte principal de capa, 4:5, fundo TRANSPARENTE real.
IDEIA EM MINIATURA: a sopa chega tão quente que o pote parece um motor ligado.

LINGUAGEM: fotografia publicitária de produto com exagero físico.
COR DE DESTAQUE: laranja #FF7A1A, só na borda interna do pote.

SUJEITO: pote de cerâmica grafite fosca com 16 cm de largura, tampa de madeira clara entreaberta, sopa de abóbora cremosa visível na fresta, uma gota escorrendo pela lateral direita.
AÇÃO: a tampa é empurrada para cima pelo calor, inclinada 18 graus para a direita, apoiada só na borda esquerda.

ENQUADRAMENTO: pote inteiro, x 12 a 88%, y 14 a 94%. Nada sai do quadro.

CÂMERA: lente 85 mm, 15 graus de cima, tudo nítido.
LUZ: principal do alto à esquerda, a 50 graus, softbox média; recorte laranja fraco, da direita.
ACABAMENTO: fotografia de estúdio, microtextura da cerâmica, veios da madeira, brilho úmido na sopa.

Objeto inteiro com 6% de margem. Sem chão, sem sombra projetada, sem halo, sem vapor.

NÃO INCLUIR: letras, números, logotipos, talheres, mãos, mesa, marca d'água.
```

O vapor ficou de fora porque recorta mal. Ele entra na montagem ou em uma cena inteira.

### Cena inteira: clínica veterinária, "a consulta sem medo"

```text
PEÇA: cena inteira para arte 4:5, fundo opaco.
IDEIA EM MINIATURA: o gato entra na clínica como quem chega a um hotel.

LINGUAGEM: cenário de estúdio em miniatura, tudo em verde-sálvia #9DB5A0.
COR DE DESTAQUE: amarelo #F5C542, só na mala.

SUJEITO: gato cinza de pelo curto, de pé nas quatro patas, coleira fina, olhar calmo para a frente.
AÇÃO: ele cruza uma porta giratória da esquerda para a direita, puxando uma mala pequena amarela presa à coleira.

CENÁRIO: saguão simples, piso liso com reflexo leve, porta giratória e um balcão baixo, tudo no mesmo verde.

ENQUADRAMENTO: gato e mala em x 25 a 80%, y 48 a 88%. Vazio e liso em y 0 a 42%, para logo e título.

CÂMERA: lente 50 mm, na altura do gato, tudo nítido.
LUZ: principal do alto à direita, a 45 graus, suave; sombra de contato sob as quatro patas.
ACABAMENTO: fotografia de maquete, pintura fosca, pelo com fios visíveis.

NÃO INCLUIR: letras, placas, logotipos, pessoas, outros animais, marca d'água.
```

### Tela: aplicativo de finanças

```text
PEÇA: cena inteira, 4:5. IDEIA EM MINIATURA: o orçamento cabe na palma da mão.
SUJEITO: mão adulta segurando um celular grafite na vertical, polegar encostado na borda direita da tela.
TELA: lisa, em magenta puro #FF00FF, sem reflexo, com as quatro bordas visíveis e só o polegar à frente.
ENQUADRAMENTO: celular em x 45 a 95%, y 25 a 95%, inclinado 8 graus. Vazio em x 0 a 42%.
CÂMERA: lente 70 mm, de frente. LUZ: do alto à esquerda, a 50 graus, suave. FUNDO: azul-petróleo #0E3A43 liso.
NÃO INCLUIR: letras, ícones, interface, logotipos, segundo celular.
```

### Faixa que atravessa artes

```text
PEÇA: faixa horizontal reta, proporção 21:9, fundo TRANSPARENTE real.
SUJEITO: corda náutica trançada de algodão cru com um fio vermelho, da borda esquerda à direita sem interrupção, espessura constante, perfeitamente reta e centralizada.
LUZ: uniforme, de cima. As pontas direita e esquerda são contínuas, para repetir sem emenda.
NÃO INCLUIR: nós, sombra, curvas, letras.
```

## Quando a imagem sai errada

| Defeito | Correção no prompt |
|---|---|
| Invadiu a área do texto | Repita a zona vazia em % e diga "fundo liso e contínuo, sem objetos" |
| Mão com erro | Diga quantas mãos e dedos, o que cada uma segura e o ângulo |
| Fundo não é transparente | Peça "PNG com canal alfa"; se não vier, use fundo de cor oposta ao objeto e remova depois |
| Tela com textura | "Magenta chapado, sem brilho, sem degradê" |
| Aspecto plástico | Nomeie duas imperfeições reais: risco fino, poeira, costura |
| Muita coisa na cena | Corte para um sujeito, uma ação e um lugar |
| Personagem mudou | Use a referência e as três listas |

Mude **uma coisa por tentativa**. Mudar tudo não ensina o que funcionou. Depois de duas tentativas ruins, a ideia é que precisa mudar.

## Ao receber cada imagem

```python
from motor import abrir, halo, limpar_borda
im = abrir("imagens/pote.png")
print(im.size, im.getchannel("A").getextrema())   # (0, 255) = tem transparência
print(halo(im))                                   # acima de 40: franja clara, use limpar_borda(im)
```

Veja também o recorte sobre um fundo vermelho: vão preenchido e resto de fundo aparecem na hora. `halo` acusa só franja clara; objeto com contorno branco de propósito também dá número alto.
