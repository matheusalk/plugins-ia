# 6. Receitas de efeitos

**Como somar:** escolha **uma** linguagem para a série e de **duas a quatro** receitas. Cada efeito precisa ajudar a contar a ideia. Não repita a soma do post anterior.

## Linguagens

| Linguagem | Combina com | Palavras para o prompt |
|---|---|---|
| Fotografia de produto | Oferta, lançamento | estúdio, softbox, lente 85 mm, textura do material |
| Render 3D | Tecnologia, personagem | render 3D fotorrealista, esmalte acetinado, borda chanfrada |
| Colagem de papel | Antes e depois, opinião | papel recortado à mão, meio-tom, contorno branco |
| Cinema | Alerta, suspense | luz lateral, sombra densa, névoa baixa, lente anamórfica |
| Uma cor só | Número, tendência | cenário e móveis no mesmo tom, um único objeto em outra cor |
| Maquete | Cidade, processo | miniatura, foco raso, papelão e madeira balsa |
| Macro | Detalhe, qualidade | lente macro, foco em um ponto, fundo dissolvido |
| Vista de cima | Passo a passo, receita | câmera a 90 graus, objetos alinhados em grade |
| Editorial de moda | Estilo de vida | flash direto, fundo infinito, pose assimétrica |
| Só tipografia | Frase, manifesto | não precisa de imagem |

## Receitas

### 1. Objeto na frente da palavra
Dá profundidade à capa.
```python
p.palavra("FOME", y=820, frente=(garfo, 520, 380))
```
Erro comum: cobrir o miolo de duas letras seguidas.

### 2. Objeto que sai do quadro
Aumenta a escala. Corte de 10% a 30% do objeto na borda, de preferência na diagonal do título.

### 3. Papel rasgado
Moldura para foto real ou revelação.
```python
foto = rasgado(ImageOps.fit(abrir("imagens/loja.jpg"), (900, 420)), semente=4)
p.objeto(foto.rotate(-1.5, BICUBICO, expand=True), 80, 520, distancia=6)
p.objeto(fita().rotate(-30, BICUBICO, expand=True), 60, 530, distancia=2)
```
Gire de 1 a 3 graus. Reto parece erro; mais de 6 parece bagunça.

### 4. Meio-tom com um objeto em cor
O olho vai direto à cor.
```python
p.objeto(contorno(reticula(recorte("imagens/mao.png", altura=700))), 300, 500, distancia=12)
p.objeto(recorte("imagens/chave.png", altura=260), 420, 460, distancia=20)
```
Célula de 5 a 7 para rosto e letreiro; de 9 a 14 para textura.

### 5. Adesivo
`contorno(im, 10)` com `distancia` de 6 a 10 e giro de 5 a 10 graus. Até três por arte.

### 6. Fio que atravessa
Convida a passar para o lado. Veja `fio` na referência 4. Vale corda, cabo, fita, trilho, rio, fila de formigas.

### 7. Mundo de uma cor
Resolve no prompt: tudo no mesmo tom, um objeto em cor de destaque. Na montagem, use um tema com o `fundo` nesse tom.

### 8. Objeto aceso
Uma fonte de luz na cena. Veja "Luz do ambiente no objeto" na referência 5.

### 9. Tela com a sua arte
`trocar_tela`. Texto perfeito dentro do aparelho.

### 10. Número gigante
```python
p.palavra("73%", y=420, altura_max=420, frente=(regua, 700, 380))
```
Um por arte, sempre com a legenda do que mede, o período e a fonte.

### 11. Arte aplicada em superfície
`perspectiva`. Carimbo, etiqueta, placa. O título principal continua reto.

### 12. Camadas de foco
Um elemento muito perto e desfocado, o principal nítido, o fundo suave.
```python
p.cena("imagens/rua.jpg", desfoque=5)
p.objeto(pessoa, 380, 1240, sombra="chao", envolver=.4)
p.objeto(desfocar(folha, 14), -120, 980, sombra=None, pode_cobrir=True)
```

### 13. Explosão ou suspensão
Partes do produto separadas no ar, em ordem. `distancia` cresce do fundo para a frente: 30, 60, 90.

### 14. Antes e depois
Uma divisão clara no meio. Mesmo ângulo e mesma luz dos dois lados; só o assunto muda. Não use para prometer resultado que não se pode provar.

### 15. Repetição com uma exceção
Uma grade de objetos iguais e um diferente. Serve para erro, escolha e destaque.
```python
for i in range(12):
    im = ovo_rachado if i == 7 else ovo
    p.objeto(im, 110 + i % 4 * 225, 480 + i // 4 * 220, distancia=8)
```

## Somas que funcionam

| Soma | Resultado |
|---|---|
| 1 + 2 + 8 | Capa dramática com profundidade |
| 3 + 4 + 5 | Colagem editorial |
| 7 + 10 | Dado que vira cenário |
| 6 + 9 | O cabo sai de um celular e liga o próximo |
| 12 + 2 | Cinema com o produto em primeiro plano |

## Criar uma receita nova

1. Nomeie o efeito por aquilo que ele **comunica**, não pela técnica.
2. Resolva em que camada ele entra e que luz usa.
3. Teste em uma arte só, vista em miniatura.
4. Se funcionou, anote prompt, código, valores e erro comum neste formato.

## Evitar

- Efeito que chama mais atenção do que a mensagem.
- Sombra, brilho e contorno no mesmo texto.
- Mais de quatro receitas em uma arte.
- Título em perspectiva, curvo ou texturizado quando ele carrega a informação principal.
