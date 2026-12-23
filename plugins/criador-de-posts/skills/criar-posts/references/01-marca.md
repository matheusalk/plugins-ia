# 1. Marca

O arquivo `marca.json` guarda o que nunca muda. Ele é feito uma vez por marca e usado em todos os posts.

## Coletar

Peça, nesta ordem, só o que faltar:

1. **Logo** em PNG transparente ou SVG, na versão para fundo claro e para fundo escuro.
2. **Cores**, em código (#RRGGBB). Se a pessoa não souber, tire da logo ou do site.
3. **Letra** dos títulos e dos textos. Sem definição, proponha uma e mostre.
4. **Posts antigos de que a marca gosta.** Valem mais do que qualquer descrição.

### Tirar o padrão de posts aprovados

Se houver posts aprovados, **meça** em vez de estimar. Abra a arte e anote:

- cor exata de cada linha do título, do texto e dos cartões (pegue o pixel);
- altura do título, margem esquerda, distância entre linhas;
- largura e posição da logo;
- como o destaque aparece: cor, caixa ou sublinhado;
- raio dos cantos e jeito dos botões.

Meça pelo menos três artes. O que se repete é regra; o que varia é liberdade.

## Preencher

```json
{
  "nome": "Nome da marca",
  "margem": 74,
  "raio": 16,
  "fontes": {
    "titulo": { "arquivo": "fontes/Titulo.ttf", "peso": 900 },
    "texto":  { "arquivo": { "400": "fontes/Texto-Regular.ttf", "700": "fontes/Texto-Bold.ttf" }, "peso": 500 }
  },
  "titulo": { "maiusculas": true, "compressao": 0.9, "corpo": 92, "entrelinha": 1.06 },
  "logo": { "arquivo": "logo.png", "arquivo_claro": "logo-claro.png", "largura": 150, "posicao": "centro", "y": 55 },
  "temas": { "claro": { }, "escuro": { } }
}
```

| Campo | O que faz |
|---|---|
| `margem` | Respiro lateral em px. Em 1080 de largura, use de 60 a 90 |
| `raio` | Cantos de cartões e botões. 0 é duro, 16 é moderno, 40 é amigável |
| `fontes.*.arquivo` | Fonte variável, arquivo único ou um arquivo por peso |
| `titulo.compressao` | Largura da letra. 1 é natural; .85 a .95 deixa mais compacto. Abaixo de .8 deforma |
| `titulo.corpo` | Tamanho ideal. Reduz sozinho se a linha não couber |
| `logo.arquivo_claro` | Versão clara, usada nos temas escuros |

### Cores de cada tema

Um tema é um conjunto completo. Crie quantos quiser: claro, escuro, cor da marca, campanha.

| Cor | Uso |
|---|---|
| `fundo` | Base da arte |
| `texto` / `apoio` | Texto principal / texto secundário |
| `destaque` | Linha destacada do título e palavra gigante |
| `cartao`, `texto_cartao`, `destaque_cartao` | Cartões e o título dentro deles |
| `botao`, `texto_botao` | Chamada final e números dos passos |
| `estilo_destaque` | `"cor"`, `"caixa"` ou `"sublinhado"` |
| `caixa`, `texto_caixa` | Só para o estilo caixa |
| `logo` | `"arquivo"` ou `"arquivo_claro"` |

**Contraste:** texto de leitura precisa de 4,5:1 com o fundo; título grande, de 3:1. O motor mede e avisa. Quando a cor da marca não passa sobre o fundo, use a cor em uma caixa, em vez de trocar a cor.

**Fontes:** confira a licença antes de guardar o arquivo em um repositório público.

## Os três níveis

Escreva com a pessoa, no começo, o que entra em cada nível:

| Nível | Exemplos |
|---|---|
| **Fixo** | Logo, letra, cores de texto, margem, uma chamada final |
| **Flexível** | Tema, tipo de capa, posição do título, quantidade de artes, blocos |
| **Livre** | Metáfora, cenário, linguagem visual, material, luz, efeitos |

Sem essa divisão acontece um de dois erros: todo post fica igual, ou cada post parece de uma marca diferente.
