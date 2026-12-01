#!/usr/bin/env python3
"""Build the rich /salas-de-reuniones-barcelona page (template: despachos-sevilla.html).

Inventory = real meeting rooms published in SpacesON (search-data/barcelona.js +
Bubble Live, 01/12/2026). City-wide stats computed on the 182 Barcelona-city
meeting rooms of that dataset.
Ordering: premium rooms first (real subscribers only, list given by the owner),
then by price/h. As of 01/12/2026 the only premium Barcelona company is
ARAGO 308 Coworking. Re-run by hand after inventory or subscriber changes.
"""
import json, html, os

SP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
tpl = open(os.path.join(SP, 'despachos-sevilla.html'), encoding='utf-8').read().split('\n')
BASE = 'https://www.spaces-on.com'
SLUG = 'salas-de-reuniones-barcelona'
URL = f'{BASE}/{SLUG}'
E = html.escape
LIST = '/espacios-horas/barcelona?tipo=salas-de-reuniones'

PREMIUM_COMPANIES = {'ARAGO 308 Coworking'}

S3 = 'https://s3-eu-west-1.amazonaws.com/spaceson/uploads/room_image/image/'
ROOMS = [
    dict(name='Sala con luz natural y terraza', co='ARAGO 308 Coworking', path='1304-sala-con-luz-natural-y-terraza-barcelona-1653416024915x908730348821265300',
         img=S3 + '19978/COWORKING_ARAGO_308_SALA_ok.jpg', zone='Eixample · Carrer d\'Aragó', cap=20, m2=30, h=15, extra='Desde 1 h · media jornada 50 € · día 80 €'),
    dict(name='Sala Passeig de Gràcia', co='businesscenters P.Gràcia', path='112-sala-passeig-gracia-barcelona-1653335741346x595197218163603800',
         img='https://s3.amazonaws.com/appforest_uf/f1665997739940x636688224942298000/PG-6.jpg', zone='Eixample · Passeig de Gràcia', cap=15, m2=40, h=25, extra='Tribuna a Passeig de Gràcia · montaje consejo'),
    dict(name='Oficina y sala de reuniones en Poblenou 22@', co='myHQ Teamwork Spaces', path='3373-oficina-y-sala-de-reuniones-por-horas-en-poble-nou-22-barcelona-1653376827889x301728214142838800',
         img=S3 + '18370/Pamplona_II_01.jpg', zone='Poblenou · 22@', cap=8, m2=42, h=28, extra='Mín. 3 h · media jornada 119 €'),
    dict(name='Sala y patio San Félix', co='Patio de San Félix', path='2887-sala-y-patio-san-felix-barcelona-1653341027921x136162666768486540',
         img=S3 + '15947/Brasileros_patio_23-06-18.png', zone='Poblenou · Vila Olímpica', cap=60, m2=75, h=50, extra='Sala de 80 m² + patio de 500 m²'),
    dict(name='Art i Teatre', co='Porta4', path='1881-art-i-teatre-barcelona-1653339749655x900111907924328000',
         img=S3 + '10804/Local_Congost_IMG_9029.jpg', zone='Gràcia', cap=20, m2=50, h=23, extra='Espacio polivalente · media jornada 135 €'),
    dict(name='Sala exterior con vistas a la Diagonal', co='Aetna centre de negocis', path='3805-sala-de-reuniones-con-vistas-a-la-avda-diagonal-barcelona-1653416024550x286910588790147520',
         img='https://f453916b4fe1b437440c5b734be3eae7.cdn.bubble.io/f1781252021153x415029703501826700/FOTO%20SALA%20AETNA.png', zone='Eixample · Avinguda Diagonal', cap=15, m2=25, h=28, extra='Recepción y salas de espera · día 200 €'),
    dict(name='Sala de reuniones frente a la Sagrada Familia', co='Space Up', path='199-sala-de-reuniones-y-conferencias-en-frente-de-la-sagrada-familia-barcelona-1653376271801x667461340166492700',
         img=S3 + '6234/Cowocat_6.jpg', zone='Sagrada Família', cap=50, m2=50, h=30, extra='Varias configuraciones · día 170 €'),
    dict(name='Sala 2 Poble Sec', co='CREC coworking', path='1670-sala-2-poble-sec-barcelona-1653336762379x924803062251303700',
         img=S3 + '8366/Sala2-2.jpg', zone='Poble-sec', cap=14, m2=29, h=30, extra='Equipada para workshops y formaciones'),
    dict(name='Sala de Reuniones A', co='BCN Office Travessera', path='900-sala-de-reuniones-a-barcelona-1653339703775x696587665330580000',
         img=S3 + '6195/A.jpg', zone='Sant Gervasi · Travessera de Gràcia', cap=12, m2=30, h=18, extra='Recepción · fibra 300 Mb · día 100 €'),
    dict(name='Sala de reuniones Barceloneta', co='Quartdenou Barceloneta Studio', path='1616-sala-de-reuniones-barcelona-1653336290079x135910699319853330',
         img=S3 + '12939/IMG_5139.jpg', zone='Barceloneta', cap=8, m2=10, h=15, extra='Proyector · mín. 4 h'),
    dict(name='Sala Reuniones Valencia', co='Cowork Rambla Catalunya', path='1829-sala-valencia-barcelona-1653416012440x268624594369252900',
         img=S3 + '9590/14052017-_00A9959-young_business.jpg', zone='Eixample · Carrer de Còrsega', cap=4, m2=9, h=13.5, extra='TV · café y agua incluidos · desde 1 h'),
    dict(name='Meet & Go · Sala de formación y reuniones', co='Meet&Go', path='3541-meet-go-sala-de-formacion-y-reuniones-barcelona-1653376954375x994202751067978500',
         img=S3 + '18886/Meet_Go_001-min.jpg', zone='Les Corts', cap=30, m2=90, h=14, extra='Media jornada 100 € · día 180 €'),
    dict(name='Brainstorming room', co='Aticco', path='1363-sala-de-reuniones-brainstorming-room-barcelona-1653304557466x517129314891993100',
         img=S3 + '6595/Sala_de_reunions.jpg', zone='Eixample · Ronda de Sant Pere', cap=10, m2=20, h=30, extra='Pantalla de 40" · pared pizarra'),
    dict(name='Sala Gaudí junto a la Sagrada Familia', co='Km0 by Unió', path='2886-sala-gaudi-al-lado-de-la-sagrada-familia-barcelona-1653341364741x496205335086871200',
         img=S3 + '15950/Sala_Interior.jpg', zone='Sagrada Família', cap=50, m2=38, h=22, extra='Media jornada 75 € · día 120 €'),
    dict(name='Sala de reuniones y formación en Pelai', co='Useful Languages', path='1952-sala-de-reuniones-sala-de-formacion-barcelona-1653340151480x398585222936934850',
         img=S3 + '10224/IMG_4531.jpg', zone='Ciutat Vella · Plaça Catalunya', cap=13, m2=13, h=10, extra='Para formaciones, briefings y entrevistas'),
]
for r in ROOMS:
    r['premium'] = r['co'] in PREMIUM_COMPANIES
