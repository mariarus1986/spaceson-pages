#!/usr/bin/env python3
"""Build the rich /salas-de-reuniones-malaga and /espacios-para-eventos-malaga pages
(same layout as build-sevilla-lps.py; head assets + lead form taken from despachos-sevilla.html,
city switched to malaga).

Inventory = real rooms published in SpacesON (search-data/malaga.js of 09/12/2026 +
Bubble Live company addresses, 10/12/2026). Zones from postal codes.
- Meeting rooms: 19 rooms usable for meetings (placeholder or monthly prices excluded).
- Event spaces: 24 published rooms for 30+ people (21 with a real hourly price for the stats).
Premium badge = real subscribers only (list confirmed by the owner; empty until confirmed).
Non-subscriber company names are never printed. Re-run by hand after inventory changes.
"""
import json, html, os

SP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
tpl = open(os.path.join(SP, 'despachos-sevilla.html'), encoding='utf-8').read().split('\n')
BASE = 'https://www.spaces-on.com'
E = html.escape
PREMIUM_COMPANIES = set()

ROOMDATA = {
 "494080": {
  "path": "1746-sala-de-reuniones-malaga-1653336727479x279014851521494080",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/8885/164279136_2.jpg",
  "cap": 10,
  "m2": 16,
  "co": "Oficinas 10 Centro de Negocios, S.L."
 },
 "579650": {
  "path": "311-sala-de-reuniones-entrevistas-trabajo-en-equipo-y-formacion-malaga-1653337631939x434930570292579650",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/940/sala_1.jpg",
  "cap": 15,
  "m2": 20,
  "co": "Pilar Mapartida"
 },
 "648200": {
  "path": "1534-sala-de-reuniones-malaga-1653335899491x222907869973648200",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/7401/sala_de_reuniones_1.jpg",
  "cap": 8,
  "m2": 16,
  "co": "Grow Working SL"
 },
 "032400": {
  "path": "168-sala-2-malaga-1653336749951x993622298502032400",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/401/DESPACHO.jpg",
  "cap": 6,
  "m2": 14,
  "co": "GRUPO BAU"
 },
 "919600": {
  "path": "1806-serenidad-malaga-1653336781496x983057121400919600",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/9227/SERENIDAD_2B.jpg",
  "cap": 6,
  "m2": 8,
  "co": "Proimed Calidad S.L."
 },
 "930160": {
  "path": "335-sala-de-juntas-malaga-1653337757427x532759867285930160",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/1059/Sala_de_Juntas.JPG",
  "cap": 10,
  "m2": 18,
  "co": "TU ALQUILER SIN COMISIONES"
 },
 "250100": {
  "path": "2360-sala-de-formacion-en-marbella-centro-malaga-1653336290166x865702751578250100",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/13058/salapqee.png",
  "cap": 16,
  "m2": 30,
  "co": "LIFE CENTER REAL ESTATE S.L."
 },
 "225100": {
  "path": "1805-inspiracion-malaga-1653336781495x686542869467225100",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/9222/INSPIRACI_N_1.JPG",
  "cap": 25,
  "m2": 27,
  "co": "Proimed Calidad S.L."
 },
 "956030": {
  "path": "2022-sala-de-reuniones-torremolinos-malaga-1653340178707x448134220413956030",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/10719/OFICINAS-1115.jpg",
  "cap": 12,
  "m2": 18,
  "co": "Fincaminium Costa del Sol S.L."
 },
 "051400": {
  "path": "2438-sala-de-reuniones-malaga-1653341447894x538491071539051400",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/15497/WhatsApp_Image_2019-05-30_at_11.05.47.jpeg",
  "cap": 40,
  "m2": 27,
  "co": "Innovation iCampus"
 },
 "148450": {
  "path": "2437-conference-room-malaga-1653341447895x174447994627148450",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/13385/meeting_room.jpg",
  "cap": 45,
  "m2": 27,
  "co": "Innovation iCampus"
 },
 "073300": {
  "path": "971-sala-mar-malaga-1653336785740x734406971321073300",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/3915/Foto_salon_3_2015.jpg",
  "cap": 12,
  "m2": 24,
  "co": "Room Mate Malaga Larios"
 },
 "403800": {
  "path": "3765-espacios-la-luz-telf-952-007-026-malaga-1653416290179x595496777282403800",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/20827/3.jpg",
  "cap": 40,
  "m2": 600,
  "co": "FUNDACIÓN VÉRTICE EMPRENDE"
 },
 "077300": {
  "path": "espacios-eventos-malaga-1794215719064x686976125704077300",
  "img": "https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1794215838796x831650026999827500/25_village_evento_atardecer.jpg",
  "cap": 10000,
  "m2": 16000,
  "co": "Málaga Fórum"
 },
 "864540": {
  "path": "970-sala-luna-malaga-1653336781587x225553107003864540",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/3914/Foto_salon_2_2015.jpg",
  "cap": 65,
  "m2": 47,
  "co": "Room Mate Malaga Larios"
 },
 "704000": {
  "path": "3425-innovation-campus-malagueta-rooftop-terrace-malaga-1653376828279x442991194454704000",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/18436/rooftop_terrace_events_innovation_campus.JPG_.png",
  "cap": 150,
  "m2": 200,
  "co": "Innovation iCampus"
 },
 "556700": {
  "path": "1246-futbol-5-rooftop-edificio-malaga-malaga-1653336928382x968567267787556700",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/5772/Photo_LUXFOR_2.jpg",
  "cap": 80,
  "m2": 200,
  "co": "Futbol 5"
 },
 "080600": {
  "path": "1086-espacio-para-eventos-y-showrooms-malaga-1653335714845x664319046385080600",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/4718/IMG_9382ret.jpg",
  "cap": 60,
  "m2": 87,
  "co": "La Temporal"
 },
 "624300": {
  "path": "2025-espectacular-finca-para-eventos-malaga-1653340064717x906044920568624300",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/10747/IMG_0177.JPG",
  "cap": 120,
  "m2": 300,
  "co": "Finca Alamo de Casares"
 },
 "833200": {
  "path": "1956-sala-de-formacion-presentaciones-para-40-personas-torremolinos-malaga-1653340151695x858455521478833200",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/10256/AULA_FORMACION_ACTUAL.jpg",
  "cap": 90,
  "m2": 80,
  "co": "Fincaminium Costa del Sol S.L."
 },
 "326300": {
  "path": "1538-sala-1-o-de-comercio-malaga-1653304178693x238951686720326300",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/7421/aula-comercio-audiolis-4.jpg",
  "cap": 50,
  "m2": 96,
  "co": "Audiolís Servicios de Formación"
 },
 "050900": {
  "path": "1804-diversion-malaga-1653336781243x995498979391050900",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/9216/DIVERSION_1.jpg",
  "cap": 50,
  "m2": 42,
  "co": "Proimed Calidad S.L."
 },
 "787300": {
  "path": "1367-aula-malaga-1653339726401x544063220709787300",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/6619/IMG_5053_01.JPG",
  "cap": 54,
  "m2": 40,
  "co": "Pirandello Formación"
 },
 "162400": {
  "path": "1535-sala-de-formacion-eventos-malaga-1653335903503x135545449437162400",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/7404/sala_de_formaci_n.jpg",
  "cap": 35,
  "m2": 48,
  "co": "Grow Working SL"
 },
 "765820": {
  "path": "663-sala-de-formacion-malaga-1653341624093x245740605475765820",
  "img": "https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/2351/IMG_8353.JPG",
  "cap": 30,
  "m2": 80,
  "co": "DEPORTAE SERVICIOS DEPORTIVOS SL"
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
SAME_CITY_ALL = [('/malaga', 'Alquiler de salas en Málaga'), ('/salas-de-reuniones-malaga', 'Salas de reuniones en Málaga'),
                 ('/espacios-para-eventos-malaga', 'Espacios para eventos en Málaga'), ('/aulas-de-formacion-malaga', 'Aulas de formación en Málaga'),
                 ('/salas-de-conferencias-malaga', 'Salas de conferencias en Málaga'), ('/auditorios-malaga', 'Auditorios en Málaga'),
                 ('/despachos-malaga', 'Despachos por horas en Málaga'), ('/coworking-malaga', 'Coworking en Málaga')]


def build(cfg):
    slug, URL = cfg['slug'], f"{BASE}/{cfg['slug']}"
    ordered = (sorted(cfg['rooms'], key=lambda r: not r['premium']) if cfg.get('keep_order')
               else sorted(cfg['rooms'], key=lambda r: (not r['premium'], r['h'] or 9999)))
    same_city = [x for x in SAME_CITY_ALL if x[0] != '/' + slug]
    form = '\n'.join(tpl[106:160])
    form = (form.replace('seo_despachos_sevilla', cfg['source']).replace('value="sevilla"', 'value="malaga"')
                .replace('Necesito un despacho para 2 personas el jueves de 10 a 12h en el centro…', cfg['placeholder']))
    assert cfg['source'] in form and 'value="malaga"' in form and 'despacho' not in form.lower()
    faq = cfg['faq']
    schema = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebPage', '@id': URL + '#webpage', 'name': cfg['h1'], 'description': cfg['desc'], 'url': URL, 'inLanguage': 'es-ES'},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'Málaga', 'item': BASE + '/malaga'},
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
            <li><a href="/malaga" class="hover:text-white transition-colors">Málaga</a></li>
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
            <h3 class="font-manrope font-semibold text-on-surface mb-3">Precios en Málaga</h3>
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
        <p class="text-on-surface-variant">Otros espacios en Málaga y en otras ciudades.</p>
      </div>
      <div class="space-y-8">
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Otros espacios en Málaga</h3><nav class="flex flex-wrap gap-2" aria-label="Otros espacios en Málaga">{''.join(pill(h, t) for h, t in same_city)}</nav></div>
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
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Málaga</h4>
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
    room('073300', 'Sala Mar en la calle Larios', 'Centro histórico · C. Marqués de Larios', 36, 'Primera planta con grandes ventanales y luz natural'),
    room('579650', 'Sala de reuniones y entrevistas', 'Centro histórico · C. Marín García', 14, 'Proyector, pantalla, PC, pizarra y aire acondicionado'),
    room('032400', 'Sala de reuniones para 6', 'La Victoria · C. Victoria', 10, 'Abierto de 9:30 a 13:30 y de 17 a 20:30 · presupuestos a medida'),
    room('494080', 'Sala de reuniones con TV de 42"', 'Oeste · C. Esperanto', 14, 'Mesa de 2,20 m, sillones y wifi · ideal para presentaciones'),
    room('648200', 'Sala de reuniones en coworking', 'Oeste · Carril de la Cordobesa', 15, 'Espacio moderno para reunirte con tu equipo o tus clientes'),
    room('051400', 'Sala de reuniones luminosa', 'Oeste · C. Medellín', 30, 'Totalmente equipada · espacios amplios y luminosos'),
    room('148450', 'Conference room', 'Oeste · C. Medellín', 30, 'Luz natural, grandes ventanales, proyector y fibra'),
    room('403800', 'Salas y aulas para formación', 'Oeste · C. Hilera', 25, '10 salas de distintos tamaños, 3 de ellas aulas acreditadas'),
    room('919600', 'Sala Serenidad para 6', 'Teatinos · C. Navarro Ledesma', 10, 'Mesa de trabajo y sillas de confidente'),
    room('225100', 'Sala Inspiración', 'Teatinos · C. Navarro Ledesma', 20, 'Hasta 25 personas en teatro · sistema de audio'),
    room('930160', 'Sala de juntas', 'Norte · Alameda del Patrocinio', 16, 'Wifi, recepción de clientes · coffee break opcional'),
    room('250100', 'Sala en el centro de Marbella', 'Marbella · C. Pedraza', 20, 'Frente a la Alameda de Marbella · reuniones y formación'),
    room('956030', 'Sala de reuniones en Torremolinos', 'Torremolinos · Av. Manuel Fraga Iribarne', 30, 'Equipada técnicamente para reuniones de hasta 12 personas'),
]
M_LIST = '/espacios-horas/malaga?tipo=salas-de-reuniones'
build(dict(
    slug='salas-de-reuniones-malaga', source='seo_salas_reuniones_malaga', rooms=M, list=M_LIST,
    placeholder='Necesito una sala para 8 personas el jueves de 9 a 13h en el centro…',
    title='Salas de reuniones en Málaga por horas desde 10 €/h | SpacesON',
    desc='Alquila una sala de reuniones en Málaga por horas: 19 salas en el Centro, Teatinos, la zona oeste y la Costa del Sol, de 6 a 65 personas, desde 10 €/h (mediana 20 €/h). Sin comisiones.',
    h1='Salas de reuniones en Málaga por horas', crumb='Salas de reuniones en Málaga', nav_rooms='Salas',
    list_name='Salas de reuniones por horas en Málaga', city_alt='en Málaga',
    hero=M[0], hero_alt='Sala de reuniones por horas en la calle Larios, Málaga',
    hero_text='19 salas de reuniones en Málaga, de 6 a 65 personas, desde 10 €/hora. En el centro histórico, Teatinos, la zona oeste o la Costa del Sol: reservas las horas que necesitas y tratas directamente con el espacio.',
    chips=[('meeting_room', '19 salas en Málaga'), ('euro', 'Desde 10 €/h · mediana 20 €/h'), ('payments', 'Sin comisiones')],
    rooms_h2='Salas de reuniones por horas en Málaga',
    rooms_intro=f'Una selección de {len(M)} salas reales por zona y tamaño. Precio por hora fijado por cada espacio, sin comisiones.',
    list_cta='Ver las 19 salas de reuniones en Málaga',
    prices_h2='Alquiler de salas de reuniones en Málaga: precios y zonas', prices_intro='Datos reales de las 19 salas publicadas en SpacesON.',
    body=[
        'El <strong>alquiler de una sala de reuniones en Málaga por horas</strong> te da un espacio profesional para ver a un cliente, hacer una entrevista de trabajo o reunir a tu equipo sin pagar una oficina todo el mes. Reservas una, dos o cuatro horas, o una media jornada, y el espacio se encarga de la limpieza, la conexión y el mobiliario.',
        'Hoy hay <strong>19 salas de reuniones en Málaga</strong> y la Costa del Sol publicadas en SpacesON. Hay salas desde <strong>10 €/hora</strong>, el <strong>precio mediano es de 20 €/hora</strong> y casi todas cuestan 36 €/hora o menos. La más cara es una sala para 65 personas en la calle Larios (69 €/hora), pensada para presentaciones y formaciones. Cada espacio fija su precio y algunos lo indican sin IVA, así que confírmalo al reservar.',
        f'En el <strong>centro histórico y La Victoria</strong> hay 6 salas con un precio mediano de 15 €/hora: salas para 6 personas en la calle Victoria desde 10 €/hora, {link("579650", "una sala para 15 personas con proyector y PC en la calle Marín García")} por 14 €/hora y salas con grandes ventanales en la primera planta de un hotel de la calle Larios. Al <strong>oeste del Guadalmedina</strong> (calle Hilera, calle Medellín, calle Esperanto, Carril de la Cordobesa) está la mayor oferta: 7 salas con una mediana de 25 €/hora.',
        f'En <strong>Teatinos</strong>, en la calle Navarro Ledesma, hay 3 salas desde 10 €/hora, entre ellas {link("225100", "la sala Inspiración para 25 personas")} (20 €/hora). Y en la <strong>Costa del Sol</strong> tienes una sala para 16 personas frente a la Alameda de Marbella (20 €/hora) y una sala para 12 en Torremolinos (30 €/hora).',
        'Para <strong>reuniones pequeñas de 2 a 6 personas</strong> hay salas desde 10 €/hora en La Victoria y en Teatinos. Para <strong>equipos de 8 a 15 personas</strong>, la sala con TV de 42 pulgadas de la calle Esperanto (14 €/hora), la de la calle Marín García (14 €/hora) o la sala de coworking del Carril de la Cordobesa (15 €/hora). Y para <strong>formaciones o presentaciones de 25 a 45 personas</strong>, la sala Inspiración (20 €/hora), las salas luminosas de la calle Medellín (30 €/hora) o los espacios de la calle Hilera, con 10 salas y 3 aulas acreditadas (25 €/hora).',
        'Antes de reservar, revisa tres cosas: el <strong>número de personas</strong> y el montaje que necesitas (consejo, en U, escuela o teatro), el <strong>horario</strong> (algunos centros cierran a mediodía o cobran un suplemento fuera de horario) y si necesitas <strong>pantalla, proyector o videoconferencia</strong>. Si no encuentras lo que buscas, cuéntanos fecha, horario y asistentes y te enviamos opciones en menos de 24 horas.',
    ],
    stats=[('Salas publicadas', '19'), ('Desde', '10 €/h'), ('Precio mediano', '20 €/h'), ('Capacidad', '6 a 65 personas')],
    zones=[('Oeste del Guadalmedina', 7, '25 €/h'), ('Centro histórico y La Victoria', 6, '15 €/h'), ('Teatinos', 3, '10 €/h'), ('Costa del Sol', 2, '25 €/h'), ('Norte', 1, '16 €/h')],
    uses_h2='¿Qué sala de reuniones elegir en Málaga?', uses_intro='Según cuántos sois y para qué la necesitas.',
    uses=[
        ('handshake', 'Reunión con un cliente', 'Sala con grandes ventanales y luz natural en la primera planta de un hotel de la calle Larios, para hasta 12 personas.', rp('073300'), 'Ver sala'),
        ('groups', 'Reunión de equipo', 'Hasta 10 personas con TV de 42" para presentar, mesa de 2,20 m y sillones, por 14 €/h.', rp('494080'), 'Ver sala'),
        ('person_search', 'Entrevistas de trabajo', 'Sala acogedora en el centro con proyector, PC y pizarra para hasta 15 personas, por 14 €/h.', rp('579650'), 'Ver sala'),
        ('school', 'Formación o presentación', 'Hasta 45 personas con luz natural, proyector y fibra en la calle Medellín, desde 30 €/h.', rp('148450'), 'Ver sala'),
    ],
    zones_h2='Zonas con salas de reuniones en Málaga',
    zone_cards=[
        ('account_balance', 'Centro histórico', '6 salas, mediana 15 €/h, entre la calle Larios, la calle Marín García y la calle Victoria.', rp('073300')),
        ('location_city', 'Oeste del Guadalmedina', '7 salas, mediana 25 €/h: calle Hilera, calle Medellín, calle Esperanto y Carril de la Cordobesa.', M_LIST),
        ('school', 'Teatinos', '3 salas en la calle Navarro Ledesma, desde 10 €/h, de 6 a 25 personas.', rp('225100')),
        ('beach_access', 'Costa del Sol', 'Una sala para 16 personas en el centro de Marbella y otra para 12 en Torremolinos.', rp('250100')),
    ],
    other_prefix='salas-de-reuniones', other_label='Salas de reuniones',
    other=[('madrid', 'Madrid'), ('barcelona', 'Barcelona'), ('sevilla', 'Sevilla'), ('valencia', 'Valencia'), ('granada', 'Granada'), ('bilbao', 'Bilbao'), ('zaragoza', 'Zaragoza')],
    faq_intro='Lo que más se pregunta antes de alquilar una sala de reuniones en Málaga.',
    faq=[
        ('¿Cuánto cuesta alquilar una sala de reuniones en Málaga?',
         'En SpacesON hay 19 salas de reuniones en Málaga y la Costa del Sol. Hay salas desde 10 €/hora y el precio mediano es de 20 €/hora; '
         'casi todas cuestan 36 €/hora o menos. Las salas grandes para presentaciones, como una sala para 65 personas en la calle Larios, rondan los 69 €/hora. '
         'Cada espacio fija su precio, que puede indicarse sin IVA, y SpacesON no cobra comisión al cliente.'),
        ('¿En qué zonas de Málaga hay más salas de reuniones por horas?',
         'Al oeste del Guadalmedina (calle Hilera, calle Medellín, calle Esperanto) hay 7 salas con una mediana de 25 €/h. '
         'Le siguen el centro histórico y La Victoria (6 salas, mediana 15 €/h), Teatinos (3) y la Costa del Sol, con salas en Marbella y Torremolinos.'),
        ('¿Puedo alquilar una sala de reuniones en Málaga solo por una hora?',
         'Sí, la mayoría de salas se reservan desde 1 hora. Algunas piden un mínimo o se alquilan por media jornada, y algunos centros cierran a mediodía; '
         'el tiempo mínimo y el horario aparecen en la ficha de cada sala.'),
        ('¿Dónde alquilar una sala de reuniones barata en Málaga?',
         'Las opciones más económicas están entre 10 y 15 €/hora: salas para 6 personas en la calle Victoria y en la calle Navarro Ledesma (10 €/h), '
         'una sala para 15 personas con proyector en la calle Marín García y una sala con TV de 42" en la calle Esperanto (14 €/h).'),
        ('¿Hay salas de reuniones grandes en Málaga para formaciones?',
         'Sí. En la calle Medellín hay salas para 40 y 45 personas con luz natural y proyector (30 €/h), en la calle Hilera un centro con 10 salas y 3 aulas acreditadas (25 €/h) '
         'y en la calle Larios una sala para 65 personas con grandes ventanales (69 €/h).'),
        ('¿Cómo se reserva una sala de reuniones en SpacesON?',
         'Abre la ficha de la sala y envía tu solicitud con la fecha, las horas y el número de personas, o rellena el formulario de esta página '
         'y te enviamos propuestas en menos de 24 horas. El espacio te confirma la disponibilidad y el precio final directamente.'),
    ],
))

# ---------------------------------------------------------------- espacios para eventos
V = [
    room('077300', 'Recinto de eventos de 16.000 m²', 'Churriana · a 5 min del aeropuerto', None, 'Hasta 10.000 personas de pie o 4.000 sentadas · escenario y carpa'),
    room('864540', 'Sala Luna en la calle Larios', 'Centro histórico · C. Marqués de Larios', 69, 'Grandes ventanales · paneles movibles para dividir la sala'),
    room('704000', 'Terraza rooftop de 200 m²', 'Oeste · C. Medellín', 50, 'Al aire libre · cenas de empresa y eventos de Navidad'),
    room('556700', 'Rooftop con 5 pantallas gigantes', 'Oeste · C. Bodegueros', 25, 'Retroproyector, sofás Chesterfield, mesas y 40 sillas'),
    room('080600', 'Espacio para eventos y showrooms', 'Centro histórico · C. Bolsa', 35, 'Pop up stores, presentaciones literarias y eventos sociales'),
    room('624300', 'Finca para eventos', 'Costa del Sol · Casares', 50, 'Entre las montañas de Casares, cerca de Estepona · seminarios y celebraciones'),
    room('326300', 'Sala diáfana de 96 m²', 'Oeste · C. Mendívil', 30, 'Espacio diáfano de grandes dimensiones · formación y eventos'),
    room('050900', 'Sala Diversión', 'Teatinos · C. Navarro Ledesma', 30, '40 personas en teatro · pizarra de 4,5 m, proyector y audio', cap=40),
    room('787300', 'Aula con streaming', 'Teatinos · C. Pirandello', 30, 'Pizarra digital, micrófonos y cámara para emitir en directo'),
    room('833200', 'Sala de presentaciones en Torremolinos', 'Costa del Sol · Torremolinos', 30, 'Pizarras, papelógrafos y proyectores', cap=40),
    room('162400', 'Sala de formación y eventos', 'Oeste · Carril de la Cordobesa', 30, 'Para grandes equipos, formaciones y eventos'),
    room('765820', 'Sala de formación con aparcamiento', 'Este · Av. Hernán Núñez de Toledo', 15, 'Pizarra y flipchart · fácil aparcamiento y bus cerca'),
]
V_LIST = '/espacios-horas/malaga?tipo=espacios-para-eventos'
build(dict(
    slug='espacios-para-eventos-malaga', keep_order=True, source='seo_espacios_eventos_malaga', rooms=V, list=V_LIST,
    placeholder='Necesito un espacio para 50 personas un viernes por la tarde para una presentación…',
    title='Espacios para eventos en Málaga por horas desde 15 €/h | SpacesON',
    desc='Alquila un espacio para eventos en Málaga por horas: 24 espacios para 30 a 10.000 personas en el Centro, la zona oeste, Teatinos y la Costa del Sol, desde 15 €/h. Sin comisiones.',
    h1='Espacios para eventos en Málaga', crumb='Espacios para eventos en Málaga', nav_rooms='Espacios',
    list_name='Espacios para eventos por horas en Málaga', city_alt='para eventos en Málaga',
    hero=V[0], hero_alt='Recinto para eventos en Málaga al atardecer',
    hero_text='24 espacios para eventos en Málaga, de 30 a 10.000 personas, desde 15 €/hora. Presentaciones, formaciones, cenas de empresa o festivales: reservas por horas o por jornada y tratas directamente con el espacio.',
    chips=[('celebration', '24 espacios para 30+ personas'), ('euro', 'Desde 15 €/h · mediana 30 €/h'), ('payments', 'Sin comisiones')],
    rooms_h2='Espacios para eventos por horas en Málaga',
    rooms_intro=f'Una selección de {len(V)} espacios reales por zona y aforo. Precio fijado por cada espacio, sin comisiones.',
    list_cta='Ver todos los espacios para eventos en Málaga',
    prices_h2='Alquiler de espacios para eventos en Málaga: precios y zonas', prices_intro='Datos reales de los 24 espacios para 30 personas o más publicados en SpacesON.',
    body=[
        'Organizar un <strong>evento de empresa en Málaga</strong> (una presentación de producto, una jornada de formación, una cena de Navidad o un congreso) empieza por el espacio. En SpacesON alquilas <strong>espacios para eventos por horas</strong> o por jornada, sin pagar de más por un salón de hotel cuando solo lo necesitas una tarde.',
        'Hoy hay <strong>24 espacios para 30 personas o más en Málaga</strong> y la Costa del Sol publicados en SpacesON. Se alquilan desde <strong>15 €/hora</strong> y el <strong>precio mediano es de 30 €/hora</strong>. Los espacios singulares cuestan más: la sala Luna de la calle Larios, para 65 personas (69 €/hora), o una terraza rooftop de 200 m² para 150 personas (50 €/hora). Muchos ofrecen también tarifa de media jornada o de jornada completa.',
        f'Para <strong>eventos grandes</strong>, en Churriana, a 5 minutos del aeropuerto, hay {link("077300", "un recinto de 16.000 m² para hasta 10.000 personas")} de pie o 4.000 sentadas, con escenario principal y una gran carpa. En el <strong>centro histórico</strong>, en la primera planta de un hotel de la calle Larios, hay salas con grandes ventanales separadas por paneles movibles, y en la calle Bolsa un espacio efímero para pop up stores, showrooms y presentaciones (35 €/hora).',
        f'Al <strong>oeste del Guadalmedina</strong> está la mayor oferta: 12 espacios con una mediana de 30 €/hora. Destacan {link("704000", "una terraza rooftop de 200 m² en la calle Medellín")}, ideal para cenas de empresa al aire libre, un rooftop con 5 pantallas gigantes y sofás Chesterfield para 80 personas en la calle Bodegueros (25 €/hora) y una sala diáfana de 96 m² para 50 personas en la calle Mendívil (30 €/hora).',
        'Para <strong>formaciones y jornadas</strong>, en <strong>Teatinos</strong> hay aulas para 50 personas con pizarra digital, micrófonos y cámara para emitir en directo, y la sala Diversión para 40 personas en teatro con proyector y audio (30 €/hora). En la <strong>Costa del Sol</strong> tienes una sala de presentaciones para 40 personas en Torremolinos (30 €/hora) y una finca para 120 personas entre las montañas de Casares, cerca de Estepona (50 €/hora).',
        'Antes de reservar, revisa: el <strong>aforo y el montaje</strong> (teatro, escuela, cóctel o banquete), si puedes llevar <strong>catering</strong>, el <strong>horario</strong> (tardes, noches y fines de semana), el <strong>equipo técnico</strong> (sonido, micrófonos, proyector) y el <strong>acceso y aparcamiento</strong> para tus invitados. Si no encuentras lo que buscas, cuéntanos fecha, aforo y tipo de evento y te enviamos opciones en menos de 24 horas.',
    ],
    stats=[('Espacios para 30+ personas', '24'), ('Desde', '15 €/h'), ('Precio mediano', '30 €/h'), ('Aforo', '30 a 10.000')],
    zones=[('Oeste del Guadalmedina', 12, '30 €/h'), ('Centro histórico', 3, '52 €/h'), ('Teatinos', 3, '30 €/h'), ('Costa del Sol', 2, '40 €/h'), ('Norte y Este', 3, '40 €/h')],
    uses_h2='¿Qué espacio elegir para tu evento en Málaga?', uses_intro='Según el tipo de evento y el número de invitados.',
    uses=[
        ('stadium', 'Congreso o festival', 'Recinto de 16.000 m² junto al aeropuerto para hasta 10.000 personas, con escenario principal y carpa.', rp('077300'), 'Ver recinto'),
        ('celebration', 'Cena de empresa', 'Terraza rooftop de 200 m² para 150 personas al aire libre, desde 50 €/h.', rp('704000'), 'Ver espacio'),
        ('campaign', 'Presentación o showroom', 'Espacio efímero en la calle Bolsa para presentaciones, pop up stores y showrooms, desde 35 €/h.', rp('080600'), 'Ver espacio'),
        ('school', 'Formación o jornada', 'Aula para 54 personas con pizarra digital y cámara para emitir en directo en Teatinos, desde 30 €/h.', rp('787300'), 'Ver espacio'),
    ],
    zones_h2='Zonas con espacios para eventos en Málaga',
    zone_cards=[
        ('account_balance', 'Centro histórico', '3 espacios, mediana 52 €/h: salas con grandes ventanales en la calle Larios y un espacio para showrooms en la calle Bolsa.', rp('864540')),
        ('location_city', 'Oeste del Guadalmedina', '12 espacios, mediana 30 €/h: rooftops, salas diáfanas y aulas para 30 a 150 personas.', V_LIST),
        ('flight', 'Churriana', 'El recinto de 16.000 m² a 5 minutos del aeropuerto, para hasta 10.000 personas.', rp('077300'), 'Ver recinto'),
        ('beach_access', 'Costa del Sol', 'Una finca para 120 personas en Casares y una sala de presentaciones en Torremolinos.', rp('624300')),
    ],
    other_prefix='espacios-para-eventos', other_label='Espacios para eventos',
    other=[('madrid', 'Madrid'), ('barcelona', 'Barcelona'), ('sevilla', 'Sevilla'), ('valencia', 'Valencia'), ('granada', 'Granada'), ('bilbao', 'Bilbao')],
    faq_intro='Lo que más se pregunta antes de alquilar un espacio para eventos en Málaga.',
    faq=[
        ('¿Cuánto cuesta alquilar un espacio para eventos en Málaga?',
         'En SpacesON hay 24 espacios para 30 personas o más en Málaga y la Costa del Sol. Se alquilan desde 15 €/hora y el precio mediano es de 30 €/hora; '
         'los espacios singulares, como una terraza rooftop de 200 m² o una sala para 65 personas en la calle Larios, van de 50 a 69 €/hora. '
         'Muchos tienen tarifa de media jornada o jornada completa. SpacesON no cobra comisión al cliente.'),
        ('¿Dónde hay espacios para eventos grandes en Málaga?',
         'En Churriana, a 5 minutos del aeropuerto, hay un recinto de 16.000 m² para hasta 10.000 personas de pie o 4.000 sentadas. Para eventos de 65 a 150 personas '
         'hay una terraza rooftop de 200 m² en la calle Medellín, salas con paneles movibles en la calle Larios y una finca para 120 personas en Casares.'),
        ('¿Dónde celebrar una cena de empresa en Málaga?',
         'Para cenas y fiestas de empresa hay una terraza rooftop de 200 m² para 150 personas en la calle Medellín (50 €/h) y un rooftop con 5 pantallas gigantes '
         'y sofás Chesterfield para 80 personas en la calle Bodegueros (25 €/h). Pregunta a cada espacio por el catering.'),
        ('¿Qué espacios hay para eventos de empresa en el centro de Málaga?',
         'En el centro histórico hay salas con grandes ventanales en la primera planta de un hotel de la calle Larios, para hasta 65 personas, '
         'y un espacio efímero en la calle Bolsa para presentaciones, showrooms y pop up stores para 60 personas (35 €/h).'),
        ('¿Puedo alquilar un espacio para eventos en Málaga solo unas horas?',
         'Sí, la mayoría de espacios se reservan por horas. Los de gran formato pueden pedir un mínimo o trabajar con presupuesto a medida; '
         'el tiempo mínimo aparece en la ficha de cada espacio.'),
        ('¿Cómo se reserva un espacio para eventos en SpacesON?',
         'Abre la ficha del espacio y envía tu solicitud con la fecha, el horario, el número de invitados y el tipo de evento, o rellena el formulario de esta página '
         'y te enviamos propuestas en menos de 24 horas. El espacio te confirma la disponibilidad y el precio final directamente.'),
    ],
))
