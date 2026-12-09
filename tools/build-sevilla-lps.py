#!/usr/bin/env python3
"""Build the rich /salas-de-reuniones-sevilla and /espacios-para-eventos-sevilla pages
(template: despachos-sevilla.html, same layout as build-salas-reuniones-barcelona.py).

Inventory = real rooms published in SpacesON (search-data/sevilla.js of 08/12/2026 +
Bubble Live company addresses, 09/12/2026). Zones from postal codes.
- Meeting rooms: 32 rooms tagged salas-de-reuniones (placeholder prices < 5 €/h excluded).
- Event spaces: 26 rooms for 30+ people (placeholder prices < 5 €/h excluded from stats).
Premium badge = real subscribers only (list confirmed by the owner). Non-subscriber
company names are never printed. Re-run by hand after inventory or subscriber changes.
"""
import json, html, os

SP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
tpl = open(os.path.join(SP, 'despachos-sevilla.html'), encoding='utf-8').read().split('\n')
BASE = 'https://www.spaces-on.com'
E = html.escape
PREMIUM_COMPANIES = {'TELESECRETARIADO AM COMUNICACIONES', 'Arcadia Coworking'}

ROOMDATA = {
 "919300": {
  "path": "sala-de-reuniones-sevilla-1789381630756x849395946948919300",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1789380569118x373023555265421500/7K6A8302%20-%20copia.jpg",
  "cap": 10,
  "m2": 12,
  "co": "TELESECRETARIADO AM COMUNICACIONES"
 },
 "301600": {
  "path": "268-sala-de-reuniones-sevilla-1653341246361x245359582894301600",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/5955/reuniones_sevilla.jpg",
  "cap": 10,
  "m2": 20,
  "co": "Centro de Negocios Sevilla Center"
 },
 "195500": {
  "path": "1364-la-sala-m-sevilla-1653376969705x695223100296195500",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/6606/ArcadiaCoworking_GGM5237_026-como-objeto-inteligente-1.jpg",
  "cap": 20,
  "m2": 25,
  "co": "Arcadia Coworking"
 },
 "345500": {
  "path": "sala-guadalquivir-1754644364836x384471291930345500",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1754644487296x391242378537413700/Sala%20de%20reuniones%20TO%201-1920x1080.jpg",
  "cap": 9,
  "m2": 15,
  "co": ""
 },
 "094850": {
  "path": "146-sala-premium-sevilla-1653416289437x491270237855094850",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1790083250589x483693878099621800/S21%2001.jpg",
  "cap": 12,
  "m2": 22,
  "co": "CN Sevilla"
 },
 "692200": {
  "path": "869-sala-de-reuniones-sevilla-1653416024824x753468739600692200",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1791896588346x217050905917427260/1.2%20Image.jpg",
  "cap": 35,
  "m2": 40,
  "co": "Thinking Company"
 },
 "190000": {
  "path": "sala-de-reunion-sevilla-1787731733615x849661944616190000",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1787731973220x330535610783111900/Image%20%284%29.jpg",
  "cap": 6,
  "m2": 25,
  "co": "INN OFFICES WORKSPACES SL"
 },
 "140600": {
  "path": "sala-club-galia--sevilla-1790152119478x922591027667140600",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1790151811361x388086326287363260/JL240327GALIANERVION-11.JPG",
  "cap": 12,
  "m2": 46,
  "co": "Galia Business Center"
 },
 "795140": {
  "path": "sala-de-juntas-sevilla-1779963722961x402574952888795140",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1779963594850x412868645454746750/Sala%20de%20Juntas%20Cartuja.png",
  "cap": 8,
  "m2": 15,
  "co": "Centro de Negocios Cartuja"
 },
 "015500": {
  "path": "3365-sala-de-reuniones-sevilla-1653376698311x870369108672015500",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/18226/foto_2.jpg",
  "cap": 30,
  "m2": 50,
  "co": "The Creative Corner"
 },
 "353300": {
  "path": "1332-sala-de-reunion-1-sevilla-1653341447266x786339526284353300",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/9472/INNOFFICE_2017_SEVILLA-10__640x427_.jpg",
  "cap": 22,
  "m2": 45,
  "co": "Inn Offices Estadio Olímpico"
 },
 "254400": {
  "path": "776-sala-de-reunion-mairena-del-aljarafe-1653416024868x530305094913254400",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/15257/Sala_Reuni_n_2.jpg",
  "cap": 8,
  "m2": 22,
  "co": "Inn Offices Group S.A"
 },
 "408000": {
  "path": "2134-sala-de-reuniones-sum-1-sevilla-1653341463762x585628371083408000",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/11449/38.jpg",
  "cap": 120,
  "m2": 180,
  "co": "CENTRO DE NEGOCIOS GALIA PUERTO"
 },
 "411800": {
  "path": "3368-sala-de-reuniones-sevilla-1653376698405x983938541976411800",
  "img": "",
  "cap": 6,
  "m2": 30,
  "co": "RAFAEL BAREA BETANZOS"
 },
 "267140": {
  "path": "3263-gran-auditorio-cartuja-center-cite-sevilla-1653376698499x337277302995267140",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/17702/AUDITORIO_1.jpg",
  "cap": 2000,
  "m2": 2,
  "co": "Cartuja Center CITE"
 },
 "456800": {
  "path": "3502-galeria-completa-sevilla-1653341978627x550827190581456800",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/18837/_VSM3464-HDR-min.jpg",
  "cap": 135,
  "m2": 600,
  "co": "IKONO Xperience"
 },
 "575500": {
  "path": "2333-sala-400-m2-sevilla-centro-sevilla-1653416289304x747386478992575500",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/20158/Playground_Z1___Óscar_Romero___018.jpg",
  "cap": 60,
  "m2": 400,
  "co": "Magma"
 },
 "586700": {
  "path": "2875-inn-offices-torre-sevilla-sevilla-1653376431464x670170076255586700",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/15802/torre.jpg",
  "cap": 100,
  "m2": 40,
  "co": "Inn Offices"
 },
 "589000": {
  "path": "3804-sala-para-eventos-sevilla-1653376705463x484717761926589000",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/20237/Aula_Formato_Escuela__1_-min.jpg",
  "cap": 60,
  "m2": 80,
  "co": "Javier Lopez Fernandez"
 },
 "385400": {
  "path": "2478-local-para-eventos-gatronomicos-presentaciones-y-showcooking-sevilla-1653336785887x764416117892385400",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/13605/gastro_aljarafe_fachada.jpg",
  "cap": 80,
  "m2": 100,
  "co": "Gastro Aljarafe"
 },
 "572800": {
  "path": "2979-sala-70m2-patio-cocina-sevilla-centro-sevilla-1653375761051x440938122257572800",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/19296/setex-14.jpeg",
  "cap": 30,
  "m2": 80,
  "co": "Magma"
 },
 "856100": {
  "path": "sala-de-formaci%C3%B3n-2-sevilla-1779963297564x540213673095856100",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1779962899999x729560631871462000/Sala%20de%20formaci%C3%B3n%202%20Cartuja.jpg",
  "cap": 80,
  "m2": 115,
  "co": "Centro de Negocios Cartuja"
 },
 "401500": {
  "path": "280-sala-vilamar-sevilla-1653340051581x875497391684401500",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1734085057454x145155486342358300/SALA%20FORMACI%C3%93N%203-4.jpg",
  "cap": 55,
  "m2": 60,
  "co": "Centro de Negocios Inn Offices Torneo"
 },
 "232100": {
  "path": "2089-sala-multiusos-sevilla-1653341449182x317251751337232100",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/11156/IMG_20180129_194325.jpg",
  "cap": 35,
  "m2": 30,
  "co": "Persevoice group S.L"
 }
}