ORDERED = sorted(ROOMS, key=lambda r: (not r['premium'], r['h']))

# City-wide figures (182 meeting rooms in Barcelona city, search-data 30/11/2026)
TOTAL, P_FROM, P_MED = 182, 10, 25
ZONES = [  # (zone, rooms, median €/h)
    ('Eixample', 81, 25), ('Ciutat Vella', 26, 30), ('Poblenou y 22@', 19, 42), ('Sant Gervasi', 17, 20),
    ('Gràcia', 11, 35), ('Les Corts', 8, 17), ('Poble-sec', 8, 30), ('Sants', 7, 20),
]

fmt = lambda p: (f'{p:g}'.replace('.', ',')) + ' €/h'
TITLE = f'Salas de reuniones en Barcelona por horas desde {P_FROM} €/h | SpacesON'
DESC = (f'Alquila una sala de reuniones en Barcelona por horas: {TOTAL} salas en Eixample, Gràcia, 22@ y centro, '
        f'de 4 a 60 personas, desde {P_FROM} €/h (mediana {P_MED} €/h). Sin comisiones.')
H1 = 'Salas de reuniones en Barcelona por horas'


def card(r):
    href = '/espacio-horas/' + r['path']
    badge = ('<span class="absolute top-3 left-3 bg-amber-400 text-amber-950 text-xs font-bold px-2.5 py-1 rounded-full shadow">'
             '★ Premium</span>') if r['premium'] else ''
    border = 'border-amber-400 ring-2 ring-amber-300' if r['premium'] else 'border-outline-variant'
    meta = f'{r["zone"]} · hasta {r["cap"]} personas · {r["m2"]} m²'
    return f'''<article class="bg-white rounded-xl border {border} shadow-sm hover:shadow-md transition-shadow overflow-hidden flex flex-col">
            <a href="{href}" class="relative block aspect-[4/3] bg-surface-container overflow-hidden">{badge}<img src="{r["img"]}" alt="{E(r["name"])} en Barcelona" loading="lazy" class="w-full h-full object-cover" onerror="this.style.display='none'"></a>
            <div class="p-5 flex flex-col flex-1">
              <h3 class="font-manrope font-semibold text-on-surface mb-1"><a href="{href}" class="hover:text-primary">{E(r["name"])}</a></h3>
              <p class="text-sm text-on-surface-variant mb-1">{E(meta)}</p>
              <p class="text-xs text-slate-500 mb-3">{E(r["extra"])}</p>
              <p class="mt-auto text-primary font-bold">{fmt(r["h"])}</p>
            </div>
          </article>'''


