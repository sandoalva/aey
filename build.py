#!/usr/bin/env python3
"""Arma las páginas del sitio de AEY (index, stock, corporate, go) con una sola cabecera y un solo pie.
Uso: python3 build.py   → escribe los .html en esta carpeta. Editar los textos aquí, no en los .html."""
from html import escape
from pathlib import Path
from urllib.parse import quote

AQUI = Path(__file__).parent
WA_NUM = "593995370855"
WA_VISIBLE = "099 537 0855"


def wa(texto=""):
    return f"https://wa.me/{WA_NUM}" + (f"?text={quote(texto)}" if texto else "")


ICON = {
    "wa": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.3-.4.7-1.4.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7.5-.1 1.5-.6 1.8-1.2.2-.6.2-1.1.1-1.2l-.4-.2Z"/></svg>',
    "phone": '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1L6.6 10.8Z"/></svg>',
    "grid": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><rect x="3" y="3" width="7" height="7" rx="2"/><rect x="14" y="3" width="7" height="7" rx="2"/><rect x="3" y="14" width="7" height="7" rx="2"/><rect x="14" y="14" width="7" height="7" rx="2"/></svg>',
    "tag": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L3 13V3h10l7.6 7.6a2 2 0 0 1 0 2.8Z"/><circle cx="7.5" cy="7.5" r="1.5"/></svg>',
    "steps": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 20h4v-5h4v-5h4V5h4"/></svg>',
    "home": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 11 12 4l9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1v-9Z"/></svg>',
}

LINEAS = {
    "stock": dict(nombre="AEY Stock", clase="stock", foto="bodega", badge="Más vendido",
                  lema="Cada unidad, en su lugar.", lema_html="Cada unidad, <em>en su lugar.</em>",
                  corto="Inventario, ingresos, despachos, kárdex, compras y caducidades por sede.",
                  sub="Inventario por sede para laboratorios, clínicas, distribuidoras y bodegas. Sepa qué tiene, qué falta y qué vence, sin hojas sueltas.",
                  cta="Quiero ordenar mi inventario", cta_msg="Hola AEY, quiero ordenar mi inventario con AEY Stock.",
                  feats=[("Stock por sede", "Existencias y mínimos de cada bodega, en un vistazo."),
                         ("Ingresos y despachos", "Cada movimiento queda registrado: qué, quién y cuándo."),
                         ("Kárdex", "El historial completo de cada producto y lote."),
                         ("Compras", "Pedidos según lo que de verdad se consume."),
                         ("Caducidades", "Avisos antes de que un lote venza."),
                         ("Informes", "Consumo, rotación y valor de bodega, siempre con su periodo.")],
                  precio="Desde $89 al mes por sede",
                  precio_det="Implementación desde $100. ¿Lo quiere diseñado para su empresa? Se hace a medida, con licencia perpetua.",
                  capturas=("stock-escritorio", "Pantalla de AEY Stock en la computadora: valor en bodega, productos bajo mínimo y movimientos del día", "stock.aey · inicio", "stock-inicio", "AEY Stock en el celular: valor en bodega y productos por atender"),
                  precio_cta="Cotizar AEY Stock", precio_msg="Hola AEY, quiero cotizar AEY Stock.",
                  faq=[("¿Sirve si tengo varias sedes?", "Sí. Cada sede lleva su stock y sus mínimos; usted ve todas juntas o una por una. El precio es por sede."),
                       ("¿Puedo cargar lo que ya tengo en Excel?", "Sí. En la implementación cargamos sus productos y existencias. Si los datos están muy desordenados, la migración se cotiza aparte."),
                       ("¿Qué pasa con mis datos?", "Viven en la cuenta de Google de su empresa. Son suyos, aunque deje de usar el sistema.")]),
    "corporate": dict(nombre="AEY Corporate", clase="corp", foto="oficina", badge="Para gerencia",
                      lema="La empresa, en orden.", lema_html="La empresa, <em>en orden.</em>",
                      corto="Intranet por cargo, documentos y manuales, mensajes de Gerencia con confirmación de lectura, finanzas, cierres y pendientes.",
                      sub="La intranet de su empresa: cada cargo ve lo suyo, Gerencia se comunica con todos y los pendientes no se pierden.",
                      cta="Quiero mi intranet", cta_msg="Hola AEY, quiero la intranet AEY Corporate.",
                      feats=[("Portada por cargo", "Cada persona entra y ve lo que le toca hacer hoy."),
                             ("Documentos y manuales", "La versión vigente, en un solo lugar."),
                             ("Mensajes de Gerencia", "Con confirmación de lectura: sabe quién se enteró."),
                             ("Finanzas y cierres", "Cierres diarios y cifras del mes, ordenados."),
                             ("Pendientes", "Con semáforo, para que nada quede olvidado."),
                             ("A su medida", "Áreas, cargos y permisos los ajusta su empresa.")],
                      precio="Desde $249 al mes",
                      precio_det="Implementación desde $200. ¿La quiere diseñada para su empresa? Se hace a medida, con licencia perpetua.",
                      capturas=("corp-escritorio", "Portada de AEY Corporate en la computadora: ventas del mes, mensaje de Gerencia, pendientes y cierres por revisar", "corporate.aey · portada", "corp-portada", "AEY Corporate en el celular: ventas del mes y mensaje de Gerencia"),
                      precio_cta="Cotizar AEY Corporate", precio_msg="Hola AEY, quiero cotizar AEY Corporate.",
                      faq=[("¿Cuántos usuarios incluye?", "Los que su empresa necesite. Cada cargo tiene sus pestañas y permisos, y se ajustan sin tocar el código."),
                           ("¿Se conecta con AEY Stock?", "Sí. Las compras y facturas de bodega pasan a Administración para su seguimiento y pago."),
                           ("¿Reemplaza a mi sistema contable?", "No. Corporate ordena la gestión interna y da seguimiento; la facturación electrónica y la contabilidad oficial siguen en su sistema actual.")]),
    "go": dict(nombre="AEY Go", clase="lite", foto="tienda", badge="Para la EPS",
                 lema="Lo simple, bien hecho.", lema_html="Lo simple, <em>bien hecho.</em>",
                 corto="Ventas y stock desde el celular para la economía popular y solidaria, tiendas y emprendimientos.",
                 sub="Ventas y stock desde el celular para tiendas, emprendimientos y la economía popular y solidaria.",
                 cta="Empezar con Go", cta_msg="Hola AEY, quiero empezar con AEY Go.",
                 feats=[("Vender en segundos", "Registre cada venta desde el celular."),
                        ("Stock al día", "Se descuenta solo con cada venta."),
                        ("Por reponer", "Le avisa qué se está acabando."),
                        ("Caja del día", "Cuánto vendió hoy, sin sumar a mano."),
                        ("Compras", "Anote lo que compra y a quién."),
                        ("Hecho para el celular", "Sin computadora ni instalaciones.")],
                 precio="$19 al mes", precio_det="Sin costo de implementación · se activa en minutos.",
                 capturas=("go-escritorio", "AEY Go en la computadora: productos a la izquierda y la venta por cobrar a la derecha", "go.aey · vender", "go-vender", "AEY Go en el celular: nueva venta con productos y botón Cobrar"),
                 precio_cta="Empezar con Go", precio_msg="Hola AEY, quiero empezar con AEY Go ($19 al mes).",
                 faq=[("¿Necesito computadora?", "No. AEY Go funciona en el celular; si tiene computadora, también la puede usar."),
                      ("¿Hay contrato de permanencia?", "No. Se paga mes a mes y puede dejarlo cuando quiera."),
                      ("¿Y si mi negocio crece?", "Pasa a AEY Stock con sus datos, sin empezar de cero.")]),
}