def room(rid, name, zone, h, extra, cap=None, m2=None, show_co=False):
    d = ROOMDATA[rid]
    return dict(rid=rid, name=name, zone=zone, h=h, extra=extra, path=d['path'], img=d['img'],
                cap=cap or d['cap'], m2=d['m2'] if m2 is None else m2, co=d['co'],
                premium=d['co'] in PREMIUM_COMPANIES, show_co=show_co or d['co'] in PREMIUM_COMPANIES)

fmt = lambda p: (f'{p:g}'.replace('.', ',')) + ' €/h'
rp = lambda rid: '/espacio-horas/' + ROOMDATA[rid]['path']
link = lambda rid, t: f'<a href="{rp(rid)}" class="text-primary font-semibold hover:underline">{t}</a>'


def card(r, city_alt):
    href = '/espacio-horas/' + r['path']
    badge = ('<span class="absolute top-3 left-3 bg-amber-400 text-amber-950 text-xs font-bold px-2.5 py-1 rounded-full shadow">'
             '★ Premium</span>') if r['premium'] else ''
    border = 'border-amber-400 ring-2 ring-amber-300' if r['premium'] else 'border-outline-variant'
    meta = f'{r["zone"]} · hasta {r["cap"]:,} personas'.replace(',', '.') + (f' · {r["m2"]:g} m²' if r['m2'] else '')
    co = f'<p class="text-xs font-semibold text-primary mb-1">{E(r["co"])}</p>' if r['show_co'] else ''
    price = fmt(r['h']) if r['h'] else 'Precio a consultar'
    return f'''<article class="bg-white rounded-xl border {border} shadow-sm hover:shadow-md transition-shadow overflow-hidden flex flex-col">
            <a href="{href}" class="relative block aspect-[4/3] bg-surface-container overflow-hidden">{badge}<img src="{r["img"]}" alt="{E(r["name"])} {city_alt}" loading="lazy" class="w-full h-full object-cover" onerror="this.style.display='none'"></a>
            <div class="p-5 flex flex-col flex-1">
              {co}<h3 class="font-manrope font-semibold text-on-surface mb-1"><a href="{href}" class="hover:text-primary">{E(r["name"])}</a></h3>
              <p class="text-sm text-on-surface-variant mb-1">{E(meta)}</p>
              <p class="text-xs text-slate-500 mb-3">{E(r["extra"])}</p>
              <p class="mt-auto text-primary font-bold">{price}</p>
            </div>
          </article>'''


def info_card(icon, title, text, href, cta='Ver salas'):
    return f'''<article class="bg-white rounded-xl p-6 border border-outline-variant shadow-sm hover:shadow-md transition-shadow flex flex-col">
            <div class="w-10 h-10 rounded-lg bg-primary-fixed flex items-center justify-center mb-4"><span class="material-symbols-outlined text-primary" style="font-size:22px;">{icon}</span></div>
            <h3 class="font-manrope font-semibold text-lg text-on-surface mb-2">{title}</h3>
            <p class="text-sm text-on-surface-variant flex-1 mb-5">{text}</p>
            <a href="{href}" class="text-sm font-bold text-primary hover:underline inline-flex items-center gap-1">{cta} <span class="material-symbols-outlined" style="font-size:16px;">arrow_forward</span></a>
          </article>'''


chip = lambda icon, t: (f'<div class="flex items-center gap-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full border border-white/20 text-sm font-semibold">'
                        f'<span class="material-symbols-outlined text-blue-200" style="font-size:18px;">{icon}</span>{t}</div>')
pill = lambda href, t: f'<a href="{href}" class="bg-surface-container-low border border-outline-variant text-sm text-on-surface-variant px-4 py-2 rounded-full hover:border-primary hover:text-primary transition-colors">{t}</a>'
head_assets = '\n'.join(tpl[16:60])
SAME_CITY_ALL = [('/sevilla', 'Alquiler de salas en Sevilla'), ('/salas-de-reuniones-sevilla', 'Salas de reuniones en Sevilla'),
                 ('/espacios-para-eventos-sevilla', 'Espacios para eventos en Sevilla'), ('/aulas-de-formacion-sevilla', 'Aulas de formación en Sevilla'),
                 ('/salas-de-conferencias-sevilla', 'Salas de conferencias en Sevilla'), ('/auditorios-sevilla', 'Auditorios en Sevilla'),
                 ('/despachos-sevilla', 'Despachos por horas en Sevilla'), ('/coworking-sevilla', 'Coworking en Sevilla')]


