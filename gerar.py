"""Gera as paginas de redirecionamento dos enderecos do site antigo (WordPress).

Uso: python3 gerar.py [caminho/do/sitegrupo2irmaos/public]
Sem o caminho, gera so as paginas deste repositorio. Com ele, atualiza tambem o _redirects do site.
"""
import pathlib, sys

SITE = 'https://www.grupo2irmaos.com.br'
LOJA = 'https://www.loja.grupo2irmaos.com.br'
MARCAS = {
    'cafe_alvorada': 'alvorada', 'cafe_ghini': 'ghini', 'cafe_florao': 'florao', 'cafe_ituano': 'ituano',
    'cafe_da_manha': 'da-manha', 'cafe_paulista': 'paulista', 'cafe_no_bule': 'no-bule',
    'cafe-pro-tork': 'pro-tork', 'cafe_pro_tork': 'pro-tork', 'cafe_sao_paulo': 'sao-paulo',
    'cafe_caturra': 'caturra', 'cafe_vilas_boas': 'vilas-boas', 'cafe_platinense': 'platinense',
    'cafe_popular': 'popular', 'cafe_cm': 'cm', 'cafe_bury': 'bury',
}
PAGINAS = {
    'sobre_nos': '#sobre', 'nossas_marcas': '#marcas', 'servicos': '#servicos', 'sua-marca': '#sua-marca',
    'certificacoes': '#certificacoes', 'abic': '#certificacoes', 'seloabic': '#certificacoes',
    'contato': '#contato', 'sac': '#contato', 'representantes': '#contato', 'privacidade': '#privacidade',
    'noticias': '', 'sliders-category/home': '', '2': '', '3': '', 'page/2': '', 'page/3': '',
}
PRODUTOS = ['loja', 'product-category/filtros-para-cafe',
            'product/filtro-alvorada-102-reutilizavel-5x-filtro-para-cafe-30unid',
            'product/filtro-alvorada-103-reutilizavel-5x-filtro-para-cafe-30unid']

mapa = {}
for lang in ('', 'en', 'es'):
    pre = f'{lang}/' if lang else ''
    base = f'{SITE}/' + (f'?lang={lang}' if lang else '')
    if lang:
        mapa[lang] = base
    for p, ancora in PAGINAS.items():
        mapa[pre + p] = base + ancora
    for p, marca in MARCAS.items():
        mapa[pre + p] = mapa[f'{pre}nossas_marcas/{p}'] = f'{base}#marca-{marca}'
    mapa[pre + 'banco-de-imagens'] = mapa[pre + 'gallery'] = f'{SITE}/banco-de-imagens'
    mapa[pre + 'trabalhe-conosco'] = f'{SITE}/trabalhe-conosco'
for p in PRODUTOS:
    mapa[p] = LOJA + '/'

HTML = '''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8" />
  <title>Grupo 2 Irmãos</title>
  <link rel="canonical" href="{canon}" />
  <meta http-equiv="refresh" content="0; url={url}" />
</head>
<body><p><a href="{url}">Ir para o novo endereço</a></p></body>
</html>
'''
aqui = pathlib.Path(__file__).parent
for origem, destino in mapa.items():
    d = aqui / origem
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(HTML.format(url=destino, canon=destino.split('#')[0].split('?')[0]), encoding='utf-8')

if len(sys.argv) > 1:
    linhas = ['# Enderecos do site antigo (WordPress). Gerado por gerar.py, no repositorio redireciona-www.']
    for origem, destino in mapa.items():
        alvo = destino.replace(SITE, '')
        for o in (f'/{origem}', f'/{origem}/'):
            if o != alvo:
                linhas.append(f'{o} {alvo} 301')
    linhas += ['# Demais enderecos', f'/product/* {LOJA}/ 301', f'/product-category/* {LOJA}/ 301',
               '/nossas_marcas/* /#marcas 301', '/en/* /?lang=en 301', '/es/* /?lang=es 301',
               '/page/* / 301', '/category/* / 301', '/sliders-category/* / 301']
    (pathlib.Path(sys.argv[1]) / '_redirects').write_text('\n'.join(linhas) + '\n', encoding='utf-8')
print(len(mapa), 'enderecos')