ICON["pro"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/></svg>'
ICON["user"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'

NAV = [("Soluciones", "index.html#soluciones", "grid"), ("Professional", "professional.html", "pro"),
       ("Precios", "precios.html", "tag"), ("Nosotros", "nosotros.html", "user"), ("Contacto", "index.html#contacto", "wa")]


def enlace(h, pagina):
    """En la portada, «index.html#x» se vuelve «#x»; la página actual se marca."""
    return h[10:] if pagina == "index" and h.startswith("index.html#") else h


def cabecera(pagina, clase="", boton="btn-hot"):
    en_inicio = pagina == "index"
    cur = lambda h: ' aria-current="page"' if h == f"{pagina}.html" else ""
    enlaces = "".join(f'<a href="{enlace(h, pagina)}"{cur(h)}>{t}</a>' for t, h, _ in NAV)
    wa_cls = ' class="wa"'
    isla = "".join(
        f'<a href="{enlace(h, pagina)}"{wa_cls if i == "wa" else ""}{cur(h)}>{ICON[i]}<span>{t.split()[0]}</span></a>'
        for t, h, i in NAV)
    return f'''<a class="skip" href="#main">Saltar al contenido</a>
<header class="top {clase}" id="top">
  <div class="wrap">
    <a class="brand" href="{'#top' if en_inicio else 'index.html'}" aria-label="AEY Enterprise Solutions, inicio"><b>AEY</b><span>Enterprise Solutions</span></a>
    <nav aria-label="Principal">{enlaces}<a class="btn {boton}" href="{wa('Hola AEY, quiero una cotización.')}" target="_blank" rel="noopener">Cotizar</a></nav>
  </div>
</header>
<nav class="island" aria-label="Menú">{isla}</nav>'''


# Capturas reales de los sistemas (img/sistema/, renderizadas desde el canvas de diseño)
TAM = {"stock-escritorio": (2880, 1640), "corp-escritorio": (2880, 1680), "go-escritorio": (2880, 1340)}


def telefono(img, alt, clase=""):
    return f'<figure class="phone {clase}"><img src="img/sistema/{img}.jpg" alt="{alt}" width="780" height="1688" loading="lazy"></figure>'


def navegador(img, alt, url):
    w, h = TAM[img]
    return f'<figure class="browser"><div class="bar" aria-hidden="true"><i></i><i></i><i></i><span>{url}</span></div><img src="img/sistema/{img}.jpg" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'


def maqueta(esc, alt_esc, url, tel, alt_tel):
    return f'<div class="mock rise">{navegador(esc, alt_esc, url)}{telefono(tel, alt_tel)}</div>'


def pie(pagina):
    pre = "" if pagina == "index" else "index.html"
    return f'''<footer class="foot">
  <div class="wrap">
    <nav class="links" aria-label="Pie">
      <a href="{pre}#soluciones">Soluciones</a><a href="stock.html">AEY Stock</a><a href="corporate.html">AEY Corporate</a><a href="go.html">AEY Go</a><a href="professional.html">AEY Professional</a><a href="precios.html">Precios</a><a href="nosotros.html">Nosotros</a><a href="{pre}#contacto">Contacto</a>
    </nav>
    <div class="mid">
      <a class="mark" href="{pre or '#top'}" aria-label="AEY, inicio"><img class="sq" src="logos/aey-icono-azul.png" alt="" width="448" height="446"><span class="txt">The<br>Business<br>Engineering<br>Company.</span></a>
      <p class="who"><b>AEY Enterprise Management Solutions</b>The Business Engineering Company · Guayaquil</p>
      <div class="tel">
        <a href="{wa()}" target="_blank" rel="noopener">{ICON['wa']}{WA_VISIBLE}</a>
        <a href="tel:+{WA_NUM}">{ICON['phone']}Llamar</a>
      </div>
    </div>
    <p class="legal">© 2026 Christian N. Sandoval Alvarado, con el nombre comercial AEY Enterprise Management Solutions.</p>
  </div>
</footer>'''


def documento(pagina, titulo, descripcion, cuerpo, color="#1e7fe0", fuentes=""):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(titulo)}</title>
<meta name="claude:search" content="Sitio web de AEY Enterprise Solutions, empresa de Guayaquil que ofrece sistemas de gestión: AEY Stock para inventario, AEY Corporate para intranet y AEY Go para ventas desde el celular. Muestra soluciones, precios, pasos de trabajo y un formulario de contacto por WhatsApp, con fotos del Malecón, stickers y tarjetas de color.">
<meta name="description" content="{escape(descripcion)}">
<meta name="theme-color" content="{color}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(descripcion)}">
<meta property="og:type" content="website">
<meta property="og:image" content="img/malecon.jpg">
<link rel="icon" type="image/png" href="iconos/aey-64.png">
<link rel="apple-touch-icon" href="iconos/aey-180.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700{fuentes}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/aey.css">
</head>
<body class="p-{pagina}">
{cuerpo}
<script src="js/aey.js" defer></script>
</body>
</html>
'''


def stk(nombre, clase, alt=""):
    """Sticker o doodle de stickers/: en línea si lleva texto (usa la letra de la página), si no como imagen."""
    if nombre == "sello-guayaquil":
        svg = open(f"stickers/{nombre}.svg", encoding="utf-8").read().replace('role="img" aria-label="Hecho en Guayaquil"', 'aria-hidden="true"')
        return f'<span class="stk {clase}">{svg}</span>'
    return f'<img class="stk {clase}" src="stickers/{nombre}.svg" alt="{alt}" width="160" height="160" loading="lazy">'


STK_LINEA = {"stock": "caja-stock", "corporate": "organigrama-corporate", "go": "celular-go"}


def tarjeta(clave, l):
    return f'''<article class="card {l['clase']} rise" data-tipo="{'emprendimientos' if clave == 'go' else 'empresas'}">
        <div class="ph"><span class="badge">{l['badge']}</span><img src="img/{l['foto']}.jpg" alt="" loading="lazy" width="732" height="460">{stk(STK_LINEA[clave], 'en-card')}</div>
        <div class="in">
          <h3>{l['nombre']}</h3>
          <p class="lema">«{l['lema']}»</p>
          <p>{l['corto']}</p>
          <a class="btn {'btn-navy' if clave == 'go' else 'btn-white'}" href="{clave}.html">{l['cta']}</a>
        </div>
      </article>'''


GALERIA = [
    ("stock-inicio", "AEY Stock: inicio con el valor en bodega", "AEY Stock", "Valor en bodega y lo que hay que atender"),
    ("stock-producto", "AEY Stock: producto con su nivel y su kárdex", "AEY Stock", "Cada producto con su kárdex"),
    ("stock-listo", "AEY Stock: despacho registrado con su comprobante", "AEY Stock", "Despacho registrado, con comprobante"),
    ("corp-portada", "AEY Corporate: portada con ventas del mes y mensaje de Gerencia", "AEY Corporate", "La portada de Gerencia"),
    ("corp-mensaje", "AEY Corporate: mensaje de Gerencia con botón Enterado", "AEY Corporate", "Mensajes con «Enterado»"),
    ("corp-cierre", "AEY Corporate: cierre diario por forma de pago", "AEY Corporate", "Cierre diario, por forma de pago"),
    ("go-main", "AEY Go: inicio con la venta del día", "AEY Go", "La caja del día en el celular"),
    ("go-vender", "AEY Go: nueva venta", "AEY Go", "Vender en segundos"),
]

# Suscripción: usar AEY tal como está. (clave, cabecera, clase, sticker, desde, monto, periodo, detalle, botón, enlace)
PRECIOS = {
    "go": ("Go", "lite", "celular-go", "Para empezar", "$19", "al mes", "Sin costo de implementación. Se activa en minutos.", "Empezar con Go", "go.html"),
    "stock": ("Stock", "stock", "caja-stock", "Desde", "$89", "al mes por sede", "+ implementación desde $100.", "Cotizar Stock", wa("Hola AEY, quiero cotizar AEY Stock.")),
    "corporate": ("Corporate", "corp", "organigrama-corporate", "Desde", "$249", "al mes", "+ implementación desde $200.", "Cotizar Corporate", wa("Hola AEY, quiero cotizar AEY Corporate.")),
    "professional": ("Professional", "pro", "grafica", "Desde", "$299", "al mes", "Stock y Corporate conectados en una intranet. + implementación desde $200.", "Conocer Professional", "professional.html"),
}

# Licencia perpetua: un sistema diseñado para su empresa.
TARIFAS = [("Horas de diseño y desarrollo", "$35", "la hora", "Lo que lleve construir lo que su empresa necesita. Se estima antes de empezar."),
           ("Arranque del proyecto", "desde $300", "pago único", "Levantamiento de su operación, diseño de pantallas y puesta en marcha."),
           ("Licencia perpetua", "desde $3.500", "pago único", "Usa el sistema en su empresa para siempre, sin mensualidad."),
           ("Mantenimiento", "20 %", "de la licencia al año", "Opcional: soporte, arreglos y actualizaciones. El sistema sigue funcionando aunque no lo renueve."),
           ("Capacitaciones", "$60", "por sesión", "Para su equipo, aparte, cuantas necesite.")]

MODOS = [("Qué recibe", "AEY tal como está: Stock, Corporate, Go o Professional.", "Un sistema diseñado para su operación, con sus pantallas y sus reglas."),
         ("Quién se adapta", "Su empresa a AEY. Podemos quitar o sumar alguna pantalla.", "El sistema a su empresa."),
         ("Cómo se paga", "Mensualidad + implementación desde $100.", "Horas de trabajo + arranque + licencia perpetua."),
         ("Después", "La mensualidad incluye soporte y actualizaciones.", "Sin mensualidad: solo el mantenimiento anual, si lo quiere."),
         ("Capacitación", "Le enseñamos a usar AEY en la implementación.", "Se cotiza aparte, por sesión."),
         ("De quién es el sistema", "De AEY; usted lo usa mientras esté suscrito.", "De AEY; usted tiene la licencia para usarlo en su empresa sin plazo."),
         ("Sus datos", "Son suyos, en la cuenta de Google de su empresa.", "Son suyos, en la cuenta de Google de su empresa.")]


def precio_card(k):
    head, clase, sticker, desde, monto, per, det, boton, href = PRECIOS[k]
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'''<article class="price {clase} rise">
        <div class="head">{head}{stk(sticker, "en-head")}</div>
        <div class="body">
          <p class="from">{desde}</p>
          <p class="amt">{monto}</p><p class="per">{per}</p>
          <p class="det">{det}</p>
          <a class="btn btn-navy" href="{href}"{ext}>{boton}</a>
        </div>
      </article>'''


def tabla_modos():
    filas = "".join(f"<tr><th scope=\"row\">{q}</th><td>{a}</td><td>{b}</td></tr>" for q, a, b in MODOS)
    return f'''<div class="tabla"><table class="compara">
      <caption>Suscripción o licencia perpetua: en qué se diferencian</caption>
      <thead><tr><th scope="col"><span class="sr">Tema</span></th><th scope="col">Suscripción<small>Use AEY</small></th><th scope="col">Licencia perpetua<small>Diseñado para usted</small></th></tr></thead>
      <tbody>{filas}</tbody></table></div>'''


def pagina(clave, clase, titulo, desc, cuerpo):
    html = f'''{cabecera(clave, 'light', 'btn-navy')}
<main id="main" class="line {clase}">
  <div class="wrap">
{cuerpo}
  </div>
</main>
{pie(clave)}'''
    return documento(clave, titulo, desc, html, "#fbf8f3")


def professional():
    modulos = [("stock", "AEY Stock", "La bodega", "Stock por sede, ingresos, despachos, kárdex, compras y caducidades."),
               ("corp", "AEY Corporate", "La administración", "Portada por cargo, documentos, mensajes de Gerencia, cierres y finanzas."),
               ("con", "Conectados", "Un solo flujo", "Lo que bodega compra pasa a Administración: cada compra, su factura y su egreso, sin escribirlo dos veces."),
               ("med", "A su medida", "Lo que solo usted necesita", "Módulos que no están en la línea AEY, diseñados para su empresa: el control que hoy lleva en una hoja.")]
    alcance = [("Varias sedes y bodegas", "Cada una con su stock, sus mínimos y su gente; Gerencia las ve juntas."),
               ("Cada cargo ve lo suyo", "Cajera, bodega, jefaturas y Gerencia entran a su propia portada, con sus permisos."),
               ("Cifras con su periodo", "Cada número dice qué mide, de qué fecha a qué fecha y de dónde sale."),
               ("Todo deja huella", "Qué se hizo, quién lo hizo y cuándo, con comprobante."),
               ("Celular y computadora", "La misma información, pensada para cada pantalla."),
               ("Sus datos son suyos", "Viven en la cuenta de Google de su empresa, aunque un día deje AEY.")]
    cuerpo = f'''    <p class="kicker">AEY Professional</p>
    <h1>Toda su empresa, <em>en una sola intranet.</em></h1>
    <p class="sub">AEY Professional es la serie para empresas que ya no caben en un cuaderno: Stock y Corporate trabajando juntos, y las soluciones que su operación necesite, conectadas en una sola intranet.</p>
    <div class="acts">
      <a class="btn btn-line" href="{wa('Hola AEY, quiero conocer AEY Professional.')}" target="_blank" rel="noopener">Quiero AEY Professional</a>
      <a class="btn btn-outline" href="precios.html">Ver precios</a>
    </div>
    {maqueta("stock-escritorio", "AEY Stock en la computadora: valor en bodega, productos bajo mínimo y movimientos del día", "intranet.aey · bodega", "corp-portada", "AEY Corporate en el celular: ventas del mes y mensaje de Gerencia")}

    <section class="bloque" aria-labelledby="que">
      <h2 id="que">Qué trae</h2>
      <p class="lead">Dos sistemas probados y un espacio para lo que es solo suyo.</p>
      <div class="modulos">{''.join(f'<div class="mod {c} rise"><span class="tag">{n}</span><h3>{t}</h3><p>{d}</p></div>' for c, n, t, d in modulos)}</div>
    </section>

    <section class="bloque" aria-labelledby="hasta">
      <h2 id="hasta">Hasta dónde llega</h2>
      <p class="lead">Empieza con lo que necesita hoy y crece con usted, pantalla por pantalla.</p>
      <div class="feats">{''.join(f'<div class="rise"><h3>{t}</h3><p>{d}</p></div> ' for t, d in alcance)}</div>
    </section>

    <section class="bloque" aria-labelledby="dos">
      <h2 id="dos">Dos maneras de tenerlo</h2>
      <p class="lead">Puede usar AEY Professional tal como está, por suscripción, o pedirnos que diseñemos su sistema desde cero, con licencia perpetua.</p>
      <div class="modos">
        <div class="modo rise"><p class="kicker">Suscripción</p><h3>Use AEY</h3><p>Su empresa se adapta a un sistema ya hecho y probado. Lo configuramos, quitamos o sumamos alguna pantalla, cargamos sus datos y le enseñamos a usarlo.</p><p class="cifra">Desde $299 al mes <small>+ implementación desde $200</small></p></div>
        <div class="modo lic rise"><p class="kicker">Licencia perpetua</p><h3>Diseñado para usted</h3><p>Nos sentamos con usted, entendemos su operación y diseñamos su sistema. Usted paga las horas de trabajo, un arranque y la licencia; después, solo el mantenimiento.</p><p class="cifra">Horas + arranque + licencia <small>Licencia desde $3.500 · capacitación aparte</small></p></div>
      </div>
      {tabla_modos()}
    </section>

    <section class="bloque" aria-labelledby="pant">
      <h2 id="pant">Así se ve</h2>
      <p class="lead">Pantallas reales de AEY, con datos de ejemplo.</p>
    </section>
  </div>
  <div class="galeria" tabindex="0" role="region" aria-label="Pantallas de AEY, desplazable">
    {''.join(f'<figure>{telefono(i, a)}<figcaption><b>{n}</b>{c}</figcaption></figure>' for i, a, n, c in GALERIA[:6])}
  </div>
  <div class="wrap">
    <div class="priceband rise">
      <div><b>¿Conversamos sobre su empresa?</b><span>Le mostramos AEY Professional con datos parecidos a los suyos.</span></div>
      <a class="btn btn-line" href="{wa('Hola AEY, quiero una demostración de AEY Professional.')}" target="_blank" rel="noopener">Agendar una demostración</a>
    </div>'''
    return pagina("professional", "pro", "AEY Professional · Toda su empresa, en una sola intranet",
                  "AEY Professional: AEY Stock y AEY Corporate conectados en una intranet, más soluciones a medida. Por suscripción o con licencia perpetua.", cuerpo)


def precios():
    faq = [("¿Qué es la implementación?", "Configurar el sistema para su empresa, cargar sus productos, usuarios y datos iniciales, y enseñarle a usarlo. Arranca desde $100 en Stock y desde $200 en Corporate y Professional."),
           ("¿Con licencia perpetua el sistema es mío?", "El sistema es parte de AEY y le pertenece a AEY. Usted recibe la licencia para usarlo en su empresa sin plazo ni mensualidad. Sus datos sí son suyos, siempre."),
           ("¿Puedo pasar de suscripción a un sistema a medida?", "Sí. Lo que ya tiene en AEY sirve de punto de partida, y sus datos se mantienen."),
           ("¿Hay permanencia?", "No. La suscripción se paga mes a mes."),
           ("¿Los precios incluyen impuestos?", "No. Son más impuestos de ley.")]
    cuerpo = f'''    <p class="kicker">Precios</p>
    <h1>Tarifas <em>claras.</em></h1>
    <p class="sub">Dos maneras de trabajar con AEY: usar nuestros sistemas por suscripción, con una implementación que arranca baja, o pedir uno diseñado para su empresa, con licencia perpetua.</p>
    <div class="acts">
      <a class="btn btn-line" href="#suscripcion">Suscripción</a>
      <a class="btn btn-outline" href="#licencia">Licencia perpetua a medida</a>
    </div>

    <section class="bloque" id="suscripcion" aria-labelledby="h-sus">
      <p class="kicker">Suscripción</p>
      <h2 id="h-sus">Use AEY tal como está</h2>
      <p class="lead">Su empresa se adapta a un sistema ya hecho. Podemos quitar o sumar alguna pantalla para que le calce, pero no lo diseñamos de cero: le enseñamos a usar AEY.</p>
      <div class="prices cuatro">{''.join(precio_card(k) for k in PRECIOS)}</div>
    </section>

    <section class="bloque" id="licencia" aria-labelledby="h-lic">
      <p class="kicker">Licencia perpetua</p>
      <h2 id="h-lic">Un sistema diseñado para usted</h2>
      <p class="lead">Cuando lo que necesita no es AEY tal como está, lo diseñamos con usted. El sistema es parte de AEY, pero usted tiene la licencia para usarlo en su empresa sin mensualidad, y solo le da mantenimiento.</p>
      <div class="tarifas">{''.join(f'<div class="rise"><h3>{t}</h3><p class="monto">{m}<small>{p}</small></p><p>{d}</p></div>' for t, m, p, d in TARIFAS)}</div>
      <div class="pasos">
        <div><b>1</b><span><strong>Levantamiento.</strong> Entendemos su operación y estimamos las horas.</span></div>
        <div><b>2</b><span><strong>Diseño.</strong> Le mostramos las pantallas antes de construirlas.</span></div>
        <div><b>3</b><span><strong>Construcción.</strong> Avances que usted prueba por etapas.</span></div>
        <div><b>4</b><span><strong>Entrega.</strong> Licencia, capacitación y mantenimiento.</span></div>
      </div>
    </section>

    <section class="bloque" aria-labelledby="h-comp">
      <h2 id="h-comp">Lado a lado</h2>
      {tabla_modos()}
    </section>

    <section class="bloque" aria-labelledby="h-otros">
      <h2 id="h-otros">Otros cargos</h2>
      <div class="extras"><h3>Aparte</h3><ul>
        <li>Desarrollo adicional: $35 la hora.</li>
        <li>Capacitación adicional: $60 por sesión.</li>
        <li>Visitas fuera de Guayaquil, más viáticos.</li>
        <li>Migración de datos complejos: se cotiza aparte.</li>
      </ul></div>
      <p class="fine">Precios en dólares de los Estados Unidos de América, más impuestos de ley. El costo de Google Workspace, si lo tiene, lo paga su empresa.</p>
    </section>

    <section class="faq" aria-label="Preguntas frecuentes"><h2>Preguntas frecuentes</h2>{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)}</section>
    <div class="priceband rise">
      <div><b>Pida su cotización</b><span>Le respondemos por WhatsApp con un número, no con un folleto.</span></div>
      <a class="btn btn-line" href="{wa('Hola AEY, quiero una cotización.')}" target="_blank" rel="noopener">Cotizar por WhatsApp</a>
    </div>'''
    return pagina("precios", "aey", "Precios · AEY Enterprise Solutions",
                  "Precios de AEY: suscripción a AEY Go, Stock, Corporate y Professional con implementación desde $100, o sistemas diseñados a medida con licencia perpetua.", cuerpo)


def nosotros():
    principios = [("Medir primero", "Cada cifra dice qué mide, de qué fecha a qué fecha y de dónde sale. Sin eso, no hay decisión."),
                  ("Diseñar para quien lo usa", "La cajera, la bodega y la gerente ven lo suyo, con botones que dicen lo que hacen."),
                  ("Lo simple, bien hecho", "Pocas pantallas, claras, que su equipo entiende el primer día."),
                  ("Sus datos son suyos", "Viven en la cuenta de Google de su empresa. Si un día se va, se los lleva."),
                  ("Cerca de usted", "Soporte por WhatsApp, en Guayaquil, con nombre y apellido."),
                  ("Crecer por etapas", "Empiece con lo que necesita hoy; el resto se suma cuando haga falta.")]
    cuerpo = f'''    <p class="kicker">Nosotros</p>
    <h1>Somos <em>AEY.</em></h1>
    <p class="sub">AEY Enterprise Management Solutions es The Business Engineering Company: ingeniería aplicada a que su negocio funcione. Diseñamos sistemas de gestión para empresas, emprendimientos y la economía popular y solidaria, desde Guayaquil.</p>

    <section class="fundador rise" aria-labelledby="h-fun">
      <img src="img/christian.jpg" alt="Christian Sandoval Alvarado, fundador de AEY" width="720" height="720">
      <div>
        <p class="kicker">Fundador</p>
        <h2 id="h-fun">Christian Sandoval Alvarado</h2>
        <p>AEY fue fundada por Christian Sandoval Alvarado, que diseña soluciones de gestión para empresas con una mirada transversal: los números, los procesos y las personas que hacen el trabajo todos los días.</p>
        <p>Antes de escribir una sola pantalla, se sienta a entender cómo funciona la operación: qué entra, qué sale, quién decide y dónde se pierde el tiempo. Recién entonces diseña. Así nacen sistemas sobrios, claros y medibles, que se usan en el celular o en la computadora y que crecen con la empresa.</p>
        <blockquote>«Lo que no se mide no se gestiona, y lo que no se gestiona no se controla.»</blockquote>
      </div>
    </section>

    <section class="bloque" aria-labelledby="h-hac">
      <h2 id="h-hac">Lo que hacemos</h2>
      <div class="modulos">
        <a class="mod stock rise" href="stock.html"><span class="tag">Sistemas listos</span><h3>Stock, Corporate y Go</h3><p>Inventario, intranet y ventas desde el celular, por suscripción.</p></a>
        <a class="mod con rise" href="professional.html"><span class="tag">AEY Professional</span><h3>Su intranet</h3><p>Stock y Corporate conectados, con lo que su empresa necesite.</p></a>
        <a class="mod med rise" href="precios.html#licencia"><span class="tag">A medida</span><h3>Su propio sistema</h3><p>Diseñado para su operación, con licencia perpetua.</p></a>
      </div>
    </section>

    <section class="bloque" aria-labelledby="h-pri">
      <h2 id="h-pri">Cómo pensamos</h2>
      <div class="feats">{''.join(f'<div class="rise"><h3>{t}</h3><p>{d}</p></div>' for t, d in principios)}</div>
    </section>

    <section class="bloque gye rise" aria-label="Hecho en Guayaquil">
      {stk('sello-guayaquil', 'sello-gye')}
      <div><h2>Hecho en Guayaquil.</h2><p>Aquí diseñamos, aquí damos soporte y aquí nos encuentra.</p></div>
      {stk('bandera-guayaquil', 'band-gye')}
    </section>

    <div class="priceband rise">
      <div><b>Hablemos de su negocio</b><span>Cuéntenos qué quiere ordenar y le decimos cómo.</span></div>
      <a class="btn btn-line" href="{wa('Hola AEY, quiero conversar sobre mi empresa.')}" target="_blank" rel="noopener">Escribir por WhatsApp</a>
    </div>'''
    return pagina("nosotros", "aey", "Nosotros · AEY Enterprise Solutions",
                  "AEY, The Business Engineering Company, fundada en Guayaquil por Christian Sandoval Alvarado: sistemas de gestión para empresas y emprendimientos.", cuerpo)


def inicio():
    L = LINEAS
    cuerpo = f'''{cabecera('index', 'float')}
