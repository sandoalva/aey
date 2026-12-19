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
                  precio_det="Implementación desde $450 · o licencia perpetua desde $3.500, con mantenimiento anual opcional del 20 %.",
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
                      precio_det="Implementación desde $1.200 · o licencia perpetua desde $7.500, con mantenimiento anual opcional del 20 %.",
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
                 precio_cta="Empezar con Go", precio_msg="Hola AEY, quiero empezar con AEY Go ($19 al mes).",
                 faq=[("¿Necesito computadora?", "No. AEY Go funciona en el celular; si tiene computadora, también la puede usar."),
                      ("¿Hay contrato de permanencia?", "No. Se paga mes a mes y puede dejarlo cuando quiera."),
                      ("¿Y si mi negocio crece?", "Pasa a AEY Stock con sus datos, sin empezar de cero.")]),
}

NAV = [("Soluciones", "index.html#soluciones", "grid"), ("Precios", "index.html#precios", "tag"),
       ("Cómo trabajamos", "index.html#como", "steps"), ("Contacto", "index.html#contacto", "wa")]


def cabecera(pagina, clase="", boton="btn-hot"):
    en_inicio = pagina == "index"
    enlaces = "".join(f'<a href="{h[10:] if en_inicio else h}">{t}</a>' for t, h, _ in NAV)
    wa_cls = ' class="wa"'
    isla = "".join(
        f'<a href="{(h[10:] if en_inicio else h)}"{wa_cls if i == "wa" else ""}>{ICON[i]}<span>{t.split()[0]}</span></a>'
        for t, h, i in ([("Inicio", "index.html#top", "home")] if not en_inicio else []) + NAV)
    return f'''<a class="skip" href="#main">Saltar al contenido</a>
<header class="top {clase}" id="top">
  <div class="wrap">
    <a class="brand" href="{'#top' if en_inicio else 'index.html'}" aria-label="AEY Enterprise Solutions, inicio"><b>AEY</b><span>Enterprise Solutions</span></a>
    <nav aria-label="Principal">{enlaces}<a class="btn {boton}" href="{wa('Hola AEY, quiero una cotización.')}" target="_blank" rel="noopener">Cotizar</a></nav>
  </div>
</header>
<nav class="island" aria-label="Menú">{isla}</nav>'''


def pie(pagina):
    pre = "" if pagina == "index" else "index.html"
    return f'''<footer class="foot">
  <div class="wrap">
    <nav class="links" aria-label="Pie">
      <a href="{pre}#soluciones">Soluciones</a><a href="stock.html">AEY Stock</a><a href="corporate.html">AEY Corporate</a><a href="go.html">AEY Go</a><a href="{pre}#precios">Precios</a><a href="{pre}#contacto">Contacto</a>
    </nav>
    <div class="mid">
      <a class="mark" href="{pre or '#top'}" aria-label="AEY, inicio"><span class="sq">AEY</span><span class="txt">The<br>Business<br>Engineering<br>Company.</span></a>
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


def inicio():
    L = LINEAS
    cuerpo = f'''{cabecera('index', 'float')}
<main id="main">
<section class="hero">
  <div class="wrap">
    <p class="tag">Engineering Business Success.</p>
    <h1>Somos sus aliados para la gestión de su <span class="sticker">negocio.</span></h1>
    <p>Sistemas que ordenan su inventario, su empresa y sus ventas. Hechos en Guayaquil para crecer con usted.</p>
    <div class="acts">
      <a class="btn btn-white" href="#soluciones">Ver soluciones</a>
      <a class="btn btn-turq" href="{wa('Hola AEY, quiero agendar una demostración.')}" target="_blank" rel="noopener">Agendar una demostración</a>
    </div>
  </div>
  <div class="hero-stk">{stk('sello-guayaquil', 'sello')}{stk('grafica', 'graf')}{stk('bandera-guayaquil', 'band')}</div>
  <div class="chat">
    <a class="btn btn-white" href="{wa('Hola AEY, quiero conversar sobre mi empresa.')}" target="_blank" rel="noopener">Conversemos sobre su empresa</a>
    <a class="circle-wa" href="{wa()}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp">{ICON['wa']}</a>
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

<section class="section soft" id="precios">
  <div class="wrap">
    <p class="kicker">Precios</p>
    <h2>Precios <span class="marcado">claros{stk("circulo", "ronda")}</span></h2>
    <div class="toggle" role="group" aria-label="Forma de pago">
      <button type="button" data-plan="mes" aria-pressed="true">Suscripción</button>
      <button type="button" data-plan="licencia" aria-pressed="false">Licencia perpetua</button>
    </div>
    <div class="prices">
      <article class="price lite rise">
        <div class="head">Go{stk("celular-go", "en-head")}</div>
        <div class="body">
          <p class="from">Para empezar</p>
          <p class="amt">$19</p><p class="per">al mes</p>
          <p class="det" data-mes="Sin costo de implementación. Se activa en minutos." data-licencia="AEY Go se ofrece solo por suscripción: sin implementación ni permanencia.">Sin costo de implementación. Se activa en minutos.</p>
          <a class="btn btn-navy" href="go.html">Empezar con Go</a>
        </div>
      </article>
      <article class="price stock rise">
        <div class="head">Stock{stk("caja-stock", "en-head")}</div>
        <div class="body">
          <p class="from">Desde</p>
          <p class="amt" data-mes="$89" data-licencia="$3.500">$89</p><p class="per" data-mes="al mes por sede" data-licencia="pago único">al mes por sede</p>
          <p class="det" data-mes="+ implementación desde $450." data-licencia="Mantenimiento anual opcional del 20 % ($700). El sistema sigue funcionando aunque no lo renueve.">+ implementación desde $450.</p>
          <a class="btn btn-navy" href="{wa(L['stock']['precio_msg'])}" target="_blank" rel="noopener">Cotizar Stock</a>
        </div>
      </article>
      <article class="price corp rise">
        <div class="head">Corporate{stk("organigrama-corporate", "en-head")}</div>
        <div class="body">
          <p class="from">Desde</p>
          <p class="amt" data-mes="$249" data-licencia="$7.500">$249</p><p class="per" data-mes="al mes" data-licencia="pago único">al mes</p>
          <p class="det" data-mes="+ implementación desde $1.200." data-licencia="Mantenimiento anual opcional del 20 % ($1.500). El sistema sigue funcionando aunque no lo renueve.">+ implementación desde $1.200.</p>
          <a class="btn btn-navy" href="{wa(L['corporate']['precio_msg'])}" target="_blank" rel="noopener">Cotizar Corporate</a>
        </div>
      </article>
    </div>
    <div class="extras rise">
      <h3>Otros cargos</h3>
      <ul>
        <li>Desarrollo a medida: $35 la hora.</li>
        <li>Capacitación adicional: $60 por sesión.</li>
        <li>Visitas fuera de Guayaquil, más viáticos.</li>
        <li>Migración de datos complejos: se cotiza aparte.</li>
      </ul>
    </div>
    <p class="fine">Precios en dólares de los Estados Unidos de América, más impuestos de ley. Con licencia perpetua, el sistema sigue funcionando aunque no renueve el mantenimiento. El costo de Google Workspace, si lo tiene, lo paga su empresa.</p>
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
      <label>¿Qué le interesa?<select name="solucion"><option>AEY Stock</option><option>AEY Corporate</option><option>AEY Go</option><option>Aún no sé</option></select></label>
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
    <div class="shot"><img src="img/{l['foto']}.jpg" alt="" width="1600" height="900"></div>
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
    print("Listo: index, stock, corporate, go")
