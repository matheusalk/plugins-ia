"""Modelo: três artes que rodam sem gerar nenhuma imagem. Troque marca.json, imagens/ e os textos."""
from motor import *

marca = Marca("marca.json")
luz = Luz(direcao=225, altura=50, suavidade=.5)  # a mesma luz descrita no prompt


def capa():
    p = Peca(marca, "escuro", "feed", Luz(300, 40, .35, .85, "#000000"))
    p.fundo("#24242C", ate="fundo").brilho(700, 480, 480, "destaque", .22)
    p.logo()
    frasco = recorte("imagens/objeto.png", altura=700, giro=14)
    p.texto(74, 800, "UMA FRASE CURTA", 44, peso=700)
    y = p.palavra("PALAVRA", 880, altura_max=200, frente=(frasco, 520, 205))
    p.texto(74, y + 40, "O apoio da capa em uma linha.", 36, "apoio")
    return p


def explicacao():
    p = Peca(marca, "claro", "feed", luz)
    p.fundo("fundo", ate="#DAD5CA")
    p.logo()
    y = p.titulo(["Uma ideia", "por arte"], 200)
    p.texto(74, y + 24, "O texto quebra sozinho quando você informa a largura da coluna.", 34, largura=460)
    p.objeto(recorte("imagens/objeto.png", altura=720), 620, 1240, sombra="chao", reflexo=.15)
    p.cartao((74, 700, 540, 880), "Primeiro ponto", "Explique em uma frase curta.")
    p.cartao((74, 910, 540, 1090), "Segundo ponto", "Outra frase, do mesmo tamanho.")
    return p


def chamada():
    p = Peca(marca, "claro", "feed", luz)
    p.fundo()
    p.logo()
    y = p.titulo(["Faça agora", "em três passos"], 200, alinhar="centro")
    for i, (a, b) in enumerate((("Primeiro passo", "O que fazer."), ("Segundo passo", "O que conferir."), ("Terceiro passo", "O que esperar."))):
        p.passo(200, y + 90 + i * 150, i + 1, a, b)
    p.botao((240, 1080, 840, 1186), "Chamada única", 38)
    return p


if __name__ == "__main__":
    exportar([capa(), explicacao(), chamada()], "saida")