<main id="main">
<section class="hero">
  <div class="wrap">
    <div class="hero-txt">
    <p class="tag">Engineering Business Success.</p>
    <h1>Somos sus aliados para la gestión de su <span class="sticker">negocio.</span></h1>
    <p>Sistemas que ordenan su inventario, su empresa y sus ventas. Hechos en Guayaquil para crecer con usted.</p>
    <div class="acts">
      <a class="btn btn-white" href="#soluciones">Ver soluciones</a>
      <a class="btn btn-turq" href="{wa('Hola AEY, quiero agendar una demostración.')}" target="_blank" rel="noopener">Agendar una demostración</a>
    </div>
    </div>
    <div class="hero-vis">
      {telefono('corp-portada', 'AEY Corporate en el celular: ventas del mes y mensaje de Gerencia', 'ph1')}
      {telefono('stock-inicio', 'AEY Stock en el celular: valor en bodega y productos por atender', 'ph2')}
      {stk('sello-guayaquil', 'hv-sello')}{stk('bandera-guayaquil', 'hv-band')}{stk('grafica', 'hv-graf')}
    </div>
  </div>
</section>

<section class="manifesto">
  <div class="wrap rise">
    <ul class="dolores" aria-label="Lo que resolvemos">
      <li class="d1"><i class="s"></i><b>Inventario en hojas sueltas</b><span>Nadie sabe cuánto hay ni dónde está.</span></li>
      <li class="d2"><i class="c"></i><b>Comunicados que nadie leyó</b><span>Gerencia escribe y no sabe quién se enteró.</span></li>
      <li class="d3"><i class="s"></i><b>Productos que vencen en bodega</b><span>El aviso llega cuando ya no hay remedio.</span></li>
      <li class="d4"><i class="g"></i><b>La caja que no cuadra</b><span>Ventas anotadas en un cuaderno, al final del día.</span></li>
    </ul>
    <p class="kicker">Quiénes somos</p>
    <h2>Ordenamos.<br>Medimos.<br>Anticipamos.<em>Crecemos con usted.</em></h2>
    <p>Sistemas de gestión para empresas, emprendimientos y la economía popular y solidaria. AEY es The Business Engineering Company: ingeniería aplicada a que su negocio funcione.</p>
  </div>