def info_card(icon, title, text, href, cta='Ver salas'):
    return f'''<article class="bg-white rounded-xl p-6 border border-outline-variant shadow-sm hover:shadow-md transition-shadow flex flex-col">
            <div class="w-10 h-10 rounded-lg bg-primary-fixed flex items-center justify-center mb-4"><span class="material-symbols-outlined text-primary" style="font-size:22px;">{icon}</span></div>
            <h3 class="font-manrope font-semibold text-lg text-on-surface mb-2">{title}</h3>
            <p class="text-sm text-on-surface-variant flex-1 mb-5">{text}</p>
            <a href="{href}" class="text-sm font-bold text-primary hover:underline inline-flex items-center gap-1">{cta} <span class="material-symbols-outlined" style="font-size:16px;">arrow_forward</span></a>
          </article>'''


R = {r['co']: r for r in ROOMS}
rp = lambda co: '/espacio-horas/' + R[co]['path']

FAQ = [
    ('¿Cuánto cuesta alquilar una sala de reuniones en Barcelona?',
     f'En SpacesON hay {TOTAL} salas de reuniones en Barcelona. Hay salas desde {P_FROM} €/hora y el precio mediano es de {P_MED} €/hora; '
     'las salas grandes o en ubicaciones premium como Passeig de Gràcia o el 22@ pueden superar los 50 €/hora. '
     'Cada espacio fija su precio, que puede indicarse sin IVA, y SpacesON no cobra comisión al cliente.'),
    ('¿En qué zonas de Barcelona hay más salas de reuniones por horas?',
     'El Eixample concentra casi la mitad de la oferta (81 salas, mediana 25 €/h), sobre todo en torno a Passeig de Gràcia, Diagonal, Aragó y la Sagrada Família. '
     'Le siguen Ciutat Vella (26 salas), Poblenou y el 22@ (19), Sant Gervasi (17) y Gràcia (11).'),
    ('¿Puedo alquilar una sala de reuniones en Barcelona solo por una hora?',
     'Sí, la mayoría de salas se reservan desde 1 hora. Algunas piden un mínimo mayor: por ejemplo, la sala de Poblenou 22@ se reserva desde 3 horas '
     'y la de la Barceloneta desde 4. El tiempo mínimo aparece en la ficha de cada sala.'),
    ('¿Dónde alquilar una sala de reuniones barata en Barcelona?',
     f'Las opciones más económicas de esta página están entre {fmt(10)} y {fmt(15)}: una sala para 13 personas junto a Plaça Catalunya, una sala para 4 en la calle Còrsega, '
     'una sala de formación para 30 en Les Corts y la sala con terraza de ARAGO 308 en el Eixample.'),
    ('¿Hay salas de reuniones grandes en Barcelona para formaciones o eventos?',
     'Sí. Junto a la Sagrada Família hay dos salas para hasta 50 personas (desde 22 €/h), en Les Corts una sala de formación para 30 '
     'y en Poblenou una sala de 80 m² con patio de 500 m² para hasta 60 personas.'),
    ('¿Cómo se reserva una sala de reuniones en SpacesON?',
     'Abre la ficha de la sala y envía tu solicitud con la fecha, las horas y el número de personas, o rellena el formulario de esta página '
     'y te enviamos propuestas en menos de 24 horas. El espacio te confirma la disponibilidad y el precio final directamente.'),
]