def build(cfg):
    slug, URL = cfg['slug'], f"{BASE}/{cfg['slug']}"
    ordered = (sorted(cfg['rooms'], key=lambda r: not r['premium']) if cfg.get('keep_order')
               else sorted(cfg['rooms'], key=lambda r: (not r['premium'], r['h'] or 9999)))
    same_city = [x for x in SAME_CITY_ALL if x[0] != '/' + slug]
    form = '\n'.join(tpl[106:160])
    form = (form.replace('seo_despachos_sevilla', cfg['source'])
                .replace('Necesito un despacho para 2 personas el jueves de 10 a 12h en el centro…', cfg['placeholder']))
    assert cfg['source'] in form and 'value="sevilla"' in form and 'despacho' not in form.lower()
    faq = cfg['faq']
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': URL + '#webpage', 'name': cfg['h1'], 'description': cfg['desc'], 'url': URL, 'inLanguage': 'es-ES'},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Sevilla', 'item': BASE + '/sevilla'},
            {'@type': 'ListItem', 'position': 3, 'name': cfg['crumb'], 'item': URL}]},
        {'@type': 'ItemList', 'name': cfg['list_name'], 'numberOfItems': len(ordered),
         'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + '/espacio-horas/' + r['path'], 'name': r['name']}
                             for i, r in enumerate(ordered)]},
        {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in faq]},
    ]}
    zone_rows = ''.join(f'<li class="flex justify-between"><span>{z}</span><strong class="text-on-surface">{n} salas · {m}</strong></li>' for z, n, m in cfg['zones'])
    hero = cfg['hero']
    other = ''.join(pill(f'/{cfg["other_prefix"]}-{s}', f'{cfg["other_label"]} en {n}') for s, n in cfg['other'])
    page = f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{E(cfg['title'])}</title>
  <meta name="description" content="{E(cfg['desc'])}">
  <link rel="canonical" href="{URL}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_ES">
  <meta property="og:title" content="{E(cfg['title'])}">
  <meta property="og:description" content="{E(cfg['desc'])}">
  <meta property="og:url" content="{URL}">
  <meta property="og:image" content="{hero['img']}">
  <meta property="og:site_name" content="SpacesON">
  <meta name="twitter:card" content="summary_large_image">
{head_assets}
  <script type="application/ld+json">{json.dumps(schema, ensure_ascii=False)}</script>
</head>
<body class="bg-background text-on-background antialiased">
<header class="bg-white/95 backdrop-blur-md fixed top-0 w-full z-50 border-b border-slate-100 shadow-[0px_4px_20px_rgba(0,0,0,0.05)]">
  <div class="max-w-container mx-auto px-6 lg:px-8 flex justify-between items-center h-20 font-manrope">
    <a href="https://www.spaces-on.com/" aria-label="SpacesON – Inicio">
      <img src="https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/cdn-cgi/image/w=256,h=58,f=auto,dpr=1,fit=contain/f1646994317814x828586060169743900/logo-spaceson-new-88760611600fa9c95c976f077a9d060b5a612b120f9d10c1bdd95616fe9efe77.png" alt="SpacesON Logo" class="h-10 w-auto" width="220" height="40">
    </a>
    <nav class="hidden md:flex gap-6 text-sm font-semibold text-on-surface-variant" aria-label="Navegación principal">
      <a href="#salas" class="hover:text-primary transition-colors">{cfg['nav_rooms']}</a>
      <a href="#precios" class="hover:text-primary transition-colors">Precios</a>
      <a href="#zonas" class="hover:text-primary transition-colors">Zonas</a>
      <a href="#faq" class="hover:text-primary transition-colors">FAQ</a>
    </nav>
    <a href="#lead-form" class="hidden md:inline-flex bg-primary text-on-primary text-sm font-bold px-5 py-2.5 rounded-lg hover:bg-primary-container transition-colors">Solicitar propuestas</a>
  </div>
</header>
<main class="pt-20">
<section class="relative min-h-[760px] flex items-center overflow-hidden" aria-label="{E(cfg['h1'])}">
    <div class="absolute inset-0 z-0">
      <img src="{hero['img']}" alt="{E(cfg['hero_alt'])}" class="w-full h-full object-cover" fetchpriority="high">
      <div class="absolute inset-0 bg-gradient-to-r from-[#001c40]/95 via-[#003f87]/85 to-[#003f87]/60"></div>
    </div>
    <div class="max-w-container mx-auto px-6 lg:px-8 relative z-10 w-full py-20 grid lg:grid-cols-2 gap-12 items-center">
      <div class="text-white space-y-5">
        <nav aria-label="Breadcrumb">
          <ol class="flex items-center gap-1.5 text-blue-200 text-sm flex-wrap">
            <li><a href="https://www.spaces-on.com/" class="hover:text-white transition-colors">Inicio</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li><a href="/sevilla" class="hover:text-white transition-colors">Sevilla</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li class="text-white font-semibold" aria-current="page">{cfg['crumb']}</li>
          </ol>
        </nav>
        <p class="text-sm font-semibold uppercase tracking-widest text-blue-300">Alquiler por horas · Sin comisiones</p>
        <h1 class="font-manrope text-4xl lg:text-5xl font-bold leading-tight tracking-tight max-w-xl">{cfg['h1']}</h1>
        <p class="text-lg text-blue-100 max-w-lg leading-relaxed">{cfg['hero_text']}</p>
        <div class="flex flex-wrap gap-3 pt-2">{''.join(chip(i, t) for i, t in cfg['chips'])}</div>
      </div>
{form}

<section id="salas" class="py-20 bg-white">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">{cfg['rooms_h2']}</h2>
        <p class="text-lg text-on-surface-variant">{cfg['rooms_intro']}</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{''.join(card(r, cfg['city_alt']) for r in ordered)}</div>
      <div class="mt-10 text-center"><a href="{cfg['list']}" class="inline-flex items-center gap-2 bg-primary text-on-primary font-bold px-6 py-3 rounded-lg hover:bg-primary-container transition-colors">{cfg['list_cta']} <span aria-hidden="true">→</span></a></div>
    </div>
  </section>