</section>

<section class="section soft" id="soluciones">
  <div class="wrap">
    <p class="kicker">Soluciones</p>
    <h2>Una familia, tres soluciones</h2>
    <div class="chips" role="group" aria-label="Filtrar soluciones">
      <button class="chip" type="button" data-filtro="todas" aria-pressed="true">Todas</button>
      <button class="chip" type="button" data-filtro="empresas" aria-pressed="false">Empresas</button>
      <button class="chip" type="button" data-filtro="emprendimientos" aria-pressed="false">Emprendimientos</button>
    </div>
    <div class="cards">
      {tarjeta('stock', L['stock'])}
      {tarjeta('corporate', L['corporate'])}
      {tarjeta('go', L['go'])}
    </div>
  </div>
</section>

<section class="section" id="como">
  <div class="wrap">
    <div class="how-head">
      <div><p class="kicker">Cómo trabajamos</p><h2><span class="sticker">Tres pasos</span> para empezar bien.{stk("destello", "dest-h2")}</h2></div>
      <img src="img/oficina.jpg" alt="Equipo reunido revisando documentos" loading="lazy" width="1600" height="900">
    </div>
    <div class="steps">
      <div class="step rise"><div class="n">1</div><h3>Conversamos</h3><p>Entendemos su operación: qué vende, cómo lo almacena y dónde pierde tiempo.</p></div>
      <div class="step rise"><div class="n">2</div><h3>Implementamos</h3><p>Configuramos el sistema, cargamos sus datos y capacitamos a su equipo.</p></div>
      <div class="step rise"><div class="n">3</div><h3>Lo acompañamos</h3><p>Soporte por WhatsApp y correo, y actualizaciones del sistema.</p></div>
    </div>
    <p class="note">Su información vive en la cuenta de Google de su empresa. Sus datos son suyos.</p>
  </div>