schema = {'@context': 'https://schema.org', '@graph': [
    {'@type': 'WebPage', '@id': URL + '#webpage', 'name': H1, 'description': DESC, 'url': URL, 'inLanguage': 'es-ES'},
    {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Inicio', 'item': BASE + '/'},
        {'@type': 'ListItem', 'position': 2, 'name': 'Barcelona', 'item': BASE + '/barcelona'},
        {'@type': 'ListItem', 'position': 3, 'name': 'Salas de reuniones en Barcelona', 'item': URL}]},
    {'@type': 'ItemList', 'name': 'Salas de reuniones por horas en Barcelona', 'numberOfItems': len(ORDERED),
     'itemListElement': [{'@type': 'ListItem', 'position': i + 1, 'url': BASE + '/espacio-horas/' + r['path'], 'name': r['name']}
                         for i, r in enumerate(ORDERED)]},
    {'@type': 'FAQPage', 'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in FAQ]},
]}

head_assets = '\n'.join(tpl[16:60])
form = '\n'.join(tpl[106:160])  # after the "Bubble Lead Form" comment line
form = (form.replace('seo_despachos_sevilla', 'seo_salas_reuniones_barcelona')
            .replace('value="sevilla"', 'value="barcelona"')
            .replace('Necesito un despacho para 2 personas el jueves de 10 a 12h en el centro…',
                     'Necesito una sala para 10 personas el jueves de 9 a 13h en el Eixample…'))
assert 'seo_salas_reuniones_barcelona' in form and 'value="barcelona"' in form and 'evilla' not in form

chip = lambda icon, t: (f'<div class="flex items-center gap-2 bg-white/10 backdrop-blur-sm px-4 py-2 rounded-full border border-white/20 text-sm font-semibold">'
                        f'<span class="material-symbols-outlined text-blue-200" style="font-size:18px;">{icon}</span>{t}</div>')
pill = lambda href, t: f'<a href="{href}" class="bg-surface-container-low border border-outline-variant text-sm text-on-surface-variant px-4 py-2 rounded-full hover:border-primary hover:text-primary transition-colors">{t}</a>'
link = lambda href, t: f'<a href="{href}" class="text-primary font-semibold hover:underline">{t}</a>'
OTHER = [('madrid', 'Madrid'), ('valencia', 'Valencia'), ('sevilla', 'Sevilla'), ('zaragoza', 'Zaragoza'), ('malaga', 'Málaga'),
         ('bilbao', 'Bilbao'), ('palma', 'Palma'), ('tarragona', 'Tarragona')]
SAME_CITY = [('/barcelona', 'Alquiler de salas en Barcelona'), ('/despachos-barcelona', 'Despachos en Barcelona'),
             ('/coworking-barcelona', 'Coworking en Barcelona'), ('/aulas-de-formacion-barcelona', 'Aulas de formación en Barcelona'),
             ('/salas-de-conferencias-barcelona', 'Salas de conferencias en Barcelona'), ('/espacios-para-eventos-barcelona', 'Espacios para eventos en Barcelona'),
             ('/barcelona-gracia', 'Salas en Gràcia')]
