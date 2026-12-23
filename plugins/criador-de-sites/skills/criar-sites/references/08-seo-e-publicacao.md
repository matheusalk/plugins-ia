# 8. SEO e publicação

## SEO básico [recomendação]

O projeto de origem foi ao ar com título, descrição e textos em HTML. O resto desta lista é boa prática, ainda não comprovada nele.

- **Título:** marca e o que faz, até uns 60 caracteres.
- **Descrição:** uma frase útil, até uns 155 caracteres.
- **Texto de verdade no HTML**, nunca dentro de imagem ou canvas.
- **Endereço oficial**, imagem de compartilhamento e ícone:

```html
<link rel="canonical" href="https://SEU-DOMINIO/">
<link rel="icon" href="assets/icone.png">
<meta property="og:type" content="website">
<meta property="og:title" content="Marca | O que faz">
<meta property="og:description" content="A mesma frase da descrição.">
<meta property="og:image" content="https://SEU-DOMINIO/assets/compartilhar.jpg">
<meta property="og:locale" content="pt_BR">
```

A imagem de compartilhamento costuma ter 1200×630 e o endereço dela precisa ser completo.

- **Negócio local:** dados estruturados com nome, endereço, telefone e horário **reais**. Falta algum? Tire o campo.

```html
<script type="application/ld+json">
{ "@context": "https://schema.org", "@type": "LocalBusiness", "name": "[preencher]", "telephone": "[preencher]", "url": "https://SEU-DOMINIO/" }
</script>
```

## Privacidade

- Site com pixel, estatística ou formulário precisa de política de privacidade. Peça à pessoa para validar o texto. [recomendação]
- Link que não leva a lugar nenhum não vai ao ar: tire até existir. [testado]
- Nunca deixe chave ou senha no código da página. Tudo que está no site é público.

## Testar no computador

O servidor simples do Python não entrega trechos de arquivo, e por isso **o vídeo não avança**. Este entrega: [testado]

```python
# arquivo: servidor.py
# uso: python servidor.py 8080 pasta-do-site
import os, re, sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer


class Trechos(SimpleHTTPRequestHandler):
    def send_head(self):
        self.falta = None
        m = re.fullmatch(r"bytes=(\d+)-(\d*)", self.headers.get("Range", ""))
        caminho = self.translate_path(self.path)
        if not m or not os.path.isfile(caminho):
            return super().send_head()
        total = os.path.getsize(caminho)
        ini, fim = int(m[1]), min(int(m[2] or total - 1), total - 1)
        if ini > fim:
            self.send_error(416)
            return None
        f = open(caminho, "rb")
        f.seek(ini)
        self.falta = fim - ini + 1
        self.send_response(206)
        self.send_header("Content-Type", self.guess_type(caminho))
        self.send_header("Content-Range", f"bytes {ini}-{fim}/{total}")
        self.send_header("Content-Length", str(self.falta))
        self.end_headers()
        return f

    def end_headers(self):
        self.send_header("Accept-Ranges", "bytes")
        super().end_headers()

    def copyfile(self, origem, saida):
        try:
            if self.falta is None:
                return super().copyfile(origem, saida)
            while self.falta > 0 and (b := origem.read(min(65536, self.falta))):
                saida.write(b)
                self.falta -= len(b)
        except (ConnectionResetError, ConnectionAbortedError, BrokenPipeError):
            pass


ThreadingHTTPServer(("127.0.0.1", int(sys.argv[1])), partial(Trechos, directory=sys.argv[2])).serve_forever()
```

## Publicar

### Antes

- [ ] A pessoa **pediu** para publicar.
- [ ] Você sabe qual endereço vai mudar. Se há mais de um site parecido, abra os dois e compare. [testado]
- [ ] Todos os `[preencher]` saíram.
- [ ] Páginas de teste apagadas.
- [ ] O número na versão (`?v=2`) mudou em todos os arquivos alterados.
- [ ] O maior arquivo cabe no limite do repositório e da hospedagem. O GitHub recusa arquivo acima de 100 MB.

### Substituir um site que já está no ar [testado]

1. Clone o repositório do site antigo numa pasta temporária.
2. Marque a versão atual, para poder voltar:

```bash
git tag site-antigo
git push origin site-antigo
```

3. Troque os arquivos, confira a lista do que vai entrar e faça o commit.
4. Envie para o ramo principal. Se a hospedagem estiver ligada ao repositório, ela publica sozinha.

### Depois

Confira **no endereço final**, não só no computador:

- [ ] a página abre e o título é o novo;
- [ ] todos os arquivos respondem;
- [ ] o vídeo toca e avança;
- [ ] os botões têm o endereço certo;
- [ ] abre no celular de verdade.

Diga à pessoa: o endereço, o que foi trocado, como voltar e o que não deu para testar.