</section>

<section class="section pro-band" id="professional">
  <div class="wrap">
    <div class="pro-txt">
      <p class="kicker">AEY Professional</p>
      <h2>Toda su empresa, <em>en una sola intranet.</em></h2>
      <p>Stock y Corporate conectados: lo que entra a bodega llega a Administración, Gerencia ve las cifras del día y cada cargo trabaja en lo suyo. Y si su empresa necesita algo que no está en la línea AEY, lo diseñamos solo para usted.</p>
      <div class="acts"><a class="btn btn-turq" href="professional.html">Conocer AEY Professional</a><a class="btn btn-ghost" href="precios.html#licencia">Sistemas a medida</a></div>
    </div>
    {maqueta("corp-escritorio", "Portada de AEY Corporate en la computadora: ventas del mes, mensaje de Gerencia y cierres por revisar", "intranet.aey · portada", "stock-inicio", "AEY Stock en el celular: valor en bodega y productos por atender")}
  </div>
</section>

<section class="section" id="pantallas">
  <div class="wrap">
    <p class="kicker">Así se ve</p>
    <h2>Pantallas claras, <span class="marcado">en el celular{stk("circulo", "ronda")}</span> y en la computadora</h2>
    <p class="lead">Lo que necesita a la vista, botones que dicen lo que hacen y cada cifra con su fecha. Datos de ejemplo.</p>
  </div>
  <div class="galeria" tabindex="0" role="region" aria-label="Pantallas de los sistemas AEY, desplazable">
    {''.join(f'<figure>{telefono(i, a)}<figcaption><b>{n}</b>{c}</figcaption></figure>' for i, a, n, c in GALERIA)}
  </div>