zone_rows = ''.join(f'<li class="flex justify-between"><span>{z}</span><strong class="text-on-surface">{n} salas · {m} €/h</strong></li>' for z, n, m in ZONES[:6])
arago = R['ARAGO 308 Coworking']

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
  <meta property="og:image" content="{arago['img']}">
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
    <a href="#lead-form" class="hidden md:inline-flex bg-primary text-on-primary text-sm font-bold px-5 py-2.5 rounded-lg hover:bg-primary-container transition-colors">Solicitar propuestas</a>
  </div>
</header>
<main class="pt-20">
<section class="relative min-h-[760px] flex items-center overflow-hidden" aria-label="{H1}">
    <div class="absolute inset-0 z-0">
      <img src="{arago['img']}" alt="Sala de reuniones por horas en el Eixample de Barcelona" class="w-full h-full object-cover" fetchpriority="high">
      <div class="absolute inset-0 bg-gradient-to-r from-[#001c40]/95 via-[#003f87]/85 to-[#003f87]/60"></div>
    </div>
    <div class="max-w-container mx-auto px-6 lg:px-8 relative z-10 w-full py-20 grid lg:grid-cols-2 gap-12 items-center">
      <div class="text-white space-y-5">
        <nav aria-label="Breadcrumb">
          <ol class="flex items-center gap-1.5 text-blue-200 text-sm flex-wrap">
            <li><a href="https://www.spaces-on.com/" class="hover:text-white transition-colors">Inicio</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li><a href="/barcelona" class="hover:text-white transition-colors">Barcelona</a></li>
            <li class="text-blue-300" aria-hidden="true">›</li>
            <li class="text-white font-semibold" aria-current="page">Salas de reuniones en Barcelona</li>
          </ol>
        </nav>
        <p class="text-sm font-semibold uppercase tracking-widest text-blue-300">Alquiler por horas · Sin comisiones</p>
        <h1 class="font-manrope text-4xl lg:text-5xl font-bold leading-tight tracking-tight max-w-xl">{H1}</h1>
        <p class="text-lg text-blue-100 max-w-lg leading-relaxed">{TOTAL} salas de reuniones en Barcelona, de 4 a 60 personas, desde {P_FROM} €/hora. En el Eixample, Gràcia, el 22@ o junto a la Sagrada Família: reservas las horas que necesitas y tratas directamente con el espacio.</p>
        <div class="flex flex-wrap gap-3 pt-2">
          {chip('meeting_room', f'{TOTAL} salas en Barcelona')}
          {chip('euro', f'Desde {P_FROM} €/h · mediana {P_MED} €/h')}
          {chip('payments', 'Sin comisiones')}
        </div>
      </div>
{form}

<section id="salas" class="py-20 bg-white">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Salas de reuniones por horas en Barcelona</h2>
        <p class="text-lg text-on-surface-variant">Una selección de {len(ROOMS)} salas reales por zona y tamaño. Precio por hora fijado por cada espacio, sin comisiones.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-3 gap-6">{''.join(card(r) for r in ORDERED)}</div>
      <div class="mt-10 text-center"><a href="{LIST}" class="inline-flex items-center gap-2 bg-primary text-on-primary font-bold px-6 py-3 rounded-lg hover:bg-primary-container transition-colors">Ver las {TOTAL} salas de reuniones en Barcelona <span aria-hidden="true">→</span></a></div>
    </div>
  </section>
