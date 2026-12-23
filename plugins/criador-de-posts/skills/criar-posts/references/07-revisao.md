# 7. Revisão

O motor mede o que é medível. O resto só aparece olhando. **Lista de avisos vazia não quer dizer arte pronta.**

## 1. Automática

`exportar` para se houver problema de contraste, tamanho, margem, sobreposição, área do aplicativo ou texto que não cabe. Corrija a causa. Use `exigir=False` só para ver um rascunho.

## 2. Olhar em três tamanhos

1. **Miniatura (200 px).** Dá para entender a capa? O que se vê primeiro é o que importa?
2. **Prévia em grade.** As artes parecem da mesma série? Há layouts iguais lado a lado?
3. **Tamanho real, uma por uma.** Bordas, mãos, sombras, letras, alinhamento.

## 3. Lista

**Marca**
- [ ] Letra, cores e logo conferem com `marca.json`
- [ ] Lado a lado com posts antigos, parece a mesma marca
- [ ] Lado a lado com o último post, não parece repetido

**Física**
- [ ] Todas as sombras caem para o mesmo lado
- [ ] O brilho nos objetos concorda com as sombras
- [ ] Tudo que está em pé encosta no chão
- [ ] Objetos na mesma altura têm sombras parecidas
- [ ] Nenhum recorte com franja ou resto de fundo

**Leitura**
- [ ] Um título, uma ideia, um caminho para o olho
- [ ] Nada importante coberto ou perto demais da borda
- [ ] Português revisado, com acentos

**Verdade**
- [ ] Datas, preços e números batem com a fonte
- [ ] Condições importantes estão visíveis
- [ ] Imagem ilustrativa não se passa por registro real
- [ ] Direito de uso de fotos, fontes e marcas

**Entrega**
- [ ] Tamanho certo, em ordem, com nomes numerados
- [ ] Emendas conferidas em `continuidade.jpg`
- [ ] Uma chamada para ação só

## 4. Entregar

- PNG numerados e a prévia.
- Legenda, fontes e créditos.
- **Texto alternativo** de cada arte: descreva a cena e transcreva o texto principal.
- Os prompts usados e o `montar.py`, para ajustar depois.

## 5. Aprender com o retorno

Quando a pessoa aprovar ou pedir mudança, pergunte a si mesmo em que nível está o comentário:

- "Fugiu da nossa cara" → faltou regra no nível **fixo**: atualize `marca.json`.
- "Está tudo igual" → há regra demais: passe algo para **flexível**.
- "Adorei esse efeito" → registre como receita, com prompt e valores.

Mude só o que foi pedido. Refazer o que já estava aprovado é o jeito mais rápido de perder a aprovação.