<section id="precios" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">{cfg['prices_h2']}</h2>
        <p class="text-lg text-on-surface-variant">{cfg['prices_intro']}</p>
      </div>
      <div class="grid lg:grid-cols-[1fr_300px] gap-12">
        <div class="space-y-5 text-base text-on-surface leading-relaxed">{''.join('<p>' + p + '</p>' for p in cfg['body'])}</div>
        <aside class="space-y-5">
          <div class="bg-white border border-outline-variant rounded-xl p-5 shadow-sm">
            <h3 class="font-manrope font-semibold text-on-surface mb-3">Precios en Sevilla</h3>
            <ul class="space-y-2 text-sm text-on-surface-variant">{''.join(f'<li class="flex justify-between"><span>{a}</span><strong class="text-on-surface">{b}</strong></li>' for a, b in cfg['stats'])}</ul>
            <h3 class="font-manrope font-semibold text-on-surface mt-5 mb-3">Por zona (salas · mediana)</h3>
            <ul class="space-y-2 text-sm text-on-surface-variant">{zone_rows}</ul>
            <p class="text-xs text-slate-500 mt-3">Datos de las salas publicadas en SpacesON, diciembre de 2026.</p>
          </div>
          <div class="bg-white border border-outline-variant rounded-xl p-5 shadow-sm">
            <h3 class="font-manrope font-semibold text-on-surface mb-3">¿No encuentras la tuya?</h3>
            <p class="text-sm text-on-surface-variant mb-4">Cuéntanos día, horas y número de personas y te enviamos opciones en menos de 24h, sin coste.</p>
            <a href="#lead-form" class="block w-full text-center bg-primary text-on-primary text-sm font-bold py-3 rounded-lg hover:bg-primary-container transition-colors">Solicitar propuestas gratis</a>
          </div>
        </aside>
      </div>
    </div>
  </section>
<section id="usos" class="py-20 bg-white">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">{cfg['uses_h2']}</h2>
        <p class="text-lg text-on-surface-variant">{cfg['uses_intro']}</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">{''.join(info_card(*u) for u in cfg['uses'])}</div>
    </div>
  </section>
<section id="zonas" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">{cfg['zones_h2']}</h2>
        <p class="text-lg text-on-surface-variant">Dónde están hoy las salas publicadas en SpacesON y cuánto cuestan.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">{''.join(info_card(*z) for z in cfg['zone_cards'])}</div>
    </div>
  </section>
<section class="py-16 bg-white" aria-label="Navegación interna de contenidos">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-8">
        <h2 class="font-manrope text-2xl font-semibold text-primary mb-2">Sigue explorando opciones</h2>
        <p class="text-on-surface-variant">Otros espacios en Sevilla y en otras ciudades.</p>
      </div>
      <div class="space-y-8">
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Otros espacios en Sevilla</h3><nav class="flex flex-wrap gap-2" aria-label="Otros espacios en Sevilla">{''.join(pill(h, t) for h, t in same_city)}</nav></div>
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">{cfg['other_label']} en otras ciudades</h3><nav class="flex flex-wrap gap-2" aria-label="{cfg['other_label']} en otras ciudades">{other}</nav></div>
      </div>
    </div>
  </section>
<section id="faq" class="py-20 bg-surface-container-low">
    <div class="max-w-[800px] mx-auto px-6 lg:px-8">
      <div class="mb-10 text-center">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Preguntas frecuentes</h2>
        <p class="text-on-surface-variant">{cfg['faq_intro']}</p>
      </div>
      <div class="space-y-3">{''.join(f"""<details class="group bg-white border border-outline-variant rounded-xl overflow-hidden open:shadow-sm transition-shadow">
          <summary class="list-none flex justify-between items-center cursor-pointer px-6 py-5 font-manrope font-semibold text-on-surface select-none">
            <span>{E(q)}</span>
            <span class="material-symbols-outlined text-primary faq-arrow shrink-0 ml-4">expand_more</span>
          </summary>
          <div class="px-6 pb-5 text-sm text-on-surface-variant leading-relaxed border-t border-outline-variant pt-4">{E(a)}</div>
        </details>""" for q, a in faq)}</div>
    </div>
  </section>
</main>
<footer class="bg-inverse-surface text-inverse-on-surface pt-16 pb-10">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="flex flex-col md:flex-row md:items-start gap-10 mb-12">
        <div class="shrink-0">
          <a href="https://www.spaces-on.com/" aria-label="SpacesON – Inicio">
            <img src="https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/cdn-cgi/image/w=256,h=58,f=auto,dpr=1,fit=contain/f1646994317814x828586060169743900/logo-spaceson-new-88760611600fa9c95c976f077a9d060b5a612b120f9d10c1bdd95616fe9efe77.png" alt="SpacesON Logo" class="h-9 w-auto brightness-[10]" width="200" height="36">
          </a>
          <p class="text-sm text-slate-400 mt-2 max-w-xs leading-relaxed">Marketplace B2B de salas por horas en España. Reuniones, formación y eventos sin comisiones.</p>
        </div>
        <div class="grid grid-cols-2 md:grid-cols-3 gap-8 flex-1 text-sm">
          <div>
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Sevilla</h4>
            <ul class="space-y-2">{''.join(f'<li><a href="{h}" class="text-slate-400 hover:text-white transition-colors">{t}</a></li>' for h, t in same_city[:5])}</ul>
          </div>
          <div>
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">{cfg['other_label']}</h4>
            <ul class="space-y-2">{''.join(f'<li><a href="/{cfg["other_prefix"]}-{s}" class="text-slate-400 hover:text-white transition-colors">{n}</a></li>' for s, n in cfg['other'][:5])}</ul>
          </div>
          <div>
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">SpacesON</h4>
            <ul class="space-y-2">
              <li><a href="/" class="text-slate-400 hover:text-white transition-colors">Inicio</a></li>
              <li><a href="/busqueda-gratuita-espacios-reuniones-eventos" class="text-slate-400 hover:text-white transition-colors">Búsqueda gratuita</a></li>
              <li><a href="/promocionar-espacios-eventos" class="text-slate-400 hover:text-white transition-colors">Publica tu espacio</a></li>
            </ul>
          </div>
        </div>
      </div>
      <div class="border-t border-white/10 pt-8">
        <p class="text-xs text-slate-600 mt-4">© 2026 SpacesON · <a href="https://www.spaces-on.com/privacidad/" class="hover:text-slate-400 transition-colors">Política de privacidad</a> · <a href="https://www.spaces-on.com/aviso-legal/" class="hover:text-slate-400 transition-colors">Aviso legal</a></p>
      </div>
    </div>
  </footer>