<section id="precios" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Alquiler de salas de reuniones en Barcelona: precios y zonas</h2>
        <p class="text-lg text-on-surface-variant">Datos reales de las {TOTAL} salas publicadas en SpacesON.</p>
      </div>
      <div class="grid lg:grid-cols-[1fr_300px] gap-12">
        <div class="space-y-5 text-base text-on-surface leading-relaxed">
          <p>El <strong>alquiler de una sala de reuniones en Barcelona por horas</strong> te da un espacio profesional para ver a un cliente, hacer una entrevista o reunir a tu equipo sin pagar una oficina todo el mes. Reservas una, dos o cuatro horas, o una media jornada, y el espacio se encarga de la limpieza, la conexión y el mobiliario.</p>
          <p>Hoy hay <strong>{TOTAL} salas de reuniones en Barcelona</strong> publicadas en SpacesON. Hay salas desde <strong>{P_FROM} €/hora</strong>, el <strong>precio mediano es de {P_MED} €/hora</strong> y nueve de cada diez cuestan menos de 90 €/hora. Las más caras son salas grandes o con mucha imagen, en Passeig de Gràcia o en el 22@. Cada espacio fija su precio y algunos lo indican sin IVA, así que confírmalo al reservar.</p>
          <p>El <strong>Eixample</strong> concentra casi la mitad de la oferta: 81 salas con un precio mediano de 25 €/hora, alrededor de Passeig de Gràcia, la Diagonal, la calle Aragó y la Sagrada Família. Es la zona más cómoda si tus asistentes llegan en metro desde distintos puntos de la ciudad. En <strong>Ciutat Vella</strong>, junto a Plaça Catalunya, el Born o la Barceloneta, hay 26 salas; en <strong>Poblenou y el 22@</strong>, el distrito tecnológico, 19 salas algo más caras (mediana 42 €/hora), muchas en coworkings con estética industrial.</p>
          <p>Para <strong>reuniones pequeñas de 2 a 6 personas</strong> tienes salas desde 13,50 €/hora en coworkings del Eixample, con café y agua incluidos. Para <strong>equipos de 10 a 15 personas</strong>, las salas de Passeig de Gràcia, la Diagonal o Travessera de Gràcia incluyen recepción para tus visitas. Y para <strong>formaciones o presentaciones de 30 a 60 personas</strong>, hay salas junto a la Sagrada Família, en Les Corts y en Poblenou desde 14 €/hora.</p>
          <p>En la selección de arriba destaca la sala de <strong>ARAGO 308 Coworking</strong>, en pleno Eixample: una sala para 20 personas con mucha luz natural, zona de descanso y acceso a una terraza que da al patio interior de manzana, por {fmt(arago['h'])}, reservable desde una hora.</p>
          <p>Antes de reservar, revisa tres cosas: el <strong>número de personas</strong> y el montaje que necesitas (consejo, en U, escuela o teatro), el <strong>tiempo mínimo</strong> de reserva, y si necesitas <strong>pantalla, proyector o videoconferencia</strong>. Si no encuentras lo que buscas, cuéntanos fecha, horario y asistentes y te enviamos opciones en menos de 24 horas.</p>
        </div>
        <aside class="space-y-5">
          <div class="bg-white border border-outline-variant rounded-xl p-5 shadow-sm">
            <h3 class="font-manrope font-semibold text-on-surface mb-3">Precios en Barcelona</h3>
            <ul class="space-y-2 text-sm text-on-surface-variant">
              <li class="flex justify-between"><span>Salas publicadas</span><strong class="text-on-surface">{TOTAL}</strong></li>
              <li class="flex justify-between"><span>Desde</span><strong class="text-on-surface">{P_FROM} €/h</strong></li>
              <li class="flex justify-between"><span>Precio mediano</span><strong class="text-on-surface">{P_MED} €/h</strong></li>
              <li class="flex justify-between"><span>Capacidad</span><strong class="text-on-surface">4 a 60 personas</strong></li>
            </ul>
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
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">¿Qué sala de reuniones elegir en Barcelona?</h2>
        <p class="text-lg text-on-surface-variant">Según cuántos sois y para qué la necesitas.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {info_card('handshake', 'Reunión con un cliente', 'De 2 a 4 personas, 1 o 2 horas: sala en la calle Còrsega con TV, café y agua incluidos, desde 13,50 €/h.', rp('Cowork Rambla Catalunya'), 'Ver sala')}
        {info_card('groups', 'Reunión de equipo', 'Hasta 20 personas con luz natural y terraza en el Eixample (ARAGO 308), desde 15 €/h y por una sola hora.', rp('ARAGO 308 Coworking'), 'Ver sala')}
        {info_card('apartment', 'Reunión con imagen', 'Sala señorial con tribuna a Passeig de Gràcia o sala exterior con vistas a la Diagonal y recepción.', rp('businesscenters P.Gràcia'), 'Ver sala')}
        {info_card('school', 'Formación o presentación', 'Hasta 50 personas junto a la Sagrada Família desde 22 €/h, o 30 personas en Les Corts desde 14 €/h.', rp('Km0 by Unió'), 'Ver sala')}
      </div>
    </div>
  </section>
