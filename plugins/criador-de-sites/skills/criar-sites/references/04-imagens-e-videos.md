# 4. Imagens e vídeos

## Antes de gerar

1. Liste cada imagem: onde entra, proporção, o que mostra e o que o texto ao lado diz.
2. Veja o preço no gerador e diga o total à pessoa.
3. Gere **uma por vez**, mostre e só então vá para a próxima.
4. Foto real da pessoa, do produto e do lugar ganha de imagem gerada. Nunca gere o rosto de quem assina a empresa.
5. Não use rosto, marca ou foto de terceiros sem autorização.

## Receita do prompt

Escreva em inglês, nesta ordem. [testado]

```text
[TIPO DE FOTO], [orientação].
[SUJEITO] [FAZENDO O QUÊ], [posição da câmera].
[O DETALHE que conta a história].
[FUNDO] com a cor [#HEX]; [LUZ PRINCIPAL] vinda de [LADO]; [LUZ DE COR] [#HEX] em [ONDE].
Shot on [LENTE], [ABERTURA], [TEXTURA], fine film grain, [CLIMA].
[ENQUADRAMENTO: onde fica o sujeito e onde fica o vazio].
No text, no logos, no watermark.
```

**A unidade vem da repetição:** fundo, luz, lente e clima são **iguais** em todos os prompts da série. Só mudam o sujeito e o detalhe.

### Exemplo usado no projeto de origem [testado]

Só as cores da marca foram trocadas por campos.

```text
Cinematic editorial photograph, vertical. Over-the-shoulder view of a video editor
at a dark desk at night, seen from behind and slightly to the side, hand on the mouse,
in front of one large monitor. The monitor is sharp, bright and fills most of the frame:
a professional video editing application with a dark interface, a big preview window at
the top showing a vibrant product commercial (a sleek white running shoe on a saturated
background with a splash of light), and below it a detailed multi-track timeline with
colourful clip thumbnails, audio waveforms, cut marks and a bright playhead.
Interface without readable words. Near-black room (#FUNDO), spill light in the brand
colour (#MARCA) and faint warm light from the upper left. Shot on 35mm, f/2.8, realistic,
fine film grain, restrained premium mood. No logos, no watermark.
```

Troque o sujeito, o detalhe, `#FUNDO` e `#MARCA`.

### Outros moldes [recomendação]

**Produto em estúdio**

```text
Premium product photograph, vertical. [PRODUCT] standing on [SURFACE], seen slightly from
below. Soft key light from the upper left, thin rim light in [BRAND COLOR #HEX] from behind,
background [#HEX] fading to darker edges. Realistic materials, subtle reflection on the
surface. Product fully inside the frame, centered, empty space above it. Shot on 85mm, f/4.
No text, no extra objects, no watermark.
```

**Ambiente para o fundo do topo**

```text
Wide cinematic photograph of [PLACE] at [TIME OF DAY]. All detail in the lower 40% of the
frame; the upper 60% is smooth [SKY / WALL] in [#HEX], empty for a title. Light from the
left. Natural colours, fine grain. No people, no text, no signs.
```

## O detalhe tem que mostrar o serviço

[testado] A primeira série de fotos era bonita, mas não explicava nada: uma pessoa no sofá olhando o celular não diz "tráfego pago". Trocar por **telas que mostram o trabalho** resolveu. Teste: cubra o texto. A imagem ainda diz do que se trata?

## Tela real dentro da foto (técnica da tela verde) [testado]

Gerador de imagem erra texto e interface. Quando a tela precisa mostrar algo legível:

1. Gere a foto com a tela em **verde liso**:

```text
The whole monitor screen is one flat, uniform, pure green (#00ff00) rectangle, completely
empty, with all four corners visible and nothing overlapping it. No green light spill on
the desk or hands.
```

2. Monte a tela de verdade em HTML ou no próprio sistema e tire um print.
3. Encaixe o print nos quatro cantos do verde:

```python
# arquivo: encaixar_tela.py
# uso: python encaixar_tela.py foto.png tela.png saida.png
import sys
import numpy as np
from PIL import Image, ImageFilter

foto, tela = (Image.open(p).convert("RGB") for p in sys.argv[1:3])
a = np.asarray(foto).astype(int)
verde = (a[..., 1] > 120) & (a[..., 1] - np.maximum(a[..., 0], a[..., 2]) > 60)
ys, xs = np.nonzero(verde)
if len(xs) < 500:
    sys.exit("Não achei uma tela verde na foto.")

# cantos: extremos das somas e diferenças (serve para tela pouco inclinada)
s, d = xs + ys, xs - ys
cantos = [(xs[i], ys[i]) for i in (s.argmin(), d.argmax(), s.argmax(), d.argmin())]
w, h = tela.size
origem = [(0, 0), (w, 0), (w, h), (0, h)]

# perspectiva: de cada ponto da foto para o ponto da tela
m, v = [], []
for (x, y), (u, t) in zip(cantos, origem):
    m += [[x, y, 1, 0, 0, 0, -u * x, -u * y], [0, 0, 0, x, y, 1, -t * x, -t * y]]
    v += [u, t]
coef = np.linalg.solve(np.array(m, float), np.array(v, float))
encaixada = tela.transform(foto.size, Image.PERSPECTIVE, coef, Image.BICUBIC)

mascara = Image.fromarray((verde * 255).astype("uint8")).filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(1))
Image.composite(encaixada, foto, mascara).save(sys.argv[3])
print("cantos:", [(int(x), int(y)) for x, y in cantos])
```

Depois baixe um pouco o brilho da tela, para ela não parecer colada.

## Preparar para o site

```python
# arquivo: preparar_imagens.py
# uso: python preparar_imagens.py originais/ assets/   (gera nome.webp e nome-cel.webp)
import sys
from pathlib import Path
from PIL import Image

entrada, saida = map(Path, sys.argv[1:3])
saida.mkdir(parents=True, exist_ok=True)
for p in sorted(entrada.iterdir()):
    if p.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp"}:
        continue
    im = Image.open(p)
    im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
    for sufixo, lado in (("", 1600), ("-cel", 900)):
        c = im.copy()
        c.thumbnail((lado, lado))
        c.save(saida / f"{p.stem}{sufixo}.webp", quality=84, method=6)
    print(p.name, "ok")
```

Guarde sempre o original fora da pasta do site.

## Vídeo

- **Primeiro a imagem, depois o vídeo.** Vídeo custa muito mais. Aprove o quadro inicial antes. [recomendação]
- **Vídeo de fundo:** sem som, curto, em loop, até uns 6 MB. [recomendação]
- **Vídeo com fala:** com som, só toca no clique, com capa, duração visível e legenda. [testado]
- **Comece a tocar sem baixar tudo:** o arquivo precisa de `faststart`. [testado]

```bash
ffmpeg -i original.mp4 -c:v libx264 -crf 23 -preset slow -pix_fmt yuv420p -c:a aac -b:a 128k -movflags +faststart video.mp4
```

```bash
ffmpeg -ss 1 -i video.mp4 -frames:v 1 capa.png
```

**Capa:** se o quadro escolhido tem legenda queimada, ela briga com o botão de tocar. Use um quadro sem legenda ou limpe essa faixa. [testado]

**Movimento por prompt** [recomendação]: descreva uma só ação, diga que a câmera é fixa ou qual movimento faz, e que o primeiro quadro é a imagem aprovada.

```text
Starting from the reference image. Locked camera. [ONE SLOW ACTION]. Light and colours stay
exactly the same. No cuts, no new objects, no text. The last frame settles and holds still.
```
