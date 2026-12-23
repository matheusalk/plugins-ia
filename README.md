# Plugins para IA

Plugins com manual e código para uma IA criar conteúdo de qualquer marca.

| Plugin | Para que serve |
|---|---|
| [criador-de-posts](plugins/criador-de-posts/README.md) | Posts, carrosséis e stories |
| [criador-de-sites](plugins/criador-de-sites/README.md) | Sites e landing pages |
| [criador-de-sites](plugins/criador-de-sites/README.md) | Sites e landing pages |

## Instalar no Claude Code

```text
/plugin marketplace add matheusalk/plugins-ia
/plugin install criador-de-posts@plugins-ia
/plugin install criador-de-sites@plugins-ia
/plugin install criador-de-sites@plugins-ia
```

## Usar em outra IA

1. Baixe o repositório: `git clone https://github.com/matheusalk/plugins-ia`
2. Peça para a IA ler o manual do que você quer criar e seguir as referências ligadas nele:
   - posts: `plugins/criador-de-posts/skills/criar-posts/SKILL.md`
   - sites: `plugins/criador-de-sites/skills/criar-sites/SKILL.md`

A IA precisa conseguir ler arquivos. Para montar as artes, precisa também rodar Python 3.10 ou mais novo.

## Atualizar

No Claude Code: `/plugin marketplace update plugins-ia`. Em outra IA: `git pull`.