</section>

<section class="section soft" id="precios">
  <div class="wrap">
    <p class="kicker">Precios</p>
    <h2>Precios <span class="marcado">claros{stk("circulo", "ronda")}</span></h2>
    <p class="lead">Use AEY tal como está, con una suscripción mensual y una implementación que arranca baja. O pida un sistema diseñado para su empresa, con licencia perpetua.</p>
    <div class="prices cuatro">
      {''.join(precio_card(k) for k in ("go", "stock", "corporate", "professional"))}
    </div>
    <a class="medida rise" href="precios.html#licencia"><span><b>¿Quiere un sistema hecho para su empresa?</b> Lo diseñamos con usted: horas de trabajo, un costo de arranque y una licencia perpetua. Sin mensualidad, solo mantenimiento.</span><span class="btn btn-turq">Ver tarifas a medida</span></a>
    <p class="fine">Precios en dólares de los Estados Unidos de América, más impuestos de ley. Detalle completo en <a href="precios.html">Precios</a>.</p>
  </div>
</section>

<section class="section" id="nosotros">
  <div class="wrap quien">
    <img src="img/christian.jpg" alt="Christian Sandoval Alvarado, fundador de AEY" width="720" height="720" loading="lazy">
    <div>
      <p class="kicker">Nosotros</p>
      <blockquote>«Lo que no se mide no se gestiona, y lo que no se gestiona no se controla.»</blockquote>
      <p class="firma"><b>Christian Sandoval Alvarado</b> · Fundador de AEY</p>
      <a class="btn btn-navy" href="nosotros.html">Conozca AEY</a>
    </div>
  </div>