</body>
</html>
'''
    open(os.path.join(SP, slug + '.html'), 'w', encoding='utf-8').write(page)
    print('written', slug, len(page))


# ---------------------------------------------------------------- salas de reuniones
M = [
    room('919300', 'Sala de reuniones con pantalla de 55"', 'Centro · C. Laraña', 20, 'Café y agua bajo petición · media jornada 60 € · día 90 €'),
    room('301600', 'Sala de reuniones en el centro', 'Centro · C. Laraña', 18, 'TV de 45" · asistencia administrativa · media jornada 70 €'),
    room('195500', 'Sala M – aula y sala de reuniones', 'Centro · C. Cuna', 15, 'Luz natural · mobiliario modulable · día 100 €'),
    room('345500', 'Sala Guadalquivir', 'Centro · Paseo de las Delicias', 20, 'Vistas al río · coffee opcional en terraza frente a la Torre del Oro'),
    room('094850', 'Sala Premium a pie de calle', 'Centro · Pl. Aviador Ruiz de Alda', 35, 'Smart TV, proyector y pizarra · media jornada 100 €'),
    room('692200', 'Sala multiusos con luz natural', 'Centro · Pasaje Mallol', 20, 'Reuniones, talleres y charlas · media jornada 75 € · día 150 €'),
    room('190000', 'Sala de reuniones en Nervión', 'Nervión', 23, 'Reuniones, presentaciones y entrevistas'),
    room('140600', 'Sala club en dos estancias', 'Nervión · Av. Eduardo Dato', None, 'Ambiente discreto y elegante · media jornada 350 € · día 580 €'),
    room('795140', 'Sala de juntas', 'Cartuja · C. Charles Darwin', 31, 'TV, pizarra y climatización · media jornada 124 €'),
    room('015500', 'Sala de reuniones y talleres', 'Santa Justa · Av. de Kansas City', 15, 'A 5 min del AVE · fácil aparcamiento · luz natural'),
    room('353300', 'Sala de reunión para 22', 'Cartuja · Estadio Olímpico', 30, 'Proyector, pizarra y asistencia técnica'),
    room('254400', 'Sala de reunión luminosa', 'Aljarafe · Mairena del Aljarafe', 20, 'TV para videoconferencias · día 240 €'),
    room('408000', 'Sala SUM con escenario', 'Los Remedios · C. Esclusa', 100, 'Escenario, megafonía y 4 pantallas · día 500 €'),
]
M_LIST = '/espacios-horas/sevilla?tipo=salas-de-reuniones'
build(dict(
    slug='salas-de-reuniones-sevilla', source='seo_salas_reuniones_sevilla', rooms=M, list=M_LIST,
    placeholder='Necesito una sala para 8 personas el jueves de 9 a 13h en el centro…',
    title='Salas de reuniones en Sevilla por horas desde 10 €/h | SpacesON',
    desc='Alquila una sala de reuniones en Sevilla por horas: 32 salas en el Centro, Nervión, Cartuja y el Aljarafe, de 6 a 120 personas, desde 10 €/h (mediana 21,5 €/h). Sin comisiones.',
    h1='Salas de reuniones en Sevilla por horas', crumb='Salas de reuniones en Sevilla', nav_rooms='Salas',
    list_name='Salas de reuniones por horas en Sevilla', city_alt='en Sevilla',
    hero=M[0], hero_alt='Sala de reuniones por horas en el centro de Sevilla',
    hero_text='32 salas de reuniones en Sevilla, de 6 a 120 personas, desde 10 €/hora. En el Centro, Nervión, la Cartuja o el Aljarafe: reservas las horas que necesitas y tratas directamente con el espacio.',
    chips=[('meeting_room', '32 salas en Sevilla'), ('euro', 'Desde 10 €/h · mediana 21,5 €/h'), ('payments', 'Sin comisiones')],
    rooms_h2='Salas de reuniones por horas en Sevilla',
    rooms_intro=f'Una selección de {len(M)} salas reales por zona y tamaño. Precio por hora fijado por cada espacio, sin comisiones.',
    list_cta='Ver las 32 salas de reuniones en Sevilla',
    prices_h2='Alquiler de salas de reuniones en Sevilla: precios y zonas', prices_intro='Datos reales de las 32 salas publicadas en SpacesON.',
    body=[
        'El <strong>alquiler de una sala de reuniones en Sevilla por horas</strong> te da un espacio profesional para ver a un cliente, hacer una entrevista o reunir a tu equipo sin pagar una oficina todo el mes. Reservas una, dos o cuatro horas, o una media jornada, y el espacio se encarga de la limpieza, la conexión y el mobiliario.',
        'Hoy hay <strong>32 salas de reuniones en Sevilla</strong> y su área metropolitana publicadas en SpacesON. Hay salas desde <strong>10 €/hora</strong>, el <strong>precio mediano es de 21,5 €/hora</strong> y nueve de cada diez cuestan 46 €/hora o menos. Las más caras son salas grandes para formaciones o conferencias, como la sala SUM con escenario de Los Remedios, para 120 personas (100 €/hora). Cada espacio fija su precio y algunos lo indican sin IVA, así que confírmalo al reservar.',
        f'El <strong>Centro</strong> concentra la mayor oferta: 8 salas con un precio mediano de 20 €/hora, entre la Encarnación (calle Laraña), la calle Cuna, el Pasaje Mallol y el Paseo de las Delicias, frente al Guadalquivir. Incluso hay {link("411800", "una sala para 6 personas con vistas a la Catedral desde la Plaza del Cabildo")} por 10 €/hora. En <strong>Nervión</strong>, la zona de oficinas en torno a la Avenida Eduardo Dato, hay 6 salas (mediana 25 €/hora), y en la <strong>Cartuja</strong>, junto al parque tecnológico y el Estadio Olímpico, 5 salas (mediana 30 €/hora).',
        'Si tus asistentes llegan en coche, el <strong>Aljarafe</strong> (Mairena del Aljarafe, Tomares, San Juan de Aznalfarache) suma 7 salas con un precio mediano de 20 €/hora y aparcamiento más sencillo. Y si vienen en tren, junto a la estación de <strong>Santa Justa</strong> hay una sala para 30 personas a 15 €/hora, a cinco minutos del AVE.',
        'Para <strong>reuniones pequeñas de 2 a 6 personas</strong> hay salas desde 10 €/hora en el centro. Para <strong>equipos de 8 a 12 personas</strong>, las salas de la calle Laraña (18 y 20 €/hora) o la Sala Premium a pie de calle (35 €/hora), con proyector y pizarra. Y para <strong>formaciones o talleres de 20 a 40 personas</strong>, la Sala M de la calle Cuna (20 personas, 15 €/hora) o la sala multiusos del Pasaje Mallol (35 personas, 20 €/hora).',
        'En la selección de arriba destaca la sala de <strong>Telesecretariado AM Comunicaciones</strong>, en la calle Laraña, a un paso de las Setas de la Encarnación: hasta 10 personas, pantalla de 55 pulgadas, internet de alta velocidad y servicio de café y agua bajo petición, por 20 €/hora o 90 € la jornada completa.',
        'Antes de reservar, revisa tres cosas: el <strong>número de personas</strong> y el montaje que necesitas (consejo, en U, escuela o teatro), el <strong>tiempo mínimo</strong> de reserva, y si necesitas <strong>pantalla, proyector o videoconferencia</strong>. Si no encuentras lo que buscas, cuéntanos fecha, horario y asistentes y te enviamos opciones en menos de 24 horas.',
    ],
    stats=[('Salas publicadas', '32'), ('Desde', '10 €/h'), ('Precio mediano', '21,5 €/h'), ('Capacidad', '6 a 120 personas')],
    zones=[('Centro', 8, '20 €/h'), ('Aljarafe', 7, '20 €/h'), ('Nervión', 6, '25 €/h'), ('Cartuja', 5, '30 €/h'), ('Norte (Torneo)', 2, '36 €/h')],
    uses_h2='¿Qué sala de reuniones elegir en Sevilla?', uses_intro='Según cuántos sois y para qué la necesitas.',
    uses=[
        ('handshake', 'Reunión con un cliente', 'Hasta 9 personas con vistas al Guadalquivir y coffee opcional en una terraza frente a la Torre del Oro, por 20 €/h.', rp('345500'), 'Ver sala'),
        ('groups', 'Reunión de equipo', 'Hasta 10 personas en la calle Laraña con pantalla de 55" y café, desde 20 €/h o 90 € la jornada.', rp('919300'), 'Ver sala'),
        ('apartment', 'Reunión con imagen', 'Sala club en dos estancias en Nervión, con mobiliario de diseño y ambiente discreto, para hasta 12 personas.', rp('140600'), 'Ver sala'),
        ('school', 'Formación o taller', 'Hasta 20 personas en la calle Cuna desde 15 €/h, o 35 personas en el Pasaje Mallol desde 20 €/h.', rp('195500'), 'Ver sala'),
    ],
    zones_h2='Zonas con salas de reuniones en Sevilla',
    zone_cards=[
        ('account_balance', 'Centro', '8 salas, mediana 20 €/h. Encarnación, calle Cuna, Pasaje Mallol y Paseo de las Delicias: todo a pie desde Plaza Nueva.', M_LIST),
        ('location_city', 'Nervión', '6 salas, mediana 25 €/h, en la zona de oficinas de la Avenida Eduardo Dato, bien comunicada en metro.', rp('140600')),
        ('memory', 'Cartuja', '5 salas, mediana 30 €/h, junto al parque tecnológico y el Estadio Olímpico, con salas de 6 a 80 personas.', rp('795140')),
        ('park', 'Aljarafe', '7 salas, mediana 20 €/h, en Mairena del Aljarafe, Tomares y San Juan: ideal si llegáis en coche.', rp('254400')),
    ],
    other_prefix='salas-de-reuniones', other_label='Salas de reuniones',
    other=[('madrid', 'Madrid'), ('barcelona', 'Barcelona'), ('valencia', 'Valencia'), ('malaga', 'Málaga'), ('bilbao', 'Bilbao'), ('zaragoza', 'Zaragoza'), ('tarragona', 'Tarragona')],
    faq_intro='Lo que más se pregunta antes de alquilar una sala de reuniones en Sevilla.',
    faq=[
        ('¿Cuánto cuesta alquilar una sala de reuniones en Sevilla?',
         'En SpacesON hay 32 salas de reuniones en Sevilla y su área metropolitana. Hay salas desde 10 €/hora y el precio mediano es de 21,5 €/hora; '
         'nueve de cada diez cuestan 46 €/hora o menos. Las salas grandes para conferencias, como una sala SUM para 120 personas en Los Remedios, rondan los 100 €/hora. '
         'Cada espacio fija su precio, que puede indicarse sin IVA, y SpacesON no cobra comisión al cliente.'),
        ('¿En qué zonas de Sevilla hay más salas de reuniones por horas?',
         'El Centro es la zona con más oferta (8 salas, mediana 20 €/h), entre la Encarnación, la calle Cuna y el Paseo de las Delicias. '
         'Le siguen el Aljarafe (7 salas), Nervión (6) y la Cartuja (5).'),
        ('¿Puedo alquilar una sala de reuniones en Sevilla solo por una hora?',
         'Sí, la mayoría de salas se reservan desde 1 hora. Algunas piden un mínimo de 2 horas o se alquilan por media jornada; '
         'el tiempo mínimo aparece en la ficha de cada sala.'),
        ('¿Dónde alquilar una sala de reuniones barata en Sevilla?',
         'Las opciones más económicas están entre 10 y 15 €/hora: una sala para 6 personas con vistas a la Catedral en la Plaza del Cabildo (10 €/h), '
         'una sala para 12 en Montequinto (13 €/h), la Sala M de la calle Cuna para 20 personas y una sala para 30 junto a Santa Justa (15 €/h).'),
        ('¿Hay salas de reuniones grandes en Sevilla para formaciones?',
         'Sí. En el Pasaje Mallol hay una sala multiusos para 35 personas (20 €/h), en el parque empresarial Torneo una sala para 55 que se puede dividir en dos (46 €/h) '
         'y en Los Remedios una sala SUM con escenario y megafonía para 120 personas (100 €/h).'),
        ('¿Cómo se reserva una sala de reuniones en SpacesON?',
         'Abre la ficha de la sala y envía tu solicitud con la fecha, las horas y el número de personas, o rellena el formulario de esta página '
         'y te enviamos propuestas en menos de 24 horas. El espacio te confirma la disponibilidad y el precio final directamente.'),
    ],
))

# ---------------------------------------------------------------- espacios para eventos
V = [
    room('267140', 'Gran Auditorio Cartuja Center CITE', 'Cartuja · C. Leonardo da Vinci', None, 'Más de 2.000 butacas · congresos y espectáculos · desde 4 h', m2=0),
    room('456800', 'Galería completa de 600 m²', 'Los Remedios · Av. República Argentina', 243, 'Eventos de empresa, presentaciones y shootings · día 3.000 €'),
    room('408000', 'Sala SUM con escenario', 'Los Remedios · C. Esclusa', 100, 'Formato conferencia 100 personas · megafonía · día 500 €'),
    room('586700', 'Salas en la planta 18 de Torre Sevilla', 'Cartuja · Torre Sevilla', 38, 'Vistas sobre la ciudad · día 210 €', m2=0),
    room('589000', 'Espacio diáfano con muros de ladrillo', 'Centro · C. Siete Revueltas', 30, '150 m², columnas de forja y techos de madera · desde 5 h', m2=0),
    room('385400', 'Local con cocina para eventos gastronómicos', 'Aljarafe · Bollullos de la Mitación', 30, 'Cocina, cámara frigorífica y food truck · showcooking'),
    room('572800', 'Sala de 70 m² con patio y cocina', 'Centro · C. Bajeles', 50, 'Proyector y sonido · media jornada 150 € · día 200 €'),
    room('856100', 'Sala de formación para 80', 'Cartuja · C. Charles Darwin', 58, '3 proyectores y TV · día 460 €'),
    room('401500', 'Sala divisible para 55', 'Norte · Parque empresarial Torneo', 46, 'Panel divisorio: dos salas de 12 personas'),
    room('692200', 'Sala multiusos con luz natural', 'Centro · Pasaje Mallol', 20, 'Presentaciones, talleres y charlas · día 150 €'),
    room('232100', 'Sala multiusos para talleres', 'Norte · C. Traviesa', 15, 'Configurable · día 90 €'),
    room('015500', 'Sala de talleres junto al AVE', 'Santa Justa · Av. de Kansas City', 15, 'Fácil aparcamiento · a 5 min del aeropuerto en coche'),
]
V_LIST = '/espacios-horas/sevilla?tipo=espacios-para-eventos'
build(dict(
    slug='espacios-para-eventos-sevilla', keep_order=True, source='seo_espacios_eventos_sevilla', rooms=V, list=V_LIST,
    placeholder='Necesito un espacio para 50 personas un viernes por la tarde para una presentación…',
    title='Espacios para eventos en Sevilla por horas desde 15 €/h | SpacesON',
    desc='Alquila un espacio para eventos en Sevilla por horas: 26 salas para 30 a más de 2.000 personas en el Centro, Cartuja, Los Remedios y el Aljarafe, desde 15 €/h. Sin comisiones.',
    h1='Espacios para eventos en Sevilla', crumb='Espacios para eventos en Sevilla', nav_rooms='Espacios',
    list_name='Espacios para eventos por horas en Sevilla', city_alt='para eventos en Sevilla',
    hero=V[4], hero_alt='Espacio para eventos en el centro de Sevilla',
    hero_text='26 espacios para eventos en Sevilla, de 30 a más de 2.000 personas, desde 15 €/hora. Presentaciones, formaciones, showcookings o congresos: reservas por horas o por jornada y tratas directamente con el espacio.',
    chips=[('celebration', '26 espacios para 30+ personas'), ('euro', 'Desde 15 €/h · mediana 30 €/h'), ('payments', 'Sin comisiones')],
    rooms_h2='Espacios para eventos por horas en Sevilla',
    rooms_intro=f'Una selección de {len(V)} espacios reales por zona y aforo. Precio fijado por cada espacio, sin comisiones.',
    list_cta='Ver todos los espacios para eventos en Sevilla',
    prices_h2='Alquiler de espacios para eventos en Sevilla: precios y zonas', prices_intro='Datos reales de los 26 espacios para 30 personas o más publicados en SpacesON.',
    body=[
        'Organizar un <strong>evento de empresa en Sevilla</strong> (una presentación de producto, una jornada de formación, un showcooking o una conferencia) empieza por el espacio. En SpacesON alquilas <strong>espacios para eventos por horas</strong> o por jornada, sin pagar de más por un salón de hotel cuando solo lo necesitas una tarde.',
        'Hoy hay <strong>26 espacios para 30 personas o más en Sevilla</strong> y su área metropolitana publicados en SpacesON. Se alquilan desde <strong>15 €/hora</strong> y el <strong>precio mediano es de 30 €/hora</strong>. Los espacios singulares o de gran formato cuestan más: una galería de 600 m² en Los Remedios (243 €/hora) o una sala SUM con escenario para 120 personas (100 €/hora). Muchos ofrecen también tarifa de media jornada o de jornada completa.',
        f'En el <strong>Centro</strong> hay 5 espacios (mediana 50 €/hora): en la calle Siete Revueltas, un espacio diáfano de 150 m² con muros de ladrillo antiguo y columnas de forja de principios del siglo XX para 60 personas (30 €/hora); y en la calle Bajeles, una sala de 70 m² con patio y cocina para 30 personas (50 €/hora) y {link("575500", "un espacio diáfano de 400 m² con techos altos")} para eventos grandes.',
        'En la <strong>Cartuja</strong>, el <strong>Gran Auditorio de Cartuja Center CITE</strong> supera las 2.000 butacas para congresos y espectáculos; en el mismo distrito hay una sala de formación para 80 personas con 3 proyectores (58 €/hora) y salas en la planta 18 de Torre Sevilla (38 €/hora). En <strong>Los Remedios</strong>, junto al recinto ferial, están la galería de 600 m² para presentaciones y shootings y la sala SUM con escenario, megafonía y cuatro pantallas.',
        f'Para <strong>showcookings, catas o talleres de cocina</strong>, en Bollullos de la Mitación (Aljarafe) hay un local para 80 personas con cocina equipada, cámara frigorífica y food truck por 30 €/hora; en el centro tienes la sala con patio y cocina de la calle Bajeles y {link("575500", "un espacio multiusos con cocina y terraza")} para 40 personas.',
        'Antes de reservar, revisa: el <strong>aforo y el montaje</strong> (teatro, escuela, cóctel o banquete), si puedes llevar <strong>catering</strong> o hay cocina propia, el <strong>horario</strong> (tardes, noches y fines de semana), el <strong>equipo técnico</strong> (sonido, micrófonos, proyector) y el <strong>acceso y aparcamiento</strong> para tus invitados. Si no encuentras lo que buscas, cuéntanos fecha, aforo y tipo de evento y te enviamos opciones en menos de 24 horas.',
    ],
    stats=[('Espacios para 30+ personas', '26'), ('Desde', '15 €/h'), ('Precio mediano', '30 €/h'), ('Aforo', '30 a más de 2.000')],
    zones=[('Centro', 5, '50 €/h'), ('Aljarafe', 5, '30 €/h'), ('Cartuja', 3, '48 €/h'), ('Norte (Torneo)', 3, '26 €/h'), ('Nervión', 2, '46 €/h')],
    uses_h2='¿Qué espacio elegir para tu evento en Sevilla?', uses_intro='Según el tipo de evento y el número de invitados.',
    uses=[
        ('campaign', 'Presentación o conferencia', 'Sala SUM con escenario, megafonía y 4 pantallas para 100 personas en formato conferencia, en Los Remedios.', rp('408000'), 'Ver espacio'),
        ('school', 'Formación o jornada', 'Hasta 80 personas en formato escuela con 3 proyectores en la Cartuja, desde 58 €/h.', rp('856100'), 'Ver espacio'),
        ('restaurant', 'Evento gastronómico', 'Local con cocina equipada y food truck para 80 personas en el Aljarafe, desde 30 €/h.', rp('385400'), 'Ver espacio'),
        ('auto_awesome', 'Evento con encanto', 'Espacio diáfano con muros de ladrillo y columnas de forja en el centro, para 60 personas, desde 30 €/h.', rp('589000'), 'Ver espacio'),
    ],
    zones_h2='Zonas con espacios para eventos en Sevilla',
    zone_cards=[
        ('account_balance', 'Centro', '5 espacios, mediana 50 €/h: espacios diáfanos, salas con patio y cocina y salas multiusos en el casco antiguo.', V_LIST),
        ('stadium', 'Cartuja', 'El Gran Auditorio de más de 2.000 butacas, salas para 80 personas y la planta 18 de Torre Sevilla.', rp('267140'), 'Ver auditorio'),
        ('photo_camera', 'Los Remedios', 'Junto al recinto ferial: una galería de 600 m² y una sala SUM con escenario para 120 personas.', rp('456800'), 'Ver espacio'),
        ('park', 'Aljarafe y Norte', '8 espacios entre las dos zonas, desde 15 €/h: locales con cocina, salas divisibles y aparcamiento fácil.', rp('385400')),
    ],
    other_prefix='espacios-para-eventos', other_label='Espacios para eventos',
    other=[('madrid', 'Madrid'), ('barcelona', 'Barcelona'), ('valencia', 'Valencia'), ('bilbao', 'Bilbao'), ('granada', 'Granada'), ('malaga', 'Málaga')],
    faq_intro='Lo que más se pregunta antes de alquilar un espacio para eventos en Sevilla.',
    faq=[
        ('¿Cuánto cuesta alquilar un espacio para eventos en Sevilla?',
         'En SpacesON hay 26 espacios para 30 personas o más en Sevilla y su área metropolitana. Se alquilan desde 15 €/hora y el precio mediano es de 30 €/hora; '
         'los espacios singulares o de gran formato, como una galería de 600 m² o una sala con escenario para 120 personas, van de 100 a 243 €/hora. '
         'Muchos tienen tarifa de media jornada o jornada completa. SpacesON no cobra comisión al cliente.'),
        ('¿Dónde hay espacios para eventos grandes en Sevilla?',
         'El Gran Auditorio de Cartuja Center CITE supera las 2.000 butacas. Para eventos de 100 a 135 personas hay una galería de 600 m² y una sala SUM con escenario en Los Remedios, '
         'y salas en la planta 18 de Torre Sevilla, en la Cartuja.'),
        ('¿Hay espacios para eventos con cocina en Sevilla?',
         'Sí. En Bollullos de la Mitación hay un local para 80 personas con cocina equipada, cámara frigorífica y food truck (30 €/h). '
         'En el centro, en la calle Bajeles, hay una sala de 70 m² con patio y cocina para 30 personas y un espacio multiusos con cocina y terraza para 40.'),
        ('¿Qué espacios hay para eventos de empresa en el centro de Sevilla?',
         'En el centro hay 5 espacios para 30 personas o más (mediana 50 €/h): un espacio diáfano con muros de ladrillo en la calle Siete Revueltas para 60 personas, '
         'una sala multiusos con luz natural en el Pasaje Mallol para 35 y las salas de la calle Bajeles, de 70 a 400 m².'),
        ('¿Puedo alquilar un espacio para eventos en Sevilla solo unas horas?',
         'Sí, muchos espacios se reservan desde 1 hora. Los de gran formato suelen pedir un mínimo: el Gran Auditorio y la galería de 600 m² se reservan desde 4 horas '
         'y el espacio de la calle Siete Revueltas desde 5. El tiempo mínimo aparece en la ficha de cada espacio.'),
        ('¿Cómo se reserva un espacio para eventos en SpacesON?',
         'Abre la ficha del espacio y envía tu solicitud con la fecha, el horario, el número de invitados y el tipo de evento, o rellena el formulario de esta página '
         'y te enviamos propuestas en menos de 24 horas. El espacio te confirma la disponibilidad y el precio final directamente.'),
    ],
))
