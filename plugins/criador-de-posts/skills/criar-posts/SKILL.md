---
name: criar-posts
description: Cria posts, carrosséis, stories e anúncios estáticos para qualquer marca, do roteiro ao PNG final. Use quando pedirem para criar, montar ou melhorar um post, carrossel, story, capa ou arte de rede social, escrever prompt de geração de imagem, recortar e sobrepor elementos, aplicar sombra, luz, reflexo ou efeito, ou manter a identidade visual de uma marca em várias artes.
---

# Criar posts para qualquer marca

A IA de imagem gera **cenas e objetos**. O texto, a logo, as sombras e os efeitos entram na **montagem**, por código. É isso que deixa a letra perfeita, a marca fiel e a arte editável.

Três ideias sustentam tudo:

1. **A marca é fixa, a imagem é livre.** Letra, cores de texto e logo vêm de `marca.json` e não mudam. Cena, metáfora e efeito mudam a cada post.
2. **Uma luz por arte.** Toda sombra sai da mesma luz, e o prompt pede essa mesma luz. Sombras que discordam são o que mais denuncia montagem.
3. **A ordem é a profundidade.** Fundo, luz, objeto, texto, componente, acabamento. O que vem depois fica na frente.

## Fluxo

Siga na ordem. Leia cada referência quando chegar ao passo dela, não todas de uma vez.

1. **Marca.** Se não existir `marca.json`, monte um com a pessoa → [01-marca.md](references/01-marca.md)
2. **Ideia.** Escreva em uma frase o que se entende em um segundo. Ache o verbo da mensagem (cortar, crescer, travar) e o objeto que faz esse verbo.
3. **Roteiro.** Uma ideia por arte, com o texto final e o layout de cada uma → [02-roteiro-e-layouts.md](references/02-roteiro-e-layouts.md)
4. **Receita.** Uma linguagem visual para a série e de duas a quatro receitas de efeito → [06-receitas-de-efeitos.md](references/06-receitas-de-efeitos.md)
5. **Luz.** Decida direção, altura e suavidade antes de gerar. O prompt e o código usam os mesmos valores → [05-luz-sombra-e-fisica.md](references/05-luz-sombra-e-fisica.md)
6. **Imagens.** Escreva os prompts e gere a capa primeiro → [03-prompt-de-imagem.md](references/03-prompt-de-imagem.md)
7. **Montagem.** Copie `assets/modelo/`, junte com `scripts/motor.py` e monte as camadas → [04-montagem-em-camadas.md](references/04-montagem-em-camadas.md)
8. **Revisão.** Corrija os avisos e olhe cada arte → [07-revisao.md](references/07-revisao.md)

## Começar

```bash
pip install -r scripts/requirements.txt
cp -r assets/modelo minha-arte && cp scripts/motor.py minha-arte/
cd minha-arte && python montar.py
```

O modelo roda sem gerar nenhuma imagem: usa objetos de exemplo. Troque `marca.json`, a pasta `imagens/` e os textos de `montar.py`.

## Quando perguntar e quando seguir

- **Pergunte** se faltar a logo, as cores da marca, o objetivo do post ou um dado que só a pessoa tem.
- **Pergunte antes de gastar.** Diga quantas imagens vai gerar e o custo, se a ferramenta mostrar. Espere o aceite, a menos que a pessoa já tenha autorizado.
- **Decida sozinho** metáfora, linguagem, efeito e layout. Mostre a capa antes de gerar o resto.
- **Nunca publique** sem um pedido claro.

## Sem ferramenta de imagem ou sem Python

- Sem gerador: entregue os prompts prontos e monte com fotos da marca, formas, tipografia e papel (`papel`, `rasgado`, `reticula`).
- Sem Python: o método vale em qualquer editor. As tabelas de sombra e a ordem das camadas estão em números, prontos para repetir à mão.

## Regras que não se negociam

- Texto, número e logo nunca são escritos pela IA de imagem.
- Logo sempre do arquivo oficial, sem mudar cor nem proporção.
- Fato, preço, data e número conferidos na fonte. Cena inventada não pode parecer registro de um fato.
- Uma chamada para ação por peça.
- Foto e marca de terceiros só com direito de uso e crédito quando a licença pedir.
