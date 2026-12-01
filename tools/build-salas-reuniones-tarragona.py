#!/usr/bin/env python3
"""Build the rich /salas-de-reuniones-tarragona page from the despachos-sevilla template.
Inventory = real rooms published in SpacesON (Bubble Live, 30/11/2026).
Ordering: rooms with premium=True first (real subscribers only, list given by the owner), then by price/h.
No Tarragona room is premium as of 01/12/2026 (Bettatur removed by the owner)."""
import json, html, sys, os

SP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
tpl = open(os.path.join(SP, 'despachos-sevilla.html'), encoding='utf-8').read().split('\n')
BASE = 'https://www.spaces-on.com'
URL = BASE + '/salas-de-reuniones-tarragona'
E = html.escape

# ---------------------------------------------------------------- inventory
S3 = 'https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/'
TGN = [
    dict(name='Sala de reuniones en centro de negocios', path='1574-sala-de-reuniones-tarragona-1653304179123x711170935918174600',
         img=S3 + '7696/sala_reunions_entresol.jpg', zone='Centro · junto al Ayuntamiento', cap=10, m2=24, h=12,
         extra='Mín. 2 h · media jornada 60 € · día 95 €'),
    dict(name='Sala Atrium', path='850-sala-atrium-tarragona-1653339699757x238501371118045920',
         img=S3 + '3089/AULA.jpg', zone='Rambla Nova', cap=45, m2=35, h=10,
         extra='30 en teatro · mín. 6 h · día 100 €'),
    dict(name='Sala reuniones 4 personas', path='2818-sala-reuniones-4-personas-tarragona-1653375761583x559250536969165800',
         img=S3 + '15636/foto_7_-_sala_reunions.jpg', zone='Av. de Roma · coworking', cap=4, m2=7, h=10,
         extra='Desde 1 h · media jornada 40 €'),
    dict(name='Sala de reuniones / formación', path='2725-sala-de-reuniones-formacion-tarragona-1653340162537x346672417609912960',
         img=None, zone='Av. dels Països Catalans', cap=20, m2=18, h=20,
         extra='Proyector · mín. 4 h · día 70 €'),
    dict(name='Sala de Reuniones Tarragona Platja', path='sala-de-reuniones-tarragona-platja-otra',
         img=None, zone='Coworking · zona norte', cap=6, m2=None, h=20,
         extra='TV para videollamadas · media jornada 45 €'),
]
REUS = [
    dict(name='Sala de reuniones polivalente', path='1287-sala-de-reuniones-polivalente-reus-1653336781339x810815425318517100',
         img=S3 + '6030/sala_Proyecciones.jpg', zone='Reus · Av. de la Salle', cap=50, m2=70, h=24,
         extra='Proyector y pantalla · día 115 €'),
    dict(name='Aula Activa', path='557-aula-activa-reus-1653339010513x880131864815748100',
         img=S3 + '1823/recepcion.JPG', zone='Reus · Passeig de Misericòrdia', cap=40, m2=50, h=None,
         extra='Media jornada 90 € · día 150 €'),
    dict(name='Despacho', path='1778-despacho-reus-1653336750047x487187586243605700',
         img=None, zone='Reus · Av. de la Salle', cap=3, m2=25, h=12,
         extra='Desde 1 h · para 1-3 personas'),
]
N = len(TGN)
prices = sorted(r['h'] for r in TGN)
PMIN, PMAX, PMED = prices[0], prices[-1], prices[len(prices) // 2]

TITLE = f'Salas de reuniones en Tarragona por horas desde {PMIN} €/h | SpacesON'
DESC = (f'Alquila una sala de reuniones en Tarragona desde {PMIN} €/h: {N} salas en el centro, Rambla Nova '
        f'y Av. de Roma, de 4 a 45 personas, por horas o media jornada. Sin comisiones.')
H1 = 'Salas de reuniones en Tarragona por horas'


def card(r):
    href = '/espacio-horas/' + r['path']
    img = (f'<a href="{href}" class="block aspect-[4/3] bg-surface-container overflow-hidden"><img src="{r["img"]}" '
           f'alt="{E(r["name"])} en Tarragona" loading="lazy" class="w-full h-full object-cover" '
           f'onerror="this.parentNode.style.display=\'none\'"></a>') if r['img'] else (
           f'<a href="{href}" class="flex aspect-[4/3] bg-surface-container items-center justify-center" aria-hidden="true" tabindex="-1">'
           f'<span class="material-symbols-outlined text-primary" style="font-size:48px;">meeting_room</span></a>')
    meta = f'{r["zone"]} · hasta {r["cap"]} personas' + (f' · {r["m2"]} m²' if r['m2'] else '')
    price = f'{r["h"]} €/h' if r['h'] else 'Consultar precio por hora'
    return f'''<article class="bg-white rounded-xl border border-outline-variant shadow-sm hover:shadow-md transition-shadow overflow-hidden flex flex-col">
            {img}
            <div class="p-5 flex flex-col flex-1">
              <h3 class="font-manrope font-semibold text-on-surface mb-1"><a href="{href}" class="hover:text-primary">{E(r["name"])}</a></h3>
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


LIST = '/espacios-horas/tarragona?tipo=salas-de-reuniones'

FAQ = [
    ('¿Cuánto cuesta alquilar una sala de reuniones en Tarragona?',
     f'En SpacesON las salas de reuniones de Tarragona cuestan entre {PMIN} y {PMAX} €/hora, con un precio mediano de {PMED} €/hora. '
     'La media jornada va de 40 a 60 € y la jornada completa de 60 a 100 €, según la capacidad. Cada espacio fija su precio y puede indicarlo sin IVA; '
     'SpacesON no cobra comisión al cliente.'),
    ('¿Hay salas de reuniones cerca del centro histórico de Tarragona?',
     'Sí. La sala del centro de negocios de la Via de l\'Imperi Romà está junto al Ayuntamiento, a pocos minutos a pie de la Part Alta y de la Rambla Nova, '
     'y la Sala Atrium está en la propia Rambla Nova. A unos minutos andando, en la Avinguda de Roma, hay una sala pequeña para 4 personas dentro de un coworking.'),
    ('¿Puedo alquilar una sala de reuniones en Tarragona solo por una o dos horas?',
     'Sí, pero revisa el mínimo de cada sala. La sala de 4 personas de la Avinguda de Roma se reserva desde 1 hora, la del centro de negocios desde 2 horas, '
     'la sala de formación de la Avinguda dels Països Catalans desde 4 horas y la Sala Atrium desde 6 horas, porque está pensada para jornadas y eventos.'),
    ('¿Qué salas de reuniones en Tarragona están equipadas para presentaciones o videollamadas?',
     'La sala de la Avinguda dels Països Catalans tiene proyector, climatización y luz natural, y la sala de Tarragona Platja tiene TV con wifi para videoconferencias y presentaciones. '
     'Todas incluyen mesa y sillas; el equipamiento concreto de cada sala aparece en su ficha.'),
    ('¿Dónde reunir a un grupo grande en Tarragona?',
     'Para 20 a 45 personas, la Sala Atrium de la Rambla Nova admite hasta 30 personas en formato teatro o 18 en mesa de consejo. '
     'Si podéis desplazaros a Reus, a unos 14 km, hay salas para 40 y 50 personas con proyector.'),
    ('¿Cómo se reserva una sala de reuniones en SpacesON?',
     'Abre la ficha de la sala y envía tu solicitud con la fecha, las horas y el número de personas, o rellena el formulario de esta página si quieres que te propongamos opciones. '
     'El espacio te confirma la disponibilidad y el precio final directamente.'),
]

schema = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebPage', '@id': URL + '#webpage', 'name': H1, 'description': DESC, 'url': URL, 'inLanguage': 'es-ES'},
    {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': BASE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Tarragona', 'item': BASE + '/tarragona'},
        {'@type': 'ListItem', 'position': 3, 'name': 'Salas de reuniones en Tarragona', 'item': URL}]},
    {'@type': 'ItemList', 'name': 'Salas de reuniones por horas en Tarragona', 'numberOfItems': N,
     'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + '/espacio-horas/' + r['path'], 'name': r['name']}
                         for i, r in enumerate(sorted(TGN, key=lambda r: (not r.get('premium'), r['h'])))]},
    {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
]}

head_assets = '\n'.join(tpl[16:60])  # icon, fonts, tailwind config, style (lines 17-60)
form = '\n'.join(tpl[105:160])       # lead form + submit script (lines 106-160)
form = (form.replace('seo_despachos_sevilla', 'seo_salas_reuniones_tarragona')
            .replace('value="sevilla"', 'value="tarragona"')
            .replace('Necesito un despacho para 2 personas el jueves de 10 a 12h en el centro…',
                     'Necesito una sala para 8 personas el martes de 9 a 13h cerca de la Rambla Nova…'))
assert 'seo_salas_reuniones_tarragona' in form and 'value="tarragona"' in form and 'Sevilla' not in form

chip = lambda icon, t: (f'<div class="flex items-center gap-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full border border-white/20 text-sm font-semibold">'
                        f'<span class="material-symbols-outlined text-blue-200" style="font-size:18px;">{icon}</span>{t}</div>')
pill = lambda href, t: f'<a href="{href}" class="bg-surface-container-low border border-outline-variant text-sm text-on-surface-variant px-4 py-2 rounded-full hover:border-primary hover:text-primary transition-colors">{t}</a>'
link = lambda href, t: f'<a href="{href}" class="text-primary font-semibold hover:underline">{t}</a>'

OTHER_CITIES = [('barcelona', 'Barcelona'), ('valencia', 'Valencia'), ('zaragoza', 'Zaragoza'), ('madrid', 'Madrid'),
                ('castellon-de-la-plana', 'Castellón de la Plana'), ('palma', 'Palma'), ('sevilla', 'Sevilla'), ('bilbao', 'Bilbao')]

page = f'''<!DOCTYPE html>
<html lang="es">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{E(TITLE)}</title>
  <meta name="description" content="{E(DESC)}">
  <link rel="canonical" href="{URL}">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_ES">
  <meta property="og:title" content="{E(TITLE)}">
  <meta property="og:description" content="{E(DESC)}">
  <meta property="og:url" content="{URL}">
  <meta property="og:image" content="{TGN[1]['img']}">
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
      <a href="#salas" class="hover:text-primary transition-colors">Salas</a>
      <a href="#precios" class="hover:text-primary transition-colors">Precios</a>
      <a href="#zonas" class="hover:text-primary transition-colors">Zonas</a>
      <a href="#faq" class="hover:text-primary transition-colors">FAQ</a>
    </nav>
    <a href="#lead-form" class="hidden md:inline-flex bg-primary text-on-primary text-sm font-bold px-5 py-2.5 rounded-lg hover:bg-primary-container transition-colors">
      Solicitar propuestas
    </a>
  </div>
</header>
<main class="pt-20">
<section class="relative min-h-[760px] flex items-center overflow-hidden" aria-label="{H1}">
    <div class="absolute inset-0 z-0">
      <img src="{TGN[1]['img']}" alt="Sala de reuniones por horas en Tarragona" class="w-full h-full object-cover" fetchpriority="high">
      <div class="absolute inset-0 bg-gradient-to-r from-[#001c40]/95 via-[#003f87]/85 to-[#003f87]/60"></div>
    </div>
    <div class="max-w-container mx-auto px-6 lg:px-8 relative z-10 w-full py-20 grid lg:grid-cols-2 gap-12 items-center">
      <div class="text-white space-y-5">
        <nav aria-label="Breadcrumb">
          <ol class="flex items-center gap-1.5 text-blue-200 text-sm flex-wrap">
            <li><a href="https://www.spaces-on.com/" class="hover:text-white transition-colors">Inicio</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li><a href="/tarragona" class="hover:text-white transition-colors">Tarragona</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li class="text-white font-semibold" aria-current="page">Salas de reuniones en Tarragona</li>
          </ol>
        </nav>
        <p class="text-sm font-semibold uppercase tracking-widest text-blue-300">Alquiler por horas · Sin comisiones</p>
        <h1 class="font-manrope text-4xl lg:text-5xl font-bold leading-tight tracking-tight max-w-xl">{H1}</h1>
        <p class="text-lg text-blue-100 max-w-lg leading-relaxed">{N} salas de reuniones en el centro de Tarragona, de 4 a 45 personas, desde {PMIN} €/hora. Para una reunión con un cliente, una formación o una jornada de equipo: pagas solo las horas que usas.</p>
        <div class="flex flex-wrap gap-3 pt-2">
          {chip('meeting_room', f'{N} salas en Tarragona')}
          {chip('euro', f'Desde {PMIN} €/h · mediana {PMED} €/h')}
          {chip('groups', 'De 4 a 45 personas')}
        </div>
      </div>
      <!-- Bubble Lead Form -->
{form.split('<!-- Bubble Lead Form -->', 1)[1] if '<!-- Bubble Lead Form -->' in form else form}

<section id="salas" class="py-20 bg-white">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Salas de reuniones disponibles en Tarragona</h2>
        <p class="text-lg text-on-surface-variant">Precio por hora fijado por cada espacio. Contactas directamente con el centro, sin comisiones.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{''.join(card(r) for r in sorted(TGN, key=lambda r: (not r.get('premium'), r['h'])))}</div>
      <div class="mt-10 text-center"><a href="{LIST}" class="inline-flex items-center gap-2 bg-primary text-on-primary font-bold px-6 py-3 rounded-lg hover:bg-primary-container transition-colors">Ver todas las salas de reuniones en Tarragona <span aria-hidden="true">→</span></a></div>
    </div>
  </section>
<section id="precios" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Alquiler de salas de reuniones en Tarragona: lo que tienes que saber</h2>
        <p class="text-lg text-on-surface-variant">Precios reales, ubicaciones y qué sala elegir según el tipo de reunión.</p>
      </div>
      <div class="grid lg:grid-cols-[1fr_300px] gap-12">
        <div class="space-y-5 text-base text-on-surface leading-relaxed">
          <p>El <strong>alquiler de una sala de reuniones en Tarragona por horas</strong> es la forma más sencilla de tener un espacio profesional sin pagar una oficina todo el mes. Reservas las horas que necesitas para ver a un cliente, entrevistar a un candidato o reunir a tu equipo, y te despreocupas de la limpieza, la conexión y el mobiliario.</p>
          <p>Hoy hay <strong>{N} salas de reuniones en Tarragona</strong> publicadas en SpacesON. El precio va de <strong>{PMIN} a {PMAX} €/hora</strong> y la mitad cuesta {PMED} €/hora o menos. Si la necesitas toda la mañana o toda la tarde, la <strong>media jornada sale entre 40 y 60 €</strong>, y la jornada completa entre 60 y 100 €. Son precios fijados por cada espacio; algunos los indican sin IVA, así que conviene confirmarlo al reservar.</p>
          <p>Para <strong>reuniones pequeñas de 2 a 6 personas</strong> hay dos opciones dentro de coworkings: una sala para 4 personas con mesa redonda y pizarra en la Avinguda de Roma, que se reserva desde una sola hora a {TGN[2]['h']} €/h, y la sala de Tarragona Platja para 6 personas, con TV para videollamadas, agua y café, a {TGN[4]['h']} €/h.</p>
          <p>Si buscas una <strong>sala de reuniones cerca del centro histórico de Tarragona</strong>, una buena opción es la del centro de negocios de la Via de l'Imperi Romà: una sala luminosa para 10 personas, en un edificio emblemático junto al Ayuntamiento y a un paso de la Rambla Nova, con recepción y sala de espera. Está a unos 10 minutos de la estación de tren y de autobuses y tiene el Parking Saavedra delante del edificio. Cuesta {TGN[0]['h']} €/hora con un mínimo de 2 horas.</p>
          <p>Para <strong>formaciones y grupos medianos</strong>, la sala de la Avinguda dels Països Catalans admite hasta 20 personas (15 en mesa de consejo) e incluye proyector, climatización y mucha luz natural. Y para <strong>jornadas, presentaciones o eventos de empresa</strong>, la Sala Atrium, en la Rambla Nova, recibe hasta 30 personas en formato teatro; el equipo del espacio te asesora para organizar la reunión, la convención o la celebración. Se alquila a partir de 6 horas.</p>
          <p>Antes de reservar, revisa tres cosas: el <strong>número de personas</strong> y la disposición que necesitas (consejo, en U o teatro), el <strong>tiempo mínimo</strong> de reserva, que va de 1 a 6 horas según la sala, y si necesitas <strong>proyector o pantalla</strong> para presentar. Si no encuentras lo que buscas, cuéntanos la fecha y el número de asistentes y te enviamos opciones en menos de 24 horas.</p>
        </div>
        <aside class="space-y-5">
          <div class="bg-white border border-outline-variant rounded-xl p-5 shadow-sm">
            <h3 class="font-manrope font-semibold text-on-surface mb-3">Precios de salas de reuniones en Tarragona</h3>
            <ul class="space-y-2 text-sm text-on-surface-variant">
              <li class="flex justify-between"><span>Más económica</span><strong class="text-on-surface">{PMIN} €/h</strong></li>
              <li class="flex justify-between"><span>Precio mediano</span><strong class="text-on-surface">{PMED} €/h</strong></li>
              <li class="flex justify-between"><span>Más cara</span><strong class="text-on-surface">{PMAX} €/h</strong></li>
              <li class="flex justify-between"><span>Media jornada</span><strong class="text-on-surface">40 a 60 €</strong></li>
              <li class="flex justify-between"><span>Capacidad</span><strong class="text-on-surface">4 a 45 personas</strong></li>
            </ul>
            <p class="text-xs text-slate-500 mt-3">Datos de las salas publicadas en SpacesON, diciembre de 2026.</p>
          </div>
          <div class="bg-white border border-outline-variant rounded-xl p-5 shadow-sm">
            <h3 class="font-manrope font-semibold text-on-surface mb-3">Lo más buscado</h3>
            <ul class="space-y-2 text-sm">
              <li><a href="{LIST}" class="text-primary hover:underline font-medium">Alquiler sala de reuniones Tarragona</a></li>
              <li><a href="/espacio-horas/{TGN[0]['path']}" class="text-primary hover:underline font-medium">Sala de reuniones en el centro de Tarragona</a></li>
              <li><a href="/espacio-horas/{TGN[2]['path']}" class="text-primary hover:underline font-medium">Sala de reuniones para 4 personas</a></li>
              <li><a href="/espacio-horas/{TGN[1]['path']}" class="text-primary hover:underline font-medium">Sala para eventos en la Rambla Nova</a></li>
              <li><a href="/espacios-horas/tarragona?tipo=aulas-de-formacion" class="text-primary hover:underline font-medium">Aulas de formación en Tarragona</a></li>
            </ul>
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
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">¿Qué sala de reuniones elegir en Tarragona?</h2>
        <p class="text-lg text-on-surface-variant">Según cuántos sois y para qué la necesitas.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {info_card('handshake', 'Reunión con un cliente', 'De 2 a 4 personas, 1 o 2 horas: la sala de la Avinguda de Roma desde 10 €/h, reservable por una sola hora.', '/espacio-horas/' + TGN[2]['path'], 'Ver sala')}
        {info_card('groups', 'Reunión de equipo', 'Hasta 10 personas en una sala luminosa con recepción, junto al Ayuntamiento, a 12 €/h.', '/espacio-horas/' + TGN[0]['path'], 'Ver sala')}
        {info_card('school', 'Formación o taller', 'Hasta 20 personas con proyector y luz natural en la Avinguda dels Països Catalans, a 20 €/h.', '/espacio-horas/' + TGN[3]['path'], 'Ver sala')}
        {info_card('celebration', 'Jornada o evento de empresa', 'Hasta 30 personas en teatro en la Sala Atrium de la Rambla Nova, por jornada a partir de 6 horas.', '/espacio-horas/' + TGN[1]['path'], 'Ver sala')}
      </div>
    </div>
  </section>
<section id="zonas" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Zonas con salas de reuniones en Tarragona</h2>
        <p class="text-lg text-on-surface-variant">Dónde están hoy las salas publicadas en SpacesON.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {info_card('account_balance', 'Centro y Part Alta', 'Sala para 10 personas en un edificio emblemático junto al Ayuntamiento, con el Parking Saavedra delante. 12 €/h.', '/espacio-horas/' + TGN[0]['path'])}
        {info_card('location_city', 'Rambla Nova', 'La Sala Atrium, en el eje comercial de la ciudad, para reuniones grandes, convenciones y eventos de empresa.', '/espacio-horas/' + TGN[1]['path'])}
        {info_card('apartment', 'Avinguda de Roma', 'Sala para 4 personas en un coworking del Eixample, a unos minutos de la Rambla Nova. Desde 1 hora.', '/espacio-horas/' + TGN[2]['path'])}
        {info_card('north', 'Zona norte', 'Sala de formación para 20 personas en la Avinguda dels Països Catalans y sala para 6 en el coworking Tarragona Platja.', LIST)}
      </div>
    </div>
  </section>
<section id="reus" class="py-20 bg-white">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Salas de reuniones cerca de Tarragona: Reus</h2>
        <p class="text-lg text-on-surface-variant">A unos 14 km, Reus tiene salas más grandes para formaciones y grupos de 40 a 50 personas.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{''.join(card(r) for r in REUS).replace(' en Tarragona"', ' en Reus"')}</div>
    </div>
  </section>
<section class="py-16 bg-surface-container-low" aria-label="Navegación interna de contenidos">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-8">
        <h2 class="font-manrope text-2xl font-semibold text-primary mb-2">Sigue explorando opciones</h2>
        <p class="text-on-surface-variant">Otros espacios en Tarragona y salas de reuniones en otras ciudades.</p>
      </div>
      <div class="space-y-8">
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Otros espacios en Tarragona</h3><nav class="flex flex-wrap gap-2" aria-label="Otros espacios en Tarragona">{pill('/tarragona', 'Alquiler de espacios en Tarragona')}{pill('/espacios-horas/tarragona', 'Todos los espacios por horas en Tarragona')}{pill('/espacios-horas/tarragona?tipo=aulas-de-formacion', 'Aulas de formación en Tarragona')}{pill('/empresa/avant-coworking-tgn-1653299773071x51742857186667360', 'Coworking en Tarragona')}</nav></div>
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Salas de reuniones en otras ciudades</h3><nav class="flex flex-wrap gap-2" aria-label="Salas de reuniones en otras ciudades">{''.join(pill('/salas-de-reuniones-' + s, 'Salas de reuniones en ' + n) for s, n in OTHER_CITIES)}</nav></div>
      </div>
    </div>
  </section>
<section id="faq" class="py-20 bg-white">
    <div class="max-w-[800px] mx-auto px-6 lg:px-8">
      <div class="mb-10 text-center">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Preguntas frecuentes</h2>
        <p class="text-on-surface-variant">Lo que más se pregunta antes de alquilar una sala de reuniones en Tarragona.</p>
      </div>
      <div class="space-y-3">{''.join(f"""<details class="group bg-white border border-outline-variant rounded-xl overflow-hidden open:shadow-sm transition-shadow">
          <summary class="list-none flex justify-between items-center cursor-pointer px-6 py-5 font-manrope font-semibold text-on-surface select-none">
            <span>{E(q)}</span>
            <span class="material-symbols-outlined text-primary faq-arrow shrink-0 ml-4">expand_more</span>
          </summary>
          <div class="px-6 pb-5 text-sm text-on-surface-variant leading-relaxed border-t border-outline-variant pt-4">{E(a)}</div>
        </details>""" for q, a in FAQ)}</div>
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
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Tarragona</h4>
            <ul class="space-y-2">
              <li><a href="/tarragona" class="text-slate-400 hover:text-white transition-colors">Alquiler de espacios en Tarragona</a></li>
              <li><a href="{LIST}" class="text-slate-400 hover:text-white transition-colors">Salas de reuniones por horas</a></li>
              <li><a href="/espacios-horas/tarragona?tipo=aulas-de-formacion" class="text-slate-400 hover:text-white transition-colors">Aulas de formación</a></li>
            </ul>
          </div>
          <div>
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Salas de reuniones</h4>
            <ul class="space-y-2">{''.join(f'<li><a href="/salas-de-reuniones-{s}" class="text-slate-400 hover:text-white transition-colors">{n}</a></li>' for s, n in OTHER_CITIES[:5])}</ul>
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
open(os.path.join(SP, 'salas-de-reuniones-tarragona.html'), 'w', encoding='utf-8').write(page)
print('written', len(page))