<section id="zonas" class="py-20 bg-surface-container-low">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-10">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Zonas con salas de reuniones en Barcelona</h2>
        <p class="text-lg text-on-surface-variant">Dónde están hoy las salas publicadas en SpacesON y cuánto cuestan.</p>
      </div>
      <div class="grid sm:grid-cols-2 lg:grid-cols-4 gap-6">
        {info_card('location_city', 'Eixample', '81 salas, mediana 25 €/h. Passeig de Gràcia, Diagonal, Aragó, Còrsega y la Sagrada Família: la zona mejor comunicada.', LIST)}
        {info_card('account_balance', 'Ciutat Vella', '26 salas, mediana 30 €/h, entre Plaça Catalunya, el Gòtic, el Born y la Barceloneta.', LIST)}
        {info_card('memory', 'Poblenou y 22@', '19 salas, mediana 42 €/h, en el distrito tecnológico: coworkings, lofts y espacios con patio.', rp('myHQ Teamwork Spaces'))}
        {info_card('park', 'Gràcia y Sant Gervasi', '28 salas entre las dos zonas, desde 15 €/h: salas tranquilas, con recepción y lejos del ruido del centro.', '/barcelona-gracia')}
      </div>
    </div>
  </section>
<section class="py-16 bg-white" aria-label="Navegación interna de contenidos">
    <div class="max-w-container mx-auto px-6 lg:px-8">
      <div class="mb-8">
        <h2 class="font-manrope text-2xl font-semibold text-primary mb-2">Sigue explorando opciones</h2>
        <p class="text-on-surface-variant">Otros espacios en Barcelona y salas de reuniones en otras ciudades.</p>
      </div>
      <div class="space-y-8">
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Otros espacios en Barcelona</h3><nav class="flex flex-wrap gap-2" aria-label="Otros espacios en Barcelona">{''.join(pill(h, t) for h, t in SAME_CITY)}</nav></div>
        <div><h3 class="font-manrope font-semibold text-sm uppercase tracking-wider text-on-surface-variant mb-3">Salas de reuniones en otras ciudades</h3><nav class="flex flex-wrap gap-2" aria-label="Salas de reuniones en otras ciudades">{''.join(pill('/salas-de-reuniones-' + s, 'Salas de reuniones en ' + n) for s, n in OTHER)}</nav></div>
      </div>
    </div>
  </section>
<section id="faq" class="py-20 bg-surface-container-low">
    <div class="max-w-[800px] mx-auto px-6 lg:px-8">
      <div class="mb-10 text-center">
        <h2 class="font-manrope text-3xl font-semibold text-primary mb-3">Preguntas frecuentes</h2>
        <p class="text-on-surface-variant">Lo que más se pregunta antes de alquilar una sala de reuniones en Barcelona.</p>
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
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Barcelona</h4>
            <ul class="space-y-2">{''.join(f'<li><a href="{h}" class="text-slate-400 hover:text-white transition-colors">{t}</a></li>' for h, t in SAME_CITY[:5])}</ul>
          </div>
          <div>
            <h4 class="font-manrope font-semibold text-white mb-3 uppercase tracking-wider text-xs">Salas de reuniones</h4>
            <ul class="space-y-2">{''.join(f'<li><a href="/salas-de-reuniones-{s}" class="text-slate-400 hover:text-white transition-colors">{n}</a></li>' for s, n in OTHER[:5])}</ul>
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
open(os.path.join(SP, SLUG + '.html'), 'w', encoding='utf-8').write(page)
print('written', len(page))
