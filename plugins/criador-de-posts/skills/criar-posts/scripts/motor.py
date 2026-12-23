"""Motor de montagem de posts para qualquer marca.

Ideia central: a marca (letra, cores, logo) vem de marca.json e a física vem de UMA luz por peça.
A ordem das chamadas é a ordem das camadas: o que é chamado depois fica na frente.
Medidas em pixels. y cresce para baixo. Ângulos em graus, sentido horário, 0 = direita.
"""
import json
import warnings
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageChops, ImageColor, ImageDraw, ImageFilter, ImageFont, ImageOps
from scipy.spatial import cKDTree

LANCZOS, BICUBICO = Image.Resampling.LANCZOS, Image.Resampling.BICUBIC
FORMATOS = {"feed": (1080, 1350), "quadrado": (1080, 1080), "stories": (1080, 1920), "paisagem": (1200, 628)}
# faixas que a interface do aplicativo costuma cobrir: (topo, base)
RESERVA = {"stories": (250, 340)}


# ------------------------------------------------------------------ marca
class Marca:
    """Lê marca.json. Caminhos são relativos ao arquivo."""

    def __init__(self, caminho="marca.json"):
        self.pasta = Path(caminho).resolve().parent
        self.d = json.loads(Path(caminho).read_text(encoding="utf-8"))
        for tema, c in self.d["temas"].items():
            faltam = {"fundo", "texto", "apoio", "destaque", "cartao", "texto_cartao", "botao", "texto_botao"} - set(c)
            if faltam:
                raise ValueError(f"tema '{tema}' sem as cores: {sorted(faltam)}")

    def cores(self, tema):
        return self.d["temas"][tema]

    def fonte(self, papel, corpo, peso=None):
        f = self.d["fontes"][papel]
        return _fonte(str(self.pasta), json.dumps(f["arquivo"]), round(corpo), peso or f.get("peso", 700))


@lru_cache(maxsize=None)
def _fonte(pasta, arquivo, corpo, peso):
    a = json.loads(arquivo)
    if isinstance(a, dict):  # um arquivo por peso: {"400": "...", "700": "..."}
        a = a[min(a, key=lambda k: abs(int(k) - peso))]
    local = Path(pasta) / a
    try:
        f = ImageFont.truetype(str(local) if local.exists() else a, corpo)  # nome solto = fonte do sistema
    except OSError:
        warnings.warn(f"fonte '{a}' não encontrada em {pasta}: usando uma fonte provisória")
        return ImageFont.load_default(corpo)
    try:
        eixos = f.get_variation_axes()
    except (OSError, NotImplementedError):
        return f  # fonte de peso único
    nome = lambda e: (e["name"].decode() if isinstance(e["name"], bytes) else str(e["name"])).lower()
    f.set_variation_by_axes([min(max(peso, e["minimum"]), e["maximum"]) if "weight" in nome(e) else e["default"] for e in eixos])
    return f


# ------------------------------------------------------------------ luz
@dataclass
class Luz:
    """A única luz da peça. Tudo que projeta sombra usa esta luz.

    direcao: de onde a luz vem (225 = alto à esquerda, 270 = de cima, 315 = alto à direita).
    altura: graus acima do plano. 75 = quase a pino, sombra curta. 25 = rasante, sombra longa.
    suavidade: 0 = sol ou refletor duro, 1 = céu nublado ou softbox grande.
    forca: opacidade máxima da sombra (0 a 1). cor: cor da SOMBRA, nunca preto puro.
    """
    direcao: float = 225
    altura: float = 50
    suavidade: float = .5
    forca: float = .45
    cor: str = "#101828"

    def vetor(self, distancia):
        """Deslocamento da sombra de um objeto a `distancia` px do plano."""
        r = distancia / np.tan(np.radians(np.clip(self.altura, 10, 85)))
        a = np.radians(self.direcao)
        return -np.cos(a) * r, -np.sin(a) * r

    def penumbra(self, distancia):
        """Quanto mais longe do plano e maior a fonte, mais difusa a sombra."""
        return .8 + distancia * (.06 + .5 * self.suavidade)


# ------------------------------------------------------------------ utilidades
def rgb(c):
    return ImageColor.getrgb(c)[:3] if isinstance(c, str) else tuple(c[:3])


def abrir(im):
    if isinstance(im, Image.Image):
        return im.convert("RGBA")
    with Image.open(im) as a:
        return ImageOps.exif_transpose(a).convert("RGBA")


def aparar(im, limiar=16):
    """Corta a sobra transparente, para x, y e base se referirem ao objeto visível."""
    caixa = im.getchannel("A").point(lambda v: 255 if v > limiar else 0).getbbox()
    if not caixa:
        raise ValueError("imagem sem nada visível: o fundo transparente veio vazio?")
    return im.crop(caixa)


def recorte(im, largura=None, altura=None, giro=0, espelhar=False):
    im = aparar(abrir(im))
    if espelhar:
        im = ImageOps.mirror(im)
    k = min(v for v in ((largura or 1e9) / im.width, (altura or 1e9) / im.height))
    if k < 1e6:
        if k > 1.15:
            warnings.warn(f"recorte ampliado {k:.2f}x: gere uma imagem maior")
        im = _pre(im, lambda a: a.resize((max(1, round(im.width * k)), max(1, round(im.height * k))), LANCZOS))
    if giro:
        im = aparar(_pre(im, lambda a: a.rotate(-giro, BICUBICO, expand=True)))
    return im


def _pre(im, f):
    """Aplica f com cor pré-multiplicada: evita franja clara ou escura na borda."""
    a = np.asarray(im, np.float32)
    al = a[..., 3:] / 255
    canais = [f(Image.fromarray(c)) for c in (*np.moveaxis(a[..., :3] * al, 2, 0), a[..., 3])]
    c = np.stack([np.asarray(x, np.float32) for x in canais], 2)
    al = np.clip(c[..., 3:], 0, 255)
    cor = np.where(al > .5, c[..., :3] * 255 / np.maximum(al, .5), 0)
    return Image.fromarray(np.uint8(np.clip(np.concatenate([cor, al], 2) + .5, 0, 255)), "RGBA")


