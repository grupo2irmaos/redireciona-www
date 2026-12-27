# redireciona-www

Leva quem acessa `grupo2irmaos.com.br` (sem www) para `https://www.grupo2irmaos.com.br`.

Publicado pelo GitHub Pages. O site em si fica em outro repositório.

## Endereços do site antigo

O Google conhece as páginas do WordPress sem `www`. Cada pasta daqui (`cafe_ghini/`, `en/`...) é um desses endereços e leva direto à página nova.

Para incluir um endereço, altere o mapa em `gerar.py` e rode `python3 gerar.py ../sitegrupo2irmaos/public`, que atualiza também o `_redirects` do site. Publique os dois repositórios.
