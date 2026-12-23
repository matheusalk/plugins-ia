# Criador de sites

Plugin para o Claude Code que ensina a IA a criar sites e landing pages de qualquer marca, com acabamento de agência.

O método veio de um site real, publicado e revisado em várias rodadas com o cliente. Aqui ficou só o método: nenhuma cor, texto ou imagem daquela marca.

## O que ele cobre

| Etapa | Arquivo |
|---|---|
| Fluxo completo | [SKILL.md](skills/criar-sites/SKILL.md) |
| Descoberta e estrutura das páginas | [01-descoberta-e-estrutura.md](skills/criar-sites/references/01-descoberta-e-estrutura.md) |
| Texto | [02-texto.md](skills/criar-sites/references/02-texto.md) |
| Direção visual | [03-direcao-visual.md](skills/criar-sites/references/03-direcao-visual.md) |
| Prompts de imagem e vídeo | [04-imagens-e-videos.md](skills/criar-sites/references/04-imagens-e-videos.md) |
| Montagem em código | [05-montagem.md](skills/criar-sites/references/05-montagem.md) |
| Animação e transições | [06-animacao.md](skills/criar-sites/references/06-animacao.md) |
| Celular, desempenho e acessibilidade | [07-celular-desempenho-acessibilidade.md](skills/criar-sites/references/07-celular-desempenho-acessibilidade.md) |
| SEO e publicação | [08-seo-e-publicacao.md](skills/criar-sites/references/08-seo-e-publicacao.md) |
| Revisão | [09-revisao.md](skills/criar-sites/references/09-revisao.md) |
| Erros encontrados e soluções | [10-erros-e-solucoes.md](skills/criar-sites/references/10-erros-e-solucoes.md) |

## Como usar

Com o plugin instalado, peça em português comum:

- "Crie um site para a minha clínica."
- "Monte a landing page deste curso, com animação na rolagem."
- "Revise este site no celular e corrija."

A IA faz a descoberta, mostra o plano e só depois constrói.

## O que precisa estar instalado

- **Obrigatório:** um navegador.
- **Para testar no computador:** Python 3.
- **Para tratar imagem:** Python com `pillow` e `numpy`.
- **Para tratar vídeo:** `ffmpeg`.
- **Para gerar imagem ou vídeo:** qualquer gerador que você já use. O manual não depende de um específico.

## O que foi testado

Cada capítulo marca as afirmações assim:

- **[testado]**: usado no site real ou executado nos testes deste plugin.
- **[recomendação]**: boa prática conhecida, ainda não comprovada neste projeto.

Os testes foram feitos no Chrome para computador e em tamanhos de celular simulados (390 e 320 px). Safari, Firefox e celulares de verdade não foram testados.