def limpar_borda(im, px=1):
    """Encolhe a máscara e suaviza: remove halo de recorte mal feito."""
    im = abrir(im)
    a = cv2.erode(np.asarray(im.getchannel("A")), np.ones((3, 3), np.uint8), iterations=px)
    im.putalpha(Image.fromarray(cv2.GaussianBlur(a, (0, 0), .7)))
    return im


def halo(im):
    """Mede franja clara: diferença de brilho entre a borda semitransparente e o miolo. Acima de 40, limpe."""
    a = np.asarray(abrir(im), float)
    al = a[..., 3]
    dentro = cv2.erode(np.uint8(al > 250), np.ones((9, 9), np.uint8)) > 0
    anel = (cv2.dilate(np.uint8(dentro), np.ones((13, 13), np.uint8)) > 0) & dentro
    borda = (al > 30) & (al < 225)
    if borda.sum() < 50 or anel.sum() < 50:
        return 0.0
    lum = a[..., :3] @ [.299, .587, .114]
    return float(lum[borda].mean() - lum[dentro].mean())


def _lum(c):
    v = np.asarray(c, float) / 255
    v = np.where(v <= .04045, v / 12.92, ((v + .055) / 1.055) ** 2.4)
    return v @ [.2126, .7152, .0722]


def contraste(a, b):
    a, b = _lum(a), _lum(b)
    return (np.maximum(a, b) + .05) / (np.minimum(a, b) + .05)