</section>

<section class="contact" id="contacto">
  <div class="wrap">
    <div>
      <h2>Hablemos de su negocio.</h2>{stk("flecha", "flecha-form")}
      <p class="sub">¿Listo para experimentar la diferencia?</p>
      <div class="acts">
        <a class="btn btn-wa" href="{wa()}" target="_blank" rel="noopener">{ICON['wa']}Escribir por WhatsApp</a>
        <a class="btn btn-turq" href="{wa('Hola AEY, quiero agendar una demostración.')}" target="_blank" rel="noopener">Agendar una demostración</a>
      </div>
    </div>
    <form class="lead" novalidate>
      {stk("en-orden", "orden-form")}
      <h3>Le escribimos nosotros</h3>
      <label>Nombre<input name="nombre" autocomplete="name" required maxlength="80"></label>
      <label>Empresa o negocio<input name="empresa" autocomplete="organization" maxlength="100"></label>
      <label>WhatsApp o correo<input name="contacto" autocomplete="tel" required maxlength="100" inputmode="text"></label>
      <label>¿Qué le interesa?<select name="solucion"><option>AEY Stock</option><option>AEY Corporate</option><option>AEY Go</option><option>AEY Professional</option><option>Un sistema a medida</option><option>Aún no sé</option></select></label>
      <label>Cuéntenos de su negocio<textarea name="mensaje" maxlength="1000"></textarea></label>
      <input class="hp" name="sitio" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn btn-navy" type="submit">Enviar mis datos</button>
      <p class="ok" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>