# ------------------------------------------------------------------ peça
class Peca:
    """Uma arte. Para continuidade entre slides, use slides=N e depois cortar()."""

    def __init__(self, marca, tema="claro", formato="feed", luz=None, slides=1):
        self.marca, self.tema, self.c = marca, tema, marca.cores(tema)
        lw, self.h = FORMATOS[formato] if isinstance(formato, str) else formato
        self.lw, self.w, self.n = lw, lw * slides, slides
        self.topo, self.base = RESERVA.get(formato, (0, 0)) if isinstance(formato, str) else (0, 0)
        self.luz = luz or Luz()
        self.m = marca.d.get("margem", 74)
        self.im = Image.new("RGBA", (self.w, self.h), self.c["fundo"])
        self.textos, self.avisos = [], []

    def cor(self, c):
        return self.c.get(c, c)

    # ---- camada 1: fundo
    def fundo(self, cor="fundo", ate=None, angulo=90, grao=1.2, semente=1):
        """Cor chapada ou degradê, com grão leve para não formar faixas."""
        a = np.array(rgb(self.cor(cor)), float)
        if ate:
            y, x = np.mgrid[0:self.h, 0:self.w]
            t = np.radians(angulo)
            p = x * np.cos(t) + y * np.sin(t)
            p = ((p - p.min()) / np.ptp(p))[..., None]
            a = a * (1 - p) + np.array(rgb(self.cor(ate)), float) * p
        else:
            a = np.broadcast_to(a, (self.h, self.w, 3))
        r = np.random.default_rng(semente).normal(0, grao, (self.h, self.w, 1))
        self.im = Image.fromarray(np.uint8(np.clip(a + r, 0, 255))).convert("RGBA")
        return self

    def cena(self, im, zoom=1.0, dx=0, dy=0, desfoque=0):
        """Imagem de ponta a ponta. dx e dy deslocam sem deixar buraco: aumente o zoom se avisar."""
        im = ImageOps.fit(abrir(im), (round(self.w * zoom), round(self.h * zoom)), LANCZOS)
        x, y = (self.w - im.width) // 2 + dx, (self.h - im.height) // 2 + dy
        if x > 0 or y > 0 or x + im.width < self.w or y + im.height < self.h:
            self.avisos.append(f"cena deixa borda vazia (zoom {zoom}, dx {dx}, dy {dy})")
        self.im.alpha_composite(desfocar(im, desfoque) if desfoque else im, (max(x, 0), max(y, 0)), (max(-x, 0), max(-y, 0)))
        return self

    # ---- camada 2: luz e leitura
    def brilho(self, x, y, raio, cor="destaque", forca=.4):
        """Luz colorida somada ao que já está na arte (modo screen)."""
        yy, xx = np.mgrid[0:self.h, 0:self.w]
        f = (np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / raio ** 2) * forca)[..., None]
        a = np.asarray(self.im.convert("RGB"), float)
        a = 255 - (255 - a) * (1 - np.array(rgb(self.cor(cor)), float) / 255 * f)
        self.im = Image.fromarray(np.uint8(a)).convert("RGBA")
        return self

    def veu(self, y0, y1, a0, a1, cor="fundo"):
        """Degradê vertical de opacidade (0 a 1) para dar leitura ao texto sobre foto."""
        v = np.interp(np.arange(self.h), [y0, y1], [a0 * 255, a1 * 255])
        s = Image.new("RGBA", self.im.size, rgb(self.cor(cor)) + (0,))
        s.putalpha(Image.fromarray(np.uint8(np.repeat(v[:, None], self.w, 1))))
        self.im.alpha_composite(s)
        return self

    # ---- camada 3: objetos com física
    def _pinta_sombra(self, mascara, forca, so_em=None):
        """mascara: vetor float 0..1 do tamanho da peça."""
        a = np.clip(mascara, 0, 1) * forca * 255
        if so_em is not None:
            a = a * np.asarray(so_em, float) / 255
        s = Image.new("RGBA", self.im.size, rgb(self.luz.cor) + (0,))
        s.putalpha(Image.fromarray(np.uint8(a)))
        self.im.alpha_composite(s)

    def _silhueta(self, im, x, y):
        """Silhueta na peça, com folga para objetos que saem do quadro."""
        f = 400
        a = Image.new("L", (self.w + 2 * f, self.h + 2 * f))
        a.paste(im.getchannel("A"), (round(x) + f, round(y) + f))
        return np.asarray(a, np.float32) / 255, f

    def objeto(self, im, x, y, sombra="parede", distancia=24, chao=.35, contato=True, reflexo=0,
               envolver=0, sombra_so_em=None, forca=None, pode_cobrir=False):
        """Coloca um recorte com sombra coerente com a luz da peça.

        x, y: canto superior esquerdo. Com sombra="chao", y é a linha do PISO onde o objeto apoia.
        sombra: "parede" (flutua ou está colado em um plano de frente), "chao" (em pé) ou None.
        distancia: px entre o objeto e o plano. 3 = papel colado, 24 = cartão solto, 90 = flutuando.
        chao: achatamento do piso pela câmera. .15 = câmera baixa, .6 = vista de cima.
        reflexo: 0 a 1, para piso brilhante. envolver: 0 a 1, luz do fundo na borda do objeto.
        sombra_so_em: máscara L; a sombra só aparece ali (ex.: em cima das letras).
        """
        im = abrir(im)
        if sombra == "chao":
            y = y - im.height
        k = self.luz.forca if forca is None else forca
        fundo = self.im.copy() if envolver else None
        if sombra == "parede":
            a, f = self._silhueta(im, x, y)
            dx, dy = self.luz.vetor(distancia)
            a = cv2.warpAffine(a, np.float32([[1, 0, dx], [0, 1, dy]]), a.shape[::-1])
            a = cv2.GaussianBlur(a, (0, 0), self.luz.penumbra(distancia))
            # longe do plano a luz ambiente entra e a sombra clareia
            self._pinta_sombra(a[f:-f, f:-f], k / (1 + distancia / 160), sombra_so_em)
            if contato and distancia <= 30:
                c = cv2.GaussianBlur(self._silhueta(im, x, y + 1)[0], (0, 0), 2.2)
                self._pinta_sombra(c[f:-f, f:-f], k * .45, sombra_so_em)
        elif sombra == "chao":
            self._sombra_chao(im, x, y, k, chao, contato)
            if reflexo:
                self._reflexo(im, x, y, reflexo)
        elif sombra is not None:
            raise ValueError("sombra deve ser 'parede', 'chao' ou None")
        if envolver:
            im = _envolver(im, fundo, x, y, envolver)
        self._cobre_texto(im, x, y, pode_cobrir)
        colar(self.im, im, x, y)
        return self

    def _sombra_chao(self, im, x, y, k, chao, contato):
        """Projeta a silhueta no piso: cada ponto a altura h cai a h/tan(altura) do pé, cada vez mais difuso."""
        a, f = self._silhueta(im, x, y)
        dx, dy = self.luz.vetor(1.0)
        # luz vinda de cima do quadro (atrás do objeto) joga a sombra para a frente
        ky = np.sign(dy or 1) * max(abs(dy), .12) * chao
        yy, xx = np.mgrid[0:a.shape[0], 0:a.shape[1]].astype(np.float32)
        # linha do piso por coluna: um pé mais ao fundo aparece mais alto na imagem
        piso = np.interp(np.arange(a.shape[1]), *_piso(im, x + f, y + f)).astype(np.float32)
        pe = np.broadcast_to(piso, a.shape)
        for _ in range(3):
            h = (yy - pe) / ky
            pe = piso[np.clip(xx - h * dx, 0, a.shape[1] - 1).astype(int)]
        s = cv2.remap(a, np.float32(xx - h * dx), np.float32(pe - h), cv2.INTER_LINEAR, borderValue=0)
        s[h < 0] = 0
        niveis = [2, 8, 20, 42]
        camadas = [cv2.GaussianBlur(s, (0, 0), 1 + n * (.25 + self.luz.suavidade)) for n in niveis]
        t = np.clip(h / max(im.height, 1), 0, 1) * (len(niveis) - 1)
        i = np.minimum(t.astype(int), len(niveis) - 2)
        fr = t - i
        s = np.choose(i, camadas[:-1]) * (1 - fr) + np.choose(i, camadas[1:]) * fr
        s *= 1 - .65 * np.clip(h / max(im.height, 1), 0, 1)
        self._pinta_sombra(s[f:-f, f:-f], k)
        if contato:
            self._contato(im, x, y, k)

    def _contato(self, im, x, y, k):
        """Oclusão: linha escura e fina só onde o objeto toca o piso. É ela que tira o efeito de flutuar."""
        m = np.zeros((self.h, self.w), np.float32)
        for x0, x1, pe in _apoios(im):
            l, r, pe = max(round(x) + x0, 0), min(round(x) + x1, self.w), round(y) + pe
            if r > l:
                m[max(pe - 3, 0):max(min(pe + 5, self.h), 0), l:r] = 1
        self._pinta_sombra(cv2.GaussianBlur(m, (0, 0), sigmaX=7, sigmaY=3.2), min(1, k * 1.7))
        self._pinta_sombra(cv2.GaussianBlur(m, (0, 0), sigmaX=26, sigmaY=9), k * .8)

    def _reflexo(self, im, x, y, forca):
        w, h = im.size
        piso = np.interp(np.arange(w), *_piso(im, 0, 0))
        yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
        c = np.asarray(im, np.float32).copy()
        c[..., :3] *= c[..., 3:] / 255
        # cada coluna espelha na sua própria linha do piso
        c = cv2.remap(c, xx, np.float32(2 * piso - (yy + piso)), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        c[..., :3] = np.where(c[..., 3:] > 1, c[..., :3] * 255 / np.maximum(c[..., 3:], 1), 0)
        c[..., 3] *= np.clip(1 - np.arange(h) / (h * .45), 0, 1)[:, None] ** 1.6 * forca
        # devolve cada coluna à altura do seu apoio
        c = cv2.remap(c, np.broadcast_to(np.arange(w, dtype=np.float32), (2 * h, w)).copy(),
                      np.float32(np.arange(2 * h)[:, None] - piso), cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
        colar(self.im, desfocar(Image.fromarray(np.uint8(np.clip(c, 0, 255)), "RGBA"), 2.5), x, y)

    def _cobre_texto(self, im, x, y, pode):
        if pode:
            return
        a = Image.new("L", self.im.size)
        a.paste(im.getchannel("A"), (round(x), round(y)))
        a = np.asarray(a)
        for t in self.textos:
            l, c, r, b = t["caixa"]
            area = a[max(c, 0):b, max(l, 0):r]
            if area.size and (area > 128).mean() > .02:
                self.avisos.append(f"objeto cobre {100 * (area > 128).mean():.0f}% do texto '{t['texto'][:30]}'")

    # ---- camada 4: texto
    def _registra(self, texto, caixa, cor, corpo, antes, mascara=None, minimo=22):
        l, t, r, b = map(round, caixa)
        s = l // self.lw * self.lw
        nome = texto[:30]
        if l < s + 40 or r > s + self.lw - 40 or t < 30 or b > self.h - 30:
            self.avisos.append(f"texto fora da margem: '{nome}' {l, t, r, b}")
        if t < self.topo or b > self.h - self.base:
            self.avisos.append(f"texto na área coberta pelo aplicativo: '{nome}'")
        if corpo < minimo:
            self.avisos.append(f"texto pequeno ({corpo:.0f} px): '{nome}'")
        for o in self.textos:
            q = o["caixa"]
            if min(r, q[2]) - max(l, q[0]) > 4 and min(b, q[3]) - max(t, q[1]) > 4:
                self.avisos.append(f"textos encostados: '{nome}' e '{o['texto'][:30]}'")
        a = np.asarray(antes.convert("RGB").crop((max(l, 0), max(t, 0), min(r, self.w), min(b, self.h)))).reshape(-1, 3)
        if a.size:
            pior = float(np.percentile(contraste(a, rgb(cor)), 5))  # pior trecho do fundo, não a média
            alvo = 3.0 if corpo >= 40 else 4.5
            if pior < alvo:
                self.avisos.append(f"contraste {pior:.1f} (mínimo {alvo}): '{nome}'")
        self.textos.append({"texto": texto, "caixa": (l, t, r, b)})

    def texto(self, x, y, valor, corpo=33, cor="texto", peso=None, papel="texto", entrelinha=1.38,
              largura=None, alinhar="esquerda"):
        """Texto corrido. Com `largura`, quebra as linhas sozinho. Devolve o y do fim."""
        f, cor = self.marca.fonte(papel, corpo, peso), self.cor(cor)
        linhas = [s for p in valor.split("\n") for s in (_quebra(p, f, largura) if largura else [p])]
        larg = [f.getlength(s) for s in linhas]
        bloco = largura or max(larg)
        antes, d = self.im.copy(), ImageDraw.Draw(self.im)
        for i, (s, w) in enumerate(zip(linhas, larg)):
            dx = {"esquerda": 0, "centro": (bloco - w) / 2, "direita": bloco - w}[alinhar]
            d.text((x + dx, y + i * corpo * entrelinha), s, font=f, fill=cor)
        fim = y + len(linhas) * corpo * entrelinha
        dx = {"esquerda": 0, "centro": (bloco - max(larg)) / 2, "direita": bloco - max(larg)}[alinhar]
        self._registra(valor, (x + dx, y, x + dx + max(larg), fim - corpo * (entrelinha - 1.2)), cor, corpo, antes)
        return round(fim)

    def letras(self, valor, largura=None, corpo=None, cor="texto", altura_max=None):
        """Palavra como imagem, aparada nas letras. Serve para tamanho exato e para sobrepor objetos."""
        t = self.marca.d.get("titulo", {})
        valor = valor.upper() if t.get("maiusculas") else valor
        f = self.marca.fonte("titulo", 300)
        l, c, r, b = f.getbbox(valor, anchor="ls")
        im = Image.new("RGBA", (r - l, b - c))
        ImageDraw.Draw(im).text((-l, -c), valor, font=f, fill=self.cor(cor), anchor="ls")
        w, h = im.width * t.get("compressao", 1.0), im.height
        k = corpo / 300 if corpo else largura / w
        if altura_max:
            k = min(k, altura_max / h)
        im = _pre(im, lambda a: a.resize((max(1, round(w * k)), max(1, round(h * k))), LANCZOS))
        im.info["subida"], im.info["corpo"] = -c * k, 300 * k
        return im

    def titulo(self, linhas, y, x=None, corpo=None, destacar=-1, alinhar="esquerda", estilo=None, largura=None):
        """Título em linhas. A linha `destacar` recebe o destaque da marca: "cor", "caixa" ou "sublinhado".

        Todas as linhas usam o mesmo corpo, reduzido até caber. Devolve o y do fim.
        """
        t = self.marca.d.get("titulo", {})
        estilo = estilo or self.c.get("estilo_destaque", "cor")
        x = self.m if x is None else x
        limite = largura or self.lw - 2 * self.m
        corpo = corpo or t.get("corpo", 92)
        destacar = destacar % len(linhas) if destacar is not None else -1
        folga = [2 * .26 * corpo if i == destacar and estilo == "caixa" else 0 for i in range(len(linhas))]
        maior = max(self.letras(s, corpo=corpo).width + g for s, g in zip(linhas, folga))
        corpo = corpo * min(1, limite / maior)
        f = self.marca.fonte("titulo", 300)
        cap = -f.getbbox("H", anchor="ls")[1] * corpo / 300
        passo = corpo * t.get("entrelinha", 1.06)
        for i, s in enumerate(linhas):
            alvo = i == destacar
            cor = self.c["destaque"] if alvo and estilo != "caixa" else self.c["texto"]
            if alvo and estilo == "caixa":
                cor = self.c.get("texto_caixa", self.c["fundo"])
            g, pad = self.letras(s, corpo=corpo, cor=cor), .26 * corpo if alvo and estilo == "caixa" else 0
            total = g.width + 2 * pad
            px = x + {"esquerda": 0, "centro": (limite - total) / 2, "direita": limite - total}[alinhar]
            base = y + cap
            if alvo and estilo == "caixa":
                base += .22 * corpo
                ImageDraw.Draw(self.im).rounded_rectangle((px, base - cap - .2 * corpo, px + total, base + .2 * corpo),
                                                          self.marca.d.get("raio", 16), fill=self.cor(self.c.get("caixa", "destaque")))
            antes = self.im.copy()
            colar(self.im, g, px + pad, base - g.info["subida"])
            if alvo and estilo == "sublinhado":
                ImageDraw.Draw(self.im).rounded_rectangle((px, base + .1 * corpo, px + g.width, base + .19 * corpo), 9, fill=self.c["destaque"])
            self._registra(s, (px + pad, base - cap, px + pad + g.width, base), cor, corpo, antes)
            y = base - cap + passo + (.24 * corpo if alvo and estilo == "caixa" else 0)
        return round(y)

    def palavra(self, valor, y, x=None, largura=None, cor="destaque", altura_max=300, frente=None, distancia=26):
        """Palavra gigante da capa. frente=(recorte, x, y): objeto na frente, com sombra só nas letras."""
        x = self.m if x is None else x
        g = self.letras(valor, largura=largura or self.lw - 2 * self.m, cor=cor, altura_max=altura_max)
        antes = self.im.copy()
        colar(self.im, g, x, y)
        self._registra(valor, (x, y, x + g.width, y + g.height), self.cor(cor), g.height, antes)
        if frente:
            im, fx, fy = frente
            m = Image.new("L", self.im.size)
            m.paste(g.getchannel("A"), (round(x), round(y)))
            o = Image.new("L", self.im.size)
            o.paste(abrir(im).getchannel("A"), (round(fx), round(fy)))
            letra = np.asarray(m) > 128
            coberto = (np.asarray(o)[letra] > 128).mean()
            if coberto > .25:
                self.avisos.append(f"objeto cobre {100 * coberto:.0f}% da palavra '{valor}': passe a no máximo 25%")
            self.objeto(im, fx, fy, "parede", distancia, contato=False, sombra_so_em=m, pode_cobrir=True)
        return round(y + g.height)

    # ---- camada 5: componentes
    def painel(self, caixa, cor="cartao", distancia=14, raio=None, contorno=None):
        l, t, r, b = map(round, caixa)
        im = Image.new("RGBA", ((r - l) * 3, (b - t) * 3))
        ImageDraw.Draw(im).rounded_rectangle((0, 0, im.width - 1, im.height - 1), 3 * (self.marca.d.get("raio", 16) if raio is None else raio),
                                             fill=self.cor(cor), outline=self.cor(contorno) if contorno else None, width=6)
        im = im.resize((r - l, b - t), LANCZOS)
        return self.objeto(im, l, t, "parede" if distancia else None, distancia, forca=self.luz.forca * .5)

    def cartao(self, caixa, titulo, corpo_texto, tamanho=27, borda=28):
        """Título e texto em um cartão. O texto quebra na largura; avisa se não couber."""
        self.painel(caixa)
        l, t, r, b = caixa
        w = r - l - 2 * borda
        y = self.texto(l + borda, t + borda * .75, titulo, tamanho + 4, "destaque_cartao" if "destaque_cartao" in self.c else "texto_cartao", 800, largura=w, entrelinha=1.3)
        y = self.texto(l + borda, y + 2, corpo_texto, tamanho, "texto_cartao", largura=w)
        if y > b - borda * .3:
            self.avisos.append(f"cartão '{titulo}' estoura {y - b + borda * .3:.0f} px")
        return self

    def passo(self, x, y, n, titulo, apoio, largura=None):
        self.painel((x, y, x + 72, y + 72), "botao", 0)
        self.no_centro((x, y, x + 72, y + 72), str(n), 38, "texto_botao")
        fim = self.texto(x + 100, y - 4, titulo, 33, "texto", 800, largura=largura)
        return self.texto(x + 100, fim - 2, apoio, 28, "apoio", largura=largura)

    def no_centro(self, caixa, valor, corpo=34, cor="texto_botao", peso=800):
        """Centraliza pelo desenho das letras, não pela caixa da fonte."""
        f, cor = self.marca.fonte("texto", corpo, peso), self.cor(cor)
        l, t, r, b = caixa
        x0, y0, x1, y1 = f.getbbox(valor)
        x, y = (l + r - x0 - x1) / 2, (t + b - y0 - y1) / 2
        if x1 - x0 > r - l - 20:
            self.avisos.append(f"'{valor}' não cabe na caixa")
        antes = self.im.copy()
        ImageDraw.Draw(self.im).text((x, y), valor, font=f, fill=cor)
        self._registra(valor, (x + x0, y + y0, x + x1, y + y1), cor, corpo, antes)
        return self

    def botao(self, caixa, valor, corpo=36):
        self.painel(caixa, "botao", 10)
        return self.no_centro(caixa, valor, corpo)

    def logo(self, x=None, y=None, largura=None, slide=0):
        """Logo oficial do tema, sem alterar cor nem proporção. Padrão: posição da marca."""
        g = self.marca.d["logo"]
        im = recorte(self.marca.pasta / g[self.c.get("logo", "arquivo")], largura or g.get("largura", 140))
        x = (self.lw - im.width) // 2 if x is None and g.get("posicao", "centro") == "centro" else self.m if x is None else x
        colar(self.im, im, x + slide * self.lw, self.topo + g.get("y", 55) if y is None else y)
        return self

    # ---- camada 6: acabamento
    def grao(self, forca=1.6, semente=9):
        """Mesmo grão por cima de tudo: une foto, 3D e desenho. Chame por último."""
        r = np.random.default_rng(semente).normal(0, forca, (self.h, self.w, 1))
        a = np.asarray(self.im.convert("RGB"), float) + r
        self.im = Image.fromarray(np.uint8(np.clip(a, 0, 255))).convert("RGBA")
        return self

    def cortar(self):
        """Divide uma peça larga em slides."""
        return [self.im.crop((i * self.lw, 0, (i + 1) * self.lw, self.h)) for i in range(self.n)]


def _quebra(p, f, largura):
    linhas, atual = [], ""
    for palavra in p.split():
        teste = f"{atual} {palavra}".strip()
        if atual and f.getlength(teste) > largura:
            linhas.append(atual)
            atual = palavra
        else:
            atual = teste
    return linhas + [atual]


# ------------------------------------------------------------------ integração do recorte na cena
def colar(base, im, x, y):
    """Sobreposição que aceita posição fora do quadro."""
    x, y = round(x), round(y)
    l, t, r, b = max(x, 0), max(y, 0), min(x + im.width, base.width), min(y + im.height, base.height)
    if r > l and b > t:
        base.alpha_composite(im.crop((l - x, t - y, r - x, b - y)), (l, t))


def desfocar(im, raio):
    """Profundidade de campo: objeto fora do plano de foco. Borda se dissolve sem franja."""
    f = round(raio * 3)
    g = Image.new("RGBA", (im.width + 2 * f, im.height + 2 * f))
    g.paste(im, (f, f))
    g = _pre(g, lambda a: Image.fromarray(cv2.GaussianBlur(np.asarray(a, np.float32), (0, 0), raio)))
    return g.crop((f, f, f + im.width, f + im.height))


def igualar_cor(im, fundo, forca=.3):
    """Puxa a cor do recorte para o clima da cena (média e contraste em Lab). Acima de .5 a cor do produto se perde."""
    im = abrir(im)
    lab = lambda a: cv2.cvtColor(np.float32(a) / 255, cv2.COLOR_RGB2LAB)
    o, f = lab(np.asarray(im)[..., :3]), lab(np.asarray(abrir(fundo))[..., :3])
    v = np.asarray(im.getchannel("A")) > 128
    mo, so, mf, sf = o[v].mean(0), o[v].std(0) + 1e-3, f.mean((0, 1)), f.std((0, 1)) + 1e-3
    novo = (o - mo) * np.clip(sf / so, .7, 1.3) + mf
    peso = np.array([.35, 1, 1]) * forca  # a claridade muda menos que a cor
    r = cv2.cvtColor(np.float32(o * (1 - peso) + novo * peso), cv2.COLOR_LAB2RGB)
    out = Image.fromarray(np.uint8(np.clip(r, 0, 1) * 255)).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def distanciar(im, cor_do_ar, quanto=.3):
    """Perspectiva aérea: quanto mais longe, mais perto da cor do ar e menos contraste."""
    im = abrir(im)
    out = Image.blend(im.convert("RGB"), Image.new("RGB", im.size, rgb(cor_do_ar)), quanto).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def _apoios(im):
    """Trechos que tocam o piso: (x inicial, x final, y). Um por pé, roda ou base."""
    al = np.asarray(im.getchannel("A")) > 128
    h = al.shape[0]
    fundo = np.where(al.any(0), h - 1 - al[::-1].argmax(0), -1)
    perto = np.r_[False, fundo >= h * .9, False]
    ini, fim = np.flatnonzero(np.diff(perto.astype(int)) == 1), np.flatnonzero(np.diff(perto.astype(int)) == -1)
    out = []
    for a, b in zip(ini, fim):
        if b - a < max(3, im.width * .02):
            continue
        pe = int(fundo[a:b].max())
        toca = np.flatnonzero(fundo[a:b] >= pe - max(2, h * .012))
        out.append((int(a + toca[0]), int(a + toca[-1] + 1), pe))
    return out or [(0, im.width, h - 1)]


def _piso(im, x, y):
    """Pontos (x, y) da linha do piso, para interpolar entre os apoios."""
    ap = _apoios(im)
    return [x + (a + b) / 2 for a, b, _ in ap], [y + p for *_, p in ap]


def _envolver(im, fundo, x, y, forca):
    """Light wrap: a luz do fundo vaza na borda do objeto e o tira do aspecto de adesivo."""
    a = np.asarray(im.getchannel("A"), np.float32) / 255
    borda = np.clip(a - cv2.GaussianBlur(np.pad(a, 1), (0, 0), 7)[1:-1, 1:-1], 0, 1) * forca
    f = Image.new("RGB", im.size, rgb(fundo.convert("RGB").resize((1, 1), Image.Resampling.BOX).getpixel((0, 0))))
    f.paste(fundo.convert("RGB"), (-round(x), -round(y)))
    luz = np.asarray(f.filter(ImageFilter.GaussianBlur(24)), np.float32)
    c = np.asarray(im.convert("RGB"), np.float32)
    c = 255 - (255 - c) * (1 - luz / 255 * np.clip(borda, 0, 1)[..., None])
    out = Image.fromarray(np.uint8(c)).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


# ------------------------------------------------------------------ efeitos
def papel(w, h, cor="#F7F7F4", semente=1, fibra=3.0):
    """Folha com fibra: ruído fino mais ondulação larga."""
    r = np.random.default_rng(semente)
    fino = cv2.GaussianBlur(r.normal(0, 1, (h, w)).astype(np.float32), (0, 0), .8)
    largo = cv2.resize(r.normal(0, 1, (h // 60 + 2, w // 60 + 2)).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
    a = np.array(rgb(cor), float) + (fino / fino.std() * fibra * .7 + largo * fibra * .35)[..., None]
    return Image.fromarray(np.uint8(np.clip(a, 0, 255))).convert("RGBA")


def _borda(w, h, aspereza, semente, recuo):
    r = np.random.default_rng(semente)

    def linha(n):
        nos = max(4, n // 26)
        k = np.interp(np.arange(n), np.linspace(0, n, nos), r.normal(0, 1, nos))
        return (k * .75 + cv2.GaussianBlur(r.normal(0, 1, (1, n)).astype(np.float32), (0, 0), 1.4)[0] * .9) * aspereza

    y, x = np.mgrid[0:h, 0:w]
    t, b, e, d = linha(w), linha(w), linha(h), linha(h)
    m = (y > recuo + t[None]) & (y < h - recuo + b[None]) & (x > recuo + e[:, None]) & (x < w - recuo + d[:, None])
    return Image.fromarray(np.uint8(m * 255)).filter(ImageFilter.GaussianBlur(.7))


def rasgado(im_ou_tamanho, cor="#F7F7F4", semente=1, aspereza=2.6, miolo=8):
    """Papel rasgado com o miolo branco aparecendo. Aceita (w, h) ou uma imagem para virar foto rasgada."""
    foto = None if isinstance(im_ou_tamanho, tuple) else abrir(im_ou_tamanho)
    w, h = im_ou_tamanho if foto is None else foto.size
    out = papel(w, h, "#FDFDFB", semente + 50, 2)
    out.putalpha(_borda(w, h, aspereza, semente, 9))
    topo = papel(w, h, cor, semente) if foto is None else foto
    topo.putalpha(ImageChops.multiply(_borda(w, h, aspereza, semente + 9, 9 + miolo), out.getchannel("A")))
    out.alpha_composite(topo)
    return out


def fita(w=130, h=38, cor="#EFE9D6", semente=1, opacidade=.65):
    out = papel(w, h, cor, semente, 5)
    out.putalpha(_borda(w, h, 1.2, semente, 3).point(lambda v: round(v * opacidade)))
    return out


def contorno(im, px=10, cor="#FBFBF9"):
    """Borda de adesivo em volta do recorte."""
    im = ImageOps.expand(abrir(im), 2 * px)
    el = lambda n: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * n + 1,) * 2)
    a = cv2.morphologyEx(cv2.dilate(np.asarray(im.getchannel("A")), el(px)), cv2.MORPH_CLOSE, el(2 * px))
    out = Image.new("RGBA", im.size, rgb(cor) + (255,))
    out.putalpha(Image.fromarray(a).filter(ImageFilter.GaussianBlur(.8)))
    out.alpha_composite(im)
    return aparar(out)


def reticula(im, celula=7, angulo=42, tinta="#12151A", folha="#FAFAF8"):
    """Meio-tom de jornal. Mantém 38% da foto por baixo para rosto e letreiro continuarem legíveis."""
    im = abrir(im)
    g = np.asarray(ImageOps.autocontrast(im.convert("L"), cutoff=1), float) / 255
    y, x = np.mgrid[0:im.height, 0:im.width]
    t = np.radians(angulo)
    u, v = (x * np.cos(t) + y * np.sin(t)) / celula, (-x * np.sin(t) + y * np.cos(t)) / celula
    s = (np.cos(2 * np.pi * u) + np.cos(2 * np.pi * v)) / 4 + .5
    p = (np.clip((g - s) * 5 + .5, 0, 1) * .62 + g * .38)[..., None]
    out = Image.fromarray(np.uint8(np.array(rgb(tinta)) * (1 - p) + np.array(rgb(folha)) * p)).convert("RGBA")
    out.putalpha(im.getchannel("A"))
    return out


def perspectiva(im, quad, tamanho):
    """Aplica arte plana em 4 cantos: superior esquerdo, superior direito, inferior direito, inferior esquerdo."""
    im = abrir(im)
    w, h = im.size
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(quad))
    a = np.asarray(im, np.float32).copy()
    a[..., :3] *= a[..., 3:] / 255
    r = cv2.warpPerspective(a, m, tamanho, flags=cv2.INTER_AREA)
    r[..., :3] = np.where(r[..., 3:] > 1, r[..., :3] * 255 / np.maximum(r[..., 3:], 1), 0)
    return Image.fromarray(np.uint8(np.clip(r, 0, 255)), "RGBA")


def achar_tela(im):
    """Acha a tela magenta (#FF00FF). Devolve máscara e os 4 cantos."""
    a = np.asarray(abrir(im).convert("RGB"), float)
    m = np.uint8(np.clip((np.minimum(a[..., 0], a[..., 2]) - a[..., 1] - 60) / 90, 0, 1) * 255)
    cs, _ = cv2.findContours(np.uint8(m > 128), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not cs or cv2.contourArea(max(cs, key=cv2.contourArea)) < 400:
        raise ValueError("nenhuma tela magenta encontrada")
    casco = cv2.convexHull(max(cs, key=cv2.contourArea))
    q = None
    for e in np.linspace(.01, .12, 23):  # cantos reais, inclusive em perspectiva
        p = cv2.approxPolyDP(casco, e * cv2.arcLength(casco, True), True)
        if len(p) == 4:
            q = p[:, 0].astype(float)
            break
    if q is None:
        q = cv2.boxPoints(cv2.minAreaRect(casco))
    q = q[np.argsort(np.arctan2(q[:, 1] - q[:, 1].mean(), q[:, 0] - q[:, 0].mean()))]  # horário, do canto superior esquerdo
    q = np.roll(q, -int(np.argmin(q.sum(1))), 0)
    return Image.fromarray(cv2.dilate(m, np.ones((3, 3), np.uint8))), q.tolist()


def trocar_tela(im, arte, reflexo=.06):
    """Troca a tela magenta pela arte, atrás de dedos e objetos. `reflexo` devolve um brilho de vidro."""
    im, arte = abrir(im), abrir(arte)
    m, q = achar_tela(im)
    cam = Image.new("RGBA", im.size, arte.resize((1, 1), Image.Resampling.BOX).getpixel((0, 0)))
    cam.alpha_composite(perspectiva(arte, q, im.size))
    if reflexo:
        v = Image.fromarray(np.uint8(np.clip(np.linspace(1, -1, im.height), 0, 1)[:, None] * np.ones(im.width) * 255 * reflexo))
        cam.paste(Image.new("RGBA", im.size, "white"), (0, 0), v)
    out = im.copy()
    cam.putalpha(255)
    out.paste(cam, (0, 0), ImageChops.multiply(m, im.getchannel("A")))
    return out


def fio(faixa, pontos, tamanho, espessura):
    """Dobra uma faixa reta (corda, cabo, fita, trilho) ao longo de uma curva suave pelos pontos."""
    p = np.array([pontos[0], *pontos, pontos[-1]], float)
    c = []
    for i in range(len(p) - 3):
        t = np.linspace(0, 1, 240, endpoint=False)[:, None]
        a, b, d, e = p[i:i + 4]
        c.append(.5 * (2 * b + (d - a) * t + (2 * a - 5 * b + 4 * d - e) * t ** 2 + (3 * b - a - 3 * d + e) * t ** 3))
    c = np.vstack([*c, p[-1:]])
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(c, axis=0).T))]
    n = np.arange(0, s[-1], 2.0)
    c = np.c_[np.interp(n, s, c[:, 0]), np.interp(n, s, c[:, 1])]
    w, h = tamanho
    x0, y0 = np.clip(np.floor(c.min(0) - espessura), 0, [w, h]).astype(int)
    x1, y1 = np.clip(np.ceil(c.max(0) + espessura), 0, [w, h]).astype(int)
    y, x = np.mgrid[y0:y1, x0:x1]
    q = np.c_[x.ravel(), y.ravel()]
    d, i = cKDTree(c).query(q, distance_upper_bound=espessura, workers=-1)
    ok = np.isfinite(d)
    i = np.where(ok, i, 0)
    tan = np.gradient(c, axis=0)
    tan /= np.hypot(*tan.T)[:, None]
    q = q - c[i]
    lado, longo = tan[i, 0] * q[:, 1] - tan[i, 1] * q[:, 0], n[i] + (tan[i] * q).sum(1)
    a = np.asarray(aparar(abrir(faixa)), np.float32).copy()
    a[..., :3] *= a[..., 3:] / 255
    k = a.shape[0] / espessura
    mx = np.where(ok, (longo * k) % a.shape[1], -9).astype(np.float32).reshape(x.shape)
    my = np.where(ok, (lado + espessura / 2) * k, -9).astype(np.float32).reshape(x.shape)
    a = cv2.GaussianBlur(np.hstack([a, a[:, :4]]), (0, 0), max(.1, k * .4))
    r = cv2.remap(a, mx, my, cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    r[..., :3] = np.where(r[..., 3:] > 1, r[..., :3] * 255 / np.maximum(r[..., 3:], 1), 0)
    out = Image.new("RGBA", tamanho)
    out.paste(Image.fromarray(np.uint8(np.clip(r, 0, 255)), "RGBA"), (int(x0), int(y0)))
    return out


def bloco(im, largura=150, folga=.2, volume=10, cor="#FFFFFF", lateral="#9AA7BD"):
    """Logo de terceiro em uma placa com volume, sem alterar a marca."""
    k = 3
    g = ImageOps.contain(aparar(abrir(im)), (round(largura * k * (1 - 2 * folga)),) * 2, LANCZOS)
    w, h, v = largura * k, max(g.height + round(largura * k * folga * 1.5), largura * k // 2), volume * k
    out = Image.new("RGBA", (w + v, h + v))
    d = ImageDraw.Draw(out)
    for i in range(v, -1, -1):
        d.rounded_rectangle((i, i, w - 1 + i, h - 1 + i), 28 * k, fill=cor if i == 0 else lateral)
    out.alpha_composite(g, ((w - g.width) // 2, (h - g.height) // 2))
    return out.resize((out.width // k, out.height // k), LANCZOS)


# ------------------------------------------------------------------ saída
def conferir(pecas):
    """Junta os avisos. Lista vazia não substitui olhar cada arte."""
    return [f"arte {i}: {a}" for i, p in enumerate(pecas, 1) for a in p.avisos]


def exportar(pecas, pasta="saida", nome="post", exigir=True):
    """Salva os PNG, a prévia e a faixa de continuidade. Com exigir=True, para se houver aviso."""
    avisos = conferir(pecas)
    if avisos and exigir:
        raise SystemExit("Corrija antes de exportar:\n- " + "\n- ".join(avisos))
    for a in avisos:
        print("AVISO", a)
    pasta = Path(pasta)
    pasta.mkdir(parents=True, exist_ok=True)
    artes = [s for p in pecas for s in (p.cortar() if p.n > 1 else [p.im])]
    for i, s in enumerate(artes, 1):
        s.convert("RGB").save(pasta / f"{nome}-{i:02}.png")
    alt = 540
    mini = [s.convert("RGB").resize((round(s.width * alt / s.height), alt), LANCZOS) for s in artes]
    colunas = min(3, len(mini))
    lw = max(m.width for m in mini)
    previa = Image.new("RGB", (20 + colunas * (lw + 20), 20 + -(-len(mini) // colunas) * (alt + 20)), "#D8DDE6")
    faixa = Image.new("RGB", (sum(m.width for m in mini), alt))
    x = 0
    for i, m in enumerate(mini):
        previa.paste(m, (20 + i % colunas * (lw + 20), 20 + i // colunas * (alt + 20)))
        faixa.paste(m, (x, 0))
        x += m.width
    previa.save(pasta / "previa.jpg", quality=92)
    faixa.save(pasta / "continuidade.jpg", quality=92)
    return [str(pasta / f"{nome}-{i:02}.png") for i in range(1, len(artes) + 1)]