</main>
{pie('index')}'''
    return documento("index", "AEY Enterprise Solutions · The Business Engineering Company",
                     "Sistemas de gestión para empresas y emprendimientos en Guayaquil: AEY Stock (inventario), AEY Corporate (intranet) y AEY Go (ventas desde el celular).",
                     cuerpo)


def linea(clave):
    l = LINEAS[clave]
    otras = [k for k in LINEAS if k != clave]
    clase_otra = {"stock": "o-stock", "corporate": "o-corp", "go": "o-lite"}
    feats = "".join(f'<div class="rise"><h3>{t}</h3><p>{d}</p></div>' for t, d in l["feats"])
    faq = "".join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in l["faq"])
    cuerpo = f'''{cabecera(clave, 'light', 'btn-' + l['clase'])}
<main id="main" class="line {l['clase']}">
  <div class="wrap">
    <p class="kicker">{l['nombre']}</p>
    <h1>{l['lema_html']}</h1>
    <p class="sub">{l['sub']}</p>
    <div class="acts">
      <a class="btn btn-line" href="{wa(l['cta_msg'])}" target="_blank" rel="noopener">{l['cta']}</a>
      <a class="btn btn-outline" href="{wa('Hola AEY, quiero una demostración de ' + l['nombre'] + '.')}" target="_blank" rel="noopener">Agendar una demostración</a>
    </div>
    {maqueta(*l['capturas'])}
    <div class="feats">{feats}</div>
    <div class="priceband rise">
      <div><b>{l['precio']}</b><span>{l['precio_det']} Más impuestos de ley.</span></div>
      <a class="btn btn-line" href="{wa(l['precio_msg'])}" target="_blank" rel="noopener">{l['precio_cta']}</a>
    </div>
    <section class="faq" aria-label="Preguntas frecuentes"><h2>Preguntas frecuentes</h2>{faq}</section>
    <div class="others"><span>Otras soluciones:</span>{''.join(f'<a class="btn {clase_otra[k]}" href="{k}.html">{LINEAS[k]["nombre"]}</a>' for k in otras)}<a class="btn btn-outline" href="index.html#precios">Ver todos los precios</a></div>
  </div>
</main>
{pie(clave)}'''
    return documento(clave, f"{l['nombre']} · {l['lema']}", l["sub"], cuerpo, "#fbf8f3")


if __name__ == "__main__":
    (AQUI / "index.html").write_text(inicio(), encoding="utf-8")
    for k in LINEAS:
        (AQUI / f"{k}.html").write_text(linea(k), encoding="utf-8")
    for nombre, f in (("professional", professional), ("precios", precios), ("nosotros", nosotros)):
        (AQUI / f"{nombre}.html").write_text(f(), encoding="utf-8")
    print("Listo: index, stock, corporate, go, professional, precios, nosotros")
