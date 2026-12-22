#!/usr/bin/env python3
"""Arma las páginas del sitio de AEY con una sola cabecera y un solo pie.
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
                  feats=[("Stock por bodega, percha y piso", "Cada producto con sus lotes y su estado: disponible, por agotarse o agotado."),
                         ("Semáforo de caducidad", "Al despachar sale primero lo que vence antes."),
                         ("Kárdex de cada producto", "Entrada, salida, saldo y quién lo hizo. En Excel y PDF."),
                         ("Despachos con comprobante", "A cada área o punto de venta, en tránsito hasta que lo reciben."),
                         ("Reponer", "Mínimos calculados con el consumo real y prioridad A, B y C."),
                         ("Informes", "Valor de bodega, rotación, sin movimiento y por vencer, siempre con su periodo.")],
                  precio="Próximamente",
                  precio_det="Estamos terminando AEY Stock. Escríbanos y le avisamos por WhatsApp apenas esté listo.",
                  capturas=("stock-escritorio", "Pantalla de AEY Stock en la computadora: valor en bodega, productos bajo mínimo y movimientos del día", "stock-inicio", "AEY Stock en el celular: valor en bodega y productos por atender"),
                  precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale AEY Stock.",
                  faq=[("¿Sirve si tengo varias sedes?", "Sí. El plan Base ordena una sede; el plan Pro maneja varias, cada una con sus bodegas y el total de la empresa."),
                       ("¿Puedo cargar lo que ya tengo en Excel?", "Sí. En la implementación cargamos sus productos y existencias. Si los datos están muy desordenados, la migración se cotiza aparte."),
                       ("¿Qué pasa con mis datos?", "Viven en la cuenta de Google de su empresa. Son suyos, aunque deje de usar el sistema.")]),
    "corporate": dict(nombre="AEY Corporate", clase="corp", foto="oficina", badge="Para gerencia",
                      lema="La empresa, en orden.", lema_html="La empresa, <em>en orden.</em>",
                      corto="ERP corporativo: accesos por cargo, documentos y manuales, mensajes de Gerencia con confirmación de lectura, finanzas, cierres y pendientes.",
                      sub="El ERP corporativo de su empresa: cada cargo ve lo suyo, Gerencia se comunica con todos y los pendientes no se pierden.",
                      cta="Quiero AEY Corporate", cta_msg="Hola AEY, quiero el ERP AEY Corporate.",
                      feats=[("Portada por cargo", "Cada persona entra y ve lo que le toca hacer hoy."),
                             ("Documentos y manuales", "La versión vigente, en un solo lugar."),
                             ("Mensajes de Gerencia", "Con confirmación de lectura: sabe quién se enteró."),
                             ("Finanzas y cierres", "Cierres diarios y cifras del mes, ordenados."),
                             ("Pendientes", "Con semáforo, para que nada quede olvidado."),
                             ("A su medida", "Áreas, cargos y permisos los ajusta su empresa.")],
                      precio="Próximamente",
                      precio_det="Estamos terminando AEY Corporate. Escríbanos y le avisamos por WhatsApp apenas esté listo.",
                      capturas=("corp-escritorio", "Portada de AEY Corporate en la computadora: ventas del mes, mensaje de Gerencia, pendientes y cierres por revisar", "corp-portada", "AEY Corporate en el celular: ventas del mes y mensaje de Gerencia"),
                      precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale AEY Corporate.",
                      faq=[("¿Cuándo sale?", "Próximamente. Escríbanos por WhatsApp y le avisamos apenas esté listo."),
                           ("¿Se conecta con AEY Stock?", "Sí. Las compras y facturas de bodega pasan a Administración para su seguimiento y pago."),
                           ("¿Reemplaza a mi sistema contable?", "No. Corporate ordena la gestión interna y da seguimiento; la facturación electrónica y la contabilidad oficial siguen en su sistema actual.")]),
    "go": dict(nombre="AEY Go", clase="lite", foto="tienda", badge="Para la EPS",
                 lema="Lo simple, bien hecho.", lema_html="Lo simple, <em>bien hecho.</em>",
                 corto="Ventas y stock desde el celular para la economía popular y solidaria, tiendas y emprendimientos.",
                 sub="Ventas y stock desde el celular para tiendas, emprendimientos y la economía popular y solidaria.",
                 cta="Avíseme cuando salga", cta_msg="Hola AEY, quiero saber cuándo sale AEY Go.",
                 feats=[("Vender en segundos", "Registre cada venta desde el celular."),
                        ("Stock al día", "Se descuenta solo con cada venta."),
                        ("Por reponer", "Le avisa qué se está acabando."),
                        ("Caja del día", "Cuánto vendió hoy, sin sumar a mano."),
                        ("Compras", "Anote lo que compra y a quién."),
                        ("Hecho para el celular", "Sin computadora ni instalaciones.")],
                 precio="$19 al mes", precio_det="Llega en el segundo trimestre de 2027. Al lanzamiento: dos meses de prueba, sin costo de implementación.",
                 capturas=("go-escritorio", "AEY Go en la computadora: productos a la izquierda y la venta por cobrar a la derecha", "go-vender", "AEY Go en el celular: nueva venta con productos y botón Cobrar"),
                 precio_cta="Avíseme cuando salga", precio_msg="Hola AEY, quiero saber cuándo sale AEY Go.",
                 faq=[("¿Necesito computadora?", "No. AEY Go funciona en el celular; si tiene computadora, también la puede usar."),
                      ("¿Hay contrato de permanencia?", "No. Se paga mes a mes y puede dejarlo cuando quiera."),
                      ("¿Y si mi negocio crece?", "Pasa a AEY Stock con sus datos, sin empezar de cero.")]),
}

# Equipos: mockups de Canva con la captura ya puesta, fondo transparente (img/equipos/).
# Tamaños de cada tipo de render (ancho, alto) para reservar espacio y evitar saltos.
TAM = {"laptop": (1400, 1389), "monitor": (1400, 1368), "tel": (620, 1267), "tel-angulo": (800, 997)}
SISTEMA = {"stock-inicio": "stock", "stock-escritorio": "stock", "corp-portada": "corp", "corp-escritorio": "corp",
           "go-main": "go", "go-vender": "go", "go-escritorio": "go", "pro-inicio": "pro", "pro-escritorio": "pro"}
EQUIPO = {"corp-escritorio": "monitor", "pro-escritorio": "monitor"}  # el resto, portátil


def _equipo(clase, archivo, tipo, alt):
    w, h = TAM[tipo]
    return f'<figure class="{clase}"><img src="img/equipos/{archivo}.webp" alt="{alt}" width="{w}" height="{h}" loading="lazy"></figure>'


def telefono(img, alt, clase="", tipo="tel"):
    """iPhone con la captura del sistema (de frente, o inclinado en las maquetas)."""
    return _equipo(f"phone {tipo} {clase}".strip(), f"{SISTEMA[img]}-{tipo}", tipo, alt)


def computadora(img, alt):
    tipo = EQUIPO.get(img, "laptop")
    return _equipo(f"equipo {tipo}", f"{SISTEMA[img]}-{tipo}", tipo, alt)


def maqueta(esc, alt_esc, tel, alt_tel):
    return f'<div class="mock rise">{computadora(esc, alt_esc)}{telefono(tel, alt_tel, tipo="tel-angulo")}</div>'


def charm(nombre, clase="charm"):
    return f'<img class="{clase}" src="charms/{nombre}.svg" alt="" width="140" height="145" loading="lazy">'


def stk(nombre, clase, alt=""):
    """Sticker o doodle de stickers/: en línea si lleva texto (usa la letra de la página), si no como imagen."""
    if nombre == "sello-guayaquil":
        svg = open(f"stickers/{nombre}.svg", encoding="utf-8").read().replace('role="img" aria-label="Hecho en Guayaquil"', 'aria-hidden="true"')
        return f'<span class="stk {clase}">{svg}</span>'
    return f'<img class="stk {clase}" src="stickers/{nombre}.svg" alt="{alt}" width="160" height="160" loading="lazy">'


STK_LINEA = {"stock": "caja-stock", "corporate": "organigrama-corporate", "go": "celular-go"}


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

# Serie Home, por suscripción, y la entrada a Professional. (cabecera, clase, sticker, desde, monto, periodo, detalle, botón, enlace)
PRECIOS = {
    "go": ("Go", "lite", "celular-go", "Llega en Q2 2027", "$19", "al mes", "Al lanzamiento: dos meses de prueba, sin costo de implementación.", "Avíseme cuando salga", wa("Hola AEY, quiero saber cuándo sale AEY Go.")),
    "stock": ("Stock", "stock", "caja-stock", "Inventario por lotes", "Próximamente", "precio al lanzamiento", "Stock por bodega y percha, caducidades, kárdex, despachos y reposición.", "Avíseme cuando salga", wa("Hola AEY, quiero saber cuándo sale AEY Stock.")),
    "corporate": ("Corporate", "corp", "organigrama-corporate", "ERP corporativo", "Próximamente", "precio al lanzamiento", "Accesos por cargo, documentos, mensajes de Gerencia, cierres y pendientes.", "Avíseme cuando salga", wa("Hola AEY, quiero saber cuándo sale AEY Corporate.")),
    "professional": ("Professional", "pro", "grafica", "Próximamente · licencia perpetua", "$3.500", "pago único o en cuotas", "+ arranque desde $250 y horas a $35. Sin suscripción.", "Conocer Professional", "professional.html"),
}

# Planes de Corporate (brief): nombre, mensualidad, implementación, alcance.
# Mientras Corporate esté «próximamente», la web muestra planes y funciones sin montos.
PLANES_CORP = [("Lite", "$29", "$100", "5 usuarios · 1 sede"), ("Pro", "$79", "$200", "15 usuarios · 3 sedes"), ("Frontier", "desde $149", "desde $350", "Según su empresa")]
# Para quién es cada plan de Corporate y qué incluye (S = incluido, "" = no incluido; otro texto = alcance)
PARA_CORP = [("Lite", "El negocio con su primer equipo: un local, el dueño y hasta 4 personas."),
             ("Pro", "La empresa con áreas y sucursales: hasta 3 sedes y 15 personas que se coordinan."),
             ("Frontier", "El grupo de empresas: muchas sedes, directorio y control de cada movimiento.")]
FUNC_CORP = [
    ("Comunicación y documentos", [
        ("Portada por cargo, con fotos de la empresa", "S", "S", "S"),
        ("Mensajes de Gerencia con «Enterado», por cargo y con archivos", "S", "S", "S"),
        ("Manuales y documentos por cargo, siempre la versión vigente", "S", "S", "S"),
        ("Directorio de la empresa", "S", "S", "S"),
        ("Memorandos y cartas numerados, con firma interna", "", "S", "S"),
        ("Organigrama y mapas de procesos", "", "S", "S"),
        ("Control de documentos: versiones, aprobación y difusión con acta", "", "", "S")]),
    ("Caja y finanzas", [
        ("Cierre diario por forma de pago", "1 caja", "Por sede", "Por sede y empresa"),
        ("Caja chica y vales", "S", "S", "S"),
        ("Facturas por pagar, con el XML del SRI", "S", "S", "S"),
        ("Cuentas por cobrar: antigüedad y gestiones", "S", "S", "S"),
        ("Calendario de obligaciones: impuestos, IESS, permisos y seguros", "S", "S", "S"),
        ("Finanzas del mes: ventas, gastos, por cobrar y por pagar", "S", "S", "S"),
        ("Comprobantes de egreso e impresión de cheques", "", "S", "S"),
        ("Crédito con proveedores: cupo y vencimientos", "", "S", "S"),
        ("Contratos con clientes y su vigencia", "", "S", "S"),
        ("Análisis financiero: punto de equilibrio, liquidez y flujo de caja", "", "S", "S"),
        ("Control del gasto por cuenta", "", "S", "S"),
        ("Activos de la empresa: custodio, mantenimiento y etiquetas", "", "S", "S")]),
    ("Personal", [
        ("Fichas y documentos del personal, con vencimientos", "S", "S", "S"),
        ("Nómina y roles de pago", "S", "S", "S"),
        ("Asistencia: atrasos, faltas, vacaciones y horas extra", "", "S", "S"),
        ("Solicitudes del personal: vacaciones y permisos", "", "S", "S")]),
    ("Gestión y control", [
        ("Pendientes con semáforo y recordatorios", "S", "S", "S"),
        ("Imprimibles en PDF", "S", "Con su logo", "Con su logo"),
        ("Cargos y permisos", "3 cargos", "Los que necesite", "Con organigrama"),
        ("Sedes", "1", "Hasta 3, comparadas", "Según uso"),
        ("Aprobaciones de cierres, gastos y compras", "", "Un nivel", "Varios niveles"),
        ("Tablero de tareas por proyecto", "", "S", "S"),
        ("Metas e indicadores por sede", "", "S", "S"),
        ("Reporte semanal para la dirección, por correo", "", "S", "S"),
        ("Encuesta de clientes: de dónde llegan", "", "S", "S"),
        ("Mejora continua: quejas, hallazgos y acciones", "", "", "S"),
        ("Registro de auditoría: quién hizo qué y cuándo", "", "", "S")]),
    ("Accionistas y grupo", [
        ("Accionistas: participaciones, juntas, actas y dividendos", "", "S", "S"),
        ("Informes para accionistas y directorio", "", "", "S"),
        ("Varias empresas y consolidado del grupo", "", "", "S")]),
    ("Conexiones y servicio", [
        ("Conexión con AEY Stock, con una sola cuenta", "", "S", "S"),
        ("Importar ventas desde Excel y exportar a Google Sheets", "", "S", "S"),
        ("Conexión con otros sistemas", "", "", "S"),
        ("Usuarios", "5", "15", "Según uso"),
        ("Soporte", "WhatsApp, horario laboral", "Prioritario", "Responsable asignado")])]


def celda_corp(v):
    if v == "S":
        return '<td><span class="si" aria-hidden="true"></span><span class="sr">Incluido</span></td>'
    return f'<td>{v}</td>' if v else '<td><span class="no" aria-hidden="true">—</span><span class="sr">No incluido</span></td>'


# Planes de Stock (sin cifras en la web): plan, para quién, alcance
PARA_STOCK = [("Base", "La bodega que quiere orden: lotes, caducidades, kárdex, despachos y reposición.", "1 sede · hasta 300 productos"),
              ("Pro", "La operación que decide en equipo: suma S&OP, inspección de bodegas y proveedores ISO.", "Una o varias sedes")]
FUNC_STOCK = [(g, [(f, "S", "S") for f in fs]) for g, fs in [
    ("Inventario", ["Stock por bodega, percha y piso, con lotes", "Semáforo de caducidad: sale primero lo que vence antes", "Productos con o sin caducidad",
                    "Kárdex de cada producto, en Excel y PDF", "Cuarentena de lotes vencidos o dañados", "Catálogo con SKU automático"]),
    ("Movimientos", ["Ingresos por factura, guía o sin documento", "Recepción contra el pedido: aptas, dañadas y faltantes", "Despachos con comprobante y recepción",
                     "Pedidos de las áreas", "Traslados, egresos y bajas", "Devoluciones a bodega"]),
    ("Reposición y compras", ["Reponer: mínimos calculados con el consumo real", "Prioridad A, B y C", "Pedido de compra por proveedor, con seguimiento", "Proveedores"]),
    ("Control e informes", ["Cuadre de bodega con aprobación", "Informes: valor, rotación, sin movimiento, consumo y por vencer", "Aviso diario por correo",
                            "Cargos, permisos y registro de auditoría", "Celular y computadora", "Conexión con AEY Corporate"])]] + [
    ("Solo en Pro", [(f, "", "S") for f in ["Deliberación S&OP, con acta en PDF", "Inspección de bodegas", "Matriz ISO 9001 de proveedores", "Varias sedes"]])]
FUERA_STOCK = "Despacho fraccionado, aduana de retenidos, cadena de frío, autorizaciones de Dirección Técnica, consumo traducido a pruebas y membretes por documento"


def planes(clave):
    """Planes y tabla de funciones de un producto, sin montos mientras esté «próximamente»."""
    if clave == "corporate":
        tarjetas = [(n, para, a) for (n, para), (_, _, _, a) in zip(PARA_CORP, PLANES_CORP)]
        h2, func, pie = 'Tres planes. <span class="gris">Cada uno, para un tamaño de empresa.</span>', FUNC_CORP, ""
    else:
        tarjetas, func = PARA_STOCK, FUNC_STOCK
        h2 = 'Base o Pro. <span class="gris">Lo demás, a medida.</span>'
        pie = f'<p class="fino a-medida"><b>A medida, en la serie Professional:</b> {FUERA_STOCK.lower()[0] + FUERA_STOCK[1:]}.</p>'
    cols = [n for n, _, _ in tarjetas]
    cards = "".join(panel(plogo_plan(clave, n, n == "Pro"), para, f'<p class="alcance">{a}</p>', "plan") for n, para, a in tarjetas)
    filas = "".join(f'<tr class="grupo"><th scope="rowgroup" colspan="{len(cols) + 1}">{g}</th></tr>'
                    + "".join(f'<tr><th scope="row">{f}</th>{"".join(celda_corp(v) for v in vals)}</tr>' for f, *vals in fs)
                    for g, fs in func)
    return f'''<div class="titulo planes-t">{tag('Planes')}<h2>{h2}</h2></div>
    <div class="tres planes-{len(cols)}">{cards}</div>
    <div class="tabla funciones rise"><table>
      <caption>Qué incluye cada plan de {LINEAS[clave]['nombre']}</caption>
      <thead><tr><th scope="col">Función</th>{"".join(f'<th scope="col">{c}</th>' for c in cols)}</tr></thead>
      <tbody>{filas}</tbody></table></div>
    {pie}'''

# Licencia perpetua: un sistema diseñado para su empresa.
TARIFAS = [("Arranque del proyecto", "desde $250", "pago único", "Levantamiento de su operación, diseño de pantallas con su marca y puesta en marcha."),
           ("Horas de diseño y desarrollo", "$35", "la hora", "Lo que lleve construir lo que su empresa necesita. Se estima antes de empezar."),
           ("Licencia perpetua", "$3.500", "pago único o en cuotas", "Úsela sin plazo. Puede pagarla en cuotas mensuales o anuales: paga la licencia por partes, no una suscripción."),
           ("Mantenimiento", "20 %", "de la licencia al año · $700", "Opcional: soporte, arreglos y actualizaciones. El sistema sigue funcionando aunque no lo renueve."),
           ("Capacitaciones", "$60", "por sesión", "Para su equipo, aparte, cuantas necesite.")]

MODOS = [("Qué recibe", "Go, Stock o Corporate, listos para usar.", "Stock, Corporate o un software a medida, con su logo, sus colores y sus funciones."),
         ("Cómo se parece", "Un terno hecho: le ajustamos las mangas y el ancho.", "Ir al sastre: un terno hecho a su medida."),
         ("Quién se adapta", "Su empresa a AEY; ajustamos lo justo.", "El sistema a su empresa."),
         ("Cómo se paga", "Mensualidad + implementación. Go no tiene implementación.", "Arranque + horas + licencia perpetua, al contado o en cuotas mensuales o anuales. Sin suscripción."),
         ("Después", "La mensualidad incluye soporte y actualizaciones.", "Mantenimiento opcional: 20 % de la licencia al año."),
         ("Capacitación", "Incluida en la implementación.", "Se cotiza aparte, $60 por sesión."),
         ("De quién es el sistema", "De AEY; usted lo usa mientras esté suscrito.", "De AEY; usted tiene la licencia para usarlo en su empresa sin plazo."),
         ("Sus datos", "Son suyos, en la cuenta de Google de su empresa.", "Son suyos, en la cuenta de Google de su empresa.")]


# ======================= Sitio v3: Suno para la página, GenToo para la comunicación, la pieza de AEY para el tono =======================
NAV = [("Series", "index.html#series", "grid"), ("Home", "home.html", "home"), ("Professional", "professional.html", "pro"),
       ("Precios", "precios.html", "tag"), ("Nosotros", "nosotros.html", "user")]
ICON["pro"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m12 3 9 5-9 5-9-5 9-5Z"/><path d="m3 13 9 5 9-5"/></svg>'
ICON["user"] = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="8" r="4"/><path d="M4 21a8 8 0 0 1 16 0"/></svg>'
NOMBRE = {"stock": "Stock", "corporate": "Corporate", "go": "Go", "professional": "Professional"}


def enlace(h, pagina):
    return h[10:] if pagina == "index" and h.startswith("index.html#") else h


def plogo(k, claro=False):
    """Logo de producto en texto vivo (Switzer): «AEY» en el degradado del logo, el nombre en navy o blanco."""
    return f'<span class="plogo {k}{" claro" if claro else ""}"><b>AEY</b>{NOMBRE[k]}</span>'


def plogo_plan(k, plan, claro=False):
    """Logo de producto con el plan en la misma línea y en degradado: «AEY Corporate lite», «AEY Stock pro». Frontier va con mayúscula."""
    nombre = plan if plan == "Frontier" else plan.lower()
    return f'<span class="plogo {k} plan{" claro" if claro else ""}"><b>AEY</b><span>{NOMBRE[k]} <i>{nombre}</i></span></span>'


def cabecera(pagina):
    cur = lambda h: ' aria-current="page"' if h == f"{pagina}.html" else ""
    enlaces = "".join(f'<a href="{enlace(h, pagina)}"{cur(h)}>{t}</a>' for t, h, _ in NAV)
    isla = "".join(f'<a href="{enlace(h, pagina)}"{cur(h)}>{ICON[i]}<span>{t}</span></a>' for t, h, i in NAV)
    return f'''<a class="skip" href="#main">Saltar al contenido</a>
<header class="nav">
  <div class="wrap">
    <a class="marca" href="index.html" aria-label="AEY Enterprise Solutions, inicio"><b>AEY</b><span>Enterprise Solutions</span></a>
    <nav aria-label="Principal">{enlaces}</nav>
    <a class="btn" href="{wa('Hola AEY, quiero una cotización.')}" target="_blank" rel="noopener">Cotizar</a>
  </div>
</header>
<nav class="isla" aria-label="Menú">{isla}<a class="wa" href="{wa()}" target="_blank" rel="noopener">{ICON['wa']}<span>WhatsApp</span></a></nav>'''


def pie(pagina):
    return f'''<footer class="pie">
  <div class="wrap">
    <div class="pie-a">
      <div class="firma-aey"><img src="logos/aey-icono-azul.png" alt="AEY" width="448" height="446" loading="lazy"><p>the<br>business<br>engineering<br>company.</p></div>
      <div class="pie-id">
        <p class="pie-lema"><b>AEY Enterprise Management Solutions</b>Engineering Business Success.</p>
        <div class="pie-tel"><a href="{wa()}" target="_blank" rel="noopener">{ICON['wa']}{WA_VISIBLE}</a><a href="tel:+{WA_NUM}">{ICON['phone']}Llamar</a></div>
      </div>
    </div>
    <nav class="pie-links" aria-label="Pie">
      <div><b>Serie Home</b><a href="home.html">La serie</a><a href="go.html">AEY Go</a><a href="stock.html">AEY Stock</a><a href="corporate.html">AEY Corporate</a></div>
      <div><b>Serie Professional</b><a href="professional.html">AEY Professional</a><a href="precios.html#licencia">Licencia y proyecto</a></div>
      <div><b>AEY</b><a href="precios.html">Precios</a><a href="nosotros.html">Nosotros</a><a href="index.html#contacto">Contacto</a></div>
    </nav>
    <p class="legal">© 2026 Christian N. Sandoval Alvarado, con el nombre comercial AEY Enterprise Management Solutions · Guayaquil.</p>
  </div>
</footer>'''


def documento(pagina, titulo, descripcion, cuerpo, color="#132C61"):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{escape(titulo)}</title>
<meta name="claude:search" content="Sitio web de AEY Enterprise Solutions, que ofrece sistemas de gestión en dos series: Home (AEY Go, AEY Stock y AEY Corporate, por suscripción) y AEY Professional (sistemas a medida con licencia perpetua). Muestra precios, el fundador y contacto por WhatsApp.">
<meta name="description" content="{escape(descripcion)}">
<meta name="theme-color" content="{color}">
<meta property="og:title" content="{escape(titulo)}">
<meta property="og:description" content="{escape(descripcion)}">
<meta property="og:type" content="website">
<meta property="og:image" content="img/malecon.jpg">
<link rel="icon" type="image/png" href="iconos/aey-64.png">
<link rel="apple-touch-icon" href="iconos/aey-180.png">
<link rel="manifest" href="manifest.webmanifest">
<link rel="preload" href="fonts/Switzer-Medium.otf" as="font" type="font/otf" crossorigin>
<link rel="stylesheet" href="css/web.css">
</head>
<body class="p-{pagina}">
{cabecera(pagina)}
<main id="main">
{cuerpo}
</main>
{pie(pagina)}
<script src="js/aey.js" defer></script>
</body>
</html>
'''


def tag(t, clase=""):
    return f'<p class="tag {clase}">{t}</p>'


def btn(texto, href, clase=""):
    ext = ' target="_blank" rel="noopener"' if href.startswith("http") else ""
    return f'<a class="btn {clase}" href="{href}"{ext}>{texto}</a>'


def panel(t, d, extra="", clase=""):
    return f'<div class="panel {clase} rise"><h3>{t}</h3>{extra}<p>{d}</p></div>'


def precio_card(k):
    head, clase, _, desde, monto, per, det, boton, href = PRECIOS[k]
    return f'''<article class="precio {clase} rise">
      {plogo(k, k == "professional")}
      <p class="desde">{desde}</p><p class="monto">{monto}<small>{per}</small></p>
      <p class="det">{det}</p>
      {btn(boton, href, "claro" if k == "professional" else "")}
    </article>'''


def tabla_modos():
    filas = "".join(f"<tr><th scope=\"row\">{q}</th><td>{a}</td><td>{b}</td></tr>" for q, a, b in MODOS)
    return f'''<div class="tabla rise"><table>
      <caption>Serie Home o serie Professional: en qué se diferencian</caption>
      <thead><tr><th scope="col"><span class="sr">Tema</span></th><th scope="col">Serie Home<small>Suscripción</small></th><th scope="col">Serie Professional<small>Licencia perpetua</small></th></tr></thead>
      <tbody>{filas}</tbody></table></div>'''


def faq(items):
    return f'<section class="sec faq" aria-labelledby="h-faq"><h2 id="h-faq">Preguntas frecuentes</h2>{"".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items)}</section>'


def banda(t, d, texto, href):
    return f'<div class="banda grano rise"><div><b>{t}</b><span>{d}</span></div>{btn(texto, href, "claro")}</div>'


def encabezado(etiqueta, h1, gris, sub, acciones, lado=""):
    texto = f'''{etiqueta}
    <h1>{h1} <span class="gris">{gris}</span></h1>
    <p class="sub">{sub}</p>
    <div class="acts">{acciones}</div>'''
    cuerpo = f'<div class="cabeza-dos"><div>{texto}</div>{lado}</div>' if lado else texto
    return f'''<section class="cabeza">
  <div class="wrap">
    {cuerpo}
  </div>
</section>'''


def tarjetas_home():
    L = LINEAS
    home = [("stock", "stock-inicio", "AEY Stock en el celular: valor en bodega y productos por atender", "Próximamente"),
            ("corporate", "corp-portada", "AEY Corporate en el celular: ventas del mes y mensaje de Gerencia", "Próximamente"),
            ("go", "go-main", "AEY Go en el celular: la caja del día", "Llega en Q2 2027")]
    return "".join(f'''<a class="prod {k} rise" href="{k}.html">
        <div class="prod-vis">{telefono(img, alt)}{charm(k)}</div>
        <div class="prod-txt">{plogo(k)}<h3>{L[k]['lema']}</h3><p>{L[k]['corto']}</p><span class="prod-pie"><b>{precio}</b><span class="flecha">Conocer</span></span></div>
      </a>''' for k, img, alt, precio in home)


def cita(bio=""):
    """La frase del fundador como statement, con su foto pequeña y redonda."""
    return f'''<div class="wrap cita rise">
    {tag('Fundador')}
    <blockquote>«Lo que no se mide no se gestiona, y lo que no se gestiona no se controla.»</blockquote>
    <p class="firma"><img src="img/christian.jpg" alt="" width="720" height="720" loading="lazy"><span><b>Christian Sandoval Alvarado</b>Fundador de AEY</span></p>
    {bio}
  </div>'''


# ---------- Inicio ----------
def inicio():
    palabras = "Su empresa no necesita que alguien lo haga todo. Necesita que todo funcione como un mismo sistema: procesos definidos, responsables claros y espacio para crecer."
    revela = " ".join(f'<span style="--i:{i}">{w}</span>' for i, w in enumerate(palabras.split()))
    cuerpo = f'''<section class="apertura" aria-label="Engineering Business Success.">
  <div class="luz" aria-hidden="true"></div>
  <h1>Engineering<br>Business Success.</h1>
  <button class="pausa" type="button" aria-label="Pausar la animación" aria-pressed="false"><span></span></button>
  <a class="bajar" href="#series" aria-label="Bajar a las series">↓</a>
</section>

<section class="go-llega" aria-labelledby="h-go">
  <div class="wrap">
    <p class="go-cuando">Llega en el segundo trimestre de 2027</p>
    <h2 id="h-go">{plogo('go')}</h2>
    <p class="go-lema">Lo simple, bien hecho.</p>
    <p class="go-txt">Ventas y stock de su tienda, desde el celular. Nuestro primer lanzamiento.</p>
    <div class="acts">{btn('Conocer AEY Go', 'go.html', '')}{btn('Avíseme cuando salga', wa('Hola AEY, quiero saber cuándo sale AEY Go.'), 'borde')}</div>
    <div class="go-tel">{telefono('go-main', 'AEY Go en el celular: la caja del día')}</div>
    <p class="go-resto">AEY Stock, AEY Corporate y AEY Professional: próximamente.</p>
  </div>
</section>

<section class="series-full" id="series" aria-label="Las dos series de AEY">
  <a class="mitad home" href="home.html">
    <p class="tag">Serie Home · suscripción</p>
    <h2>El terno hecho.</h2>
    <p class="mitad-txt">Go, Stock y Corporate vienen listos. Les ajustamos las mangas y el ancho, y arrancan en días.</p>
    <span class="serie-logos">{plogo('go')}{plogo('stock')}{plogo('corporate')}</span>
    <span class="flecha">Ver la serie Home</span>
  </a>
  <a class="mitad pro grano" href="professional.html">
    <p class="tag claro">Serie Professional · licencia</p>
    <h2>El sastre.</h2>
    <p class="mitad-txt">Stock, Corporate o un software a medida, con su logo, sus colores y sus funciones. Licencia perpetua, sin suscripción.</p>
    <span class="serie-logos">{plogo('professional', True)}</span>
    <span class="flecha">Conocer Professional</span>
  </a>
</section>

<section class="manifiesto" aria-label="Quiénes somos">
  <div class="wrap"><p class="revela">{revela}</p></div>
</section>

<section class="sec terno" aria-labelledby="h-plat">
  <div class="wrap">
    <div class="titulo">{tag('Serie Home · suscripción')}<h2 id="h-plat">El terno hecho. <span class="gris">Listo para usar, ajustado a usted.</span></h2></div>
    <div class="prods">{tarjetas_home()}</div>
  </div>
</section>

<section class="pantallas grano" aria-label="AEY Professional en uso">
  <div class="wrap">
    <div class="pant-txt rise"><h2>Una sola intranet. <span class="gris">Cada cargo ve lo suyo.</span></h2><p>AEY Professional reúne inventario, administración, órdenes y documentos en un solo lugar, con la marca de su empresa.</p>{btn('Conocer AEY Professional', 'professional.html', 'claro')}</div>
    <div class="rise">{maqueta("pro-escritorio", "AEY Professional en la computadora: intranet con las cifras de la empresa, sus sistemas y lo que pide atención", "pro-inicio", "AEY Professional en el celular: ventas del mes y avisos de todos los sistemas")}</div>
  </div>
</section>

<section class="sec" id="servicios">
  <div class="wrap">
    <div class="titulo">{tag('Qué hacemos')}<h2>Todo lo que su gestión necesita. <span class="gris">De un sistema listo a uno hecho para usted.</span></h2></div>
    <div class="tres">
      {panel('Sistemas listos', 'Inventario, ERP corporativo y ventas desde el celular, por suscripción: la serie Home.', '<span class="num">01</span>')}
      {panel('Sistemas a medida', 'Stock, Corporate o software nuevo, con su marca y sus reglas: la serie Professional.', '<span class="num">02</span>')}
      {panel('Implementación', 'Procesos definidos y responsables claros: configuramos, cargamos sus datos y dejamos a su equipo trabajando.', '<span class="num">03</span>')}
      {panel('Capacitación', 'Sesiones para que cada cargo use lo suyo con confianza.', '<span class="num">04</span>')}
      {panel('Acompañamiento', 'Soporte por WhatsApp, con nombre y apellido.', '<span class="num">05</span>')}
      {panel('Cifras con su periodo', 'Cada número dice qué mide, de qué fecha a qué fecha y de dónde sale.', '<span class="num">06</span>')}
    </div>
  </div>
</section>

<section class="sec" id="nosotros">
  {cita(btn('Conozca AEY', 'nosotros.html', 'borde'))}
</section>

<section class="sec contacto gris-fondo" id="contacto">
  <div class="wrap">
    <div>
      {tag('Contacto')}
      <h2>Hablemos de su negocio. <span class="gris">Le respondemos por WhatsApp, con un número y no con un folleto.</span></h2>
      <div class="acts">{btn(ICON['wa'] + 'Escribir por WhatsApp', wa(), '')}</div>
    </div>
    <form class="lead" novalidate>
      <h3>Le escribimos nosotros</h3>
      <label>Nombre<input name="nombre" autocomplete="name" required maxlength="80"></label>
      <label>Empresa o negocio<input name="empresa" autocomplete="organization" maxlength="100"></label>
      <label>WhatsApp o correo<input name="contacto" autocomplete="tel" required maxlength="100" inputmode="text"></label>
      <label>¿Qué le interesa?<select name="solucion"><option>AEY Go</option><option>AEY Stock</option><option>AEY Corporate</option><option>AEY Professional</option><option>Aún no sé</option></select></label>
      <label>Cuéntenos de su negocio<textarea name="mensaje" maxlength="1000"></textarea></label>
      <input class="hp" name="sitio" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" type="submit">Enviar mis datos</button>
      <p class="ok" role="status" aria-live="polite"></p>
    </form>
  </div>
</section>'''
    return documento("index", "AEY Enterprise Solutions · Engineering Business Success.",
                     "Sistemas de gestión en dos series: Home (AEY Go, Stock y Corporate, por suscripción) y AEY Professional (a medida, con licencia perpetua).", cuerpo)


# ---------- Serie Home ----------
def home():
    tarjetas = tarjetas_home()
    cuerpo = f'''{encabezado(tag('Serie Home · suscripción'), 'El terno hecho.', 'Listo para usar, ajustado a usted.',
                 'Go, Stock y Corporate vienen listos. Le ajustamos las mangas y el ancho: configuramos, cargamos sus datos y le enseñamos a usarlo. AEY Go llega en el segundo trimestre de 2027; Stock y Corporate, próximamente.',
                 btn('Avíseme cuando salgan', wa('Hola AEY, quiero saber cuándo salen los sistemas de la serie Home.')) + btn('Ver precios', '#precios', 'borde'))}
<section class="sec">
  <div class="wrap">
    <div class="prods">{tarjetas}</div>
  </div>
</section>
<section class="sec gris-fondo" id="precios">
  <div class="wrap">
    <div class="titulo">{tag('Precios')}<h2>Una mensualidad clara. <span class="gris">Más una implementación baja; Go no la tiene.</span></h2>{charm('grafica', 'charm charm-titulo')}</div>
    <div class="precios tres-col">{''.join(precio_card(k) for k in ("go", "stock", "corporate"))}</div>
    <p class="fino">En dólares, más impuestos de ley. Detalle completo en <a href="precios.html">Precios</a>.</p>
    {banda('¿Necesita algo hecho a su medida?', 'Eso es la serie Professional: con su marca, sus funciones y licencia perpetua.', 'Conocer Professional', 'professional.html')}
  </div>
</section>'''
    return documento("home", "Serie Home · AEY Go, Stock y Corporate", "Serie Home de AEY: Go, Stock y Corporate, listos para usar por suscripción, con una implementación baja.", cuerpo)


# ---------- Productos de la serie Home ----------
# AEY Go lleva su propio tema (el de la app): celular en la portada y un charm por función.
GO_LADO = f'<div class="go-lado">{telefono("go-main", "AEY Go en el celular: la caja del día con lo vendido hoy")}{charm("go", "charm c1")}{charm("stock", "charm c2")}{charm("encebollado", "charm c3")}{charm("billete", "charm c4")}</div>'
GO_ICONOS = ["recibo", "stock", "campana", "billete", "camion", "go"]
TITULOS = {"corporate": f'<div class="titulo corp-t">{tag("Qué hace")}<h2>Seis funciones. <span class="gris">Una sola empresa, en orden.</span></h2></div>',
           "stock": f'<div class="titulo corp-t">{tag("Qué hace")}<h2>Seis funciones. <span class="gris">Cada unidad, en su lugar.</span></h2></div>'}
LADO = {"go": GO_LADO}


def extra_panel(clave, i):
    if clave == "go":
        return charm(GO_ICONOS[i], 'ico')
    return f'<span class="num">{i + 1:02d}</span>' if clave in ("corporate", "stock") else ""


def linea(clave):
    l = LINEAS[clave]
    otras = [k for k in LINEAS if k != clave]
    cuerpo = f'''{encabezado(f'<p class="tag">{plogo(clave)} · {"Llega en Q2 2027" if clave == "go" else "Próximamente"}</p>', l['lema_html'] if clave in ("corporate", "stock") else l['lema'], '', l['sub'],
                 btn(l['cta'], wa(l['cta_msg'])) + btn('Agendar una demostración', wa('Hola AEY, quiero una demostración de ' + l['nombre'] + '.'), 'borde'),
                 LADO.get(clave, ""))}
<section class="sec">
  <div class="wrap">
    <div class="vitrina {clave} rise">{maqueta(*l['capturas'])}{charm(clave)}</div>
    {TITULOS.get(clave, "")}
    <div class="tres">{''.join(panel(t, d, extra_panel(clave, i)) for i, (t, d) in enumerate(l['feats']))}</div>
    {planes(clave) if clave in ("corporate", "stock") else ""}
    {banda(l['precio'], l['precio_det'] + (' Más impuestos de ley.' if '$' in l['precio'] else ''), l['precio_cta'], wa(l['precio_msg']))}
    {faq(l['faq'])}
    <div class="otras"><span>Otras soluciones</span>{''.join(f'<a href="{k}.html">{plogo(k)}</a>' for k in otras)}<a href="professional.html">{plogo('professional')}</a></div>
  </div>
</section>'''
    return documento(clave, f"{l['nombre']} · {l['lema']}", l["sub"], cuerpo)


# ---------- Professional ----------
def professional():
    ofrece = [("Stock a su medida", "Sedes, bodegas, lotes y reglas como las trabaja su empresa."),
              ("Corporate a su medida", "Cargos, cierres, finanzas e indicadores de su operación."),
              ("Software a medida", "El control que hoy vive en una hoja o en un cuaderno, convertido en sistema."),
              ("La intranet", "AEY Professional reúne sus sistemas en un solo lugar: cada cargo entra y ve lo suyo."),
              ("Con su marca", "Su logo y sus colores, si así lo quiere. AEY firma discreto."),
              ("Sus datos son suyos", "Viven en la cuenta de Google de su empresa.")]
    pasos = [("Levantamiento", "Entendemos su operación y estimamos las horas."), ("Diseño", "Le mostramos las pantallas, con su marca, antes de construirlas."),
             ("Construcción", "Avances que usted prueba por etapas."), ("Entrega", "Licencia, capacitación y mantenimiento si lo quiere.")]
    cuerpo = f'''{encabezado(f'<p class="tag">{plogo("professional")} · Serie Professional</p>', 'El sistema, hecho a su medida.', 'Como ir al sastre.',
                 'La serie Home es un terno hecho. AEY Professional es el sastre: Stock, Corporate o un software a medida, con su logo, sus colores y sus funciones, conectados en la intranet de su empresa.',
                 btn('Conversar sobre mi proyecto', wa('Hola AEY, quiero conversar sobre un proyecto AEY Professional.')) + btn('Cómo se paga', '#paga', 'borde'))}
<section class="sec">
  <div class="wrap">
    <div class="vitrina professional rise">{charm("professional")}{maqueta("pro-escritorio", "AEY Professional en la computadora: intranet con las cifras de la empresa, sus sistemas y lo que pide atención", "pro-inicio", "AEY Professional en el celular: ventas del mes y avisos de todos los sistemas")}</div>
    <div class="titulo">{tag('Qué hacemos')}<h2>Partimos de lo que AEY ya sabe hacer. <span class="gris">Y lo llevamos a su forma de trabajar.</span></h2></div>
    <div class="tres">{''.join(panel(t, d) for t, d in ofrece)}</div>
  </div>
</section>
<section class="sec gris-fondo" id="paga">
  <div class="wrap">
    <div class="titulo">{tag('Cómo se paga')}<h2>Un proyecto, no una suscripción. <span class="gris">La licencia puede pagarse en cuotas mensuales o anuales; al final, usted paga la licencia, no una mensualidad.</span></h2></div>
    <div class="tres">{''.join(panel(t, d, f'<p class="monto">{m}<small>{p}</small></p>') for t, m, p, d in TARIFAS)}</div>
    <ol class="pasos">{''.join(f'<li class="rise"><b>{i:02d}</b><strong>{t}</strong><span>{d}</span></li>' for i, (t, d) in enumerate(pasos, 1))}</ol>
    {tabla_modos()}
    {banda('¿Conversamos sobre su empresa?', 'Le mostramos AEY Professional con datos parecidos a los suyos.', 'Agendar una demostración', wa('Hola AEY, quiero una demostración de AEY Professional.'))}
  </div>
</section>'''
    return documento("professional", "AEY Professional · El sistema, hecho a su medida",
                     "AEY Professional: Stock, Corporate o software a medida, con su logo, sus colores y sus funciones. Un proyecto con licencia perpetua, sin suscripción.", cuerpo)


# ---------- Precios ----------
def precios():
    preguntas = [("¿Qué es la implementación?", "Configurar el sistema para su empresa, cargar sus productos, usuarios y datos iniciales, y enseñarle a usarlo. Go no tiene implementación. Stock y Corporate tendrán su precio al lanzamiento."),
                 ("¿Con licencia perpetua el sistema es mío?", "El sistema es parte de AEY y le pertenece a AEY. Usted recibe la licencia para usarlo en su empresa sin plazo ni mensualidad. Sus datos sí son suyos, siempre."),
                 ("¿Puedo pasar de Home a Professional?", "Sí. Lo que ya tiene en AEY sirve de punto de partida, y sus datos se mantienen."),
                 ("¿La licencia se puede pagar en cuotas?", "Sí, mensuales o anuales. Son cuotas de la licencia, no una suscripción: cuando termina de pagarla, no hay mensualidad."),
                 ("¿AEY reemplaza mi sistema contable o de facturación?", "No. AEY ordena la gestión; la facturación electrónica y la contabilidad para el SRI siguen en el sistema que ya usa."),
                 ("¿Hay permanencia en la serie Home?", "No. La suscripción se paga mes a mes."),
                 ("¿Los precios incluyen impuestos?", "No. Son más impuestos de ley.")]
    cuerpo = f'''{encabezado(tag('Precios'), 'Tarifas claras.', 'Lo que ve es lo que paga.',
                 'Dos series que no se mezclan. Home es un terno hecho, por suscripción. Professional es ir al sastre: un proyecto con licencia perpetua. AEY Go llega en el segundo trimestre de 2027; el resto, próximamente.',
                 btn('Serie Home', '#suscripcion') + btn('Serie Professional', '#licencia', 'borde'))}
<section class="sec" id="suscripcion">
  <div class="wrap">
    <div class="titulo">{tag('Serie Home · suscripción')}<h2>Listo para usar. <span class="gris">Configuramos, cargamos sus datos y le enseñamos a usarlo.</span></h2></div>
    <div class="precios tres-col">{''.join(precio_card(k) for k in ("go", "stock", "corporate"))}</div>
  </div>
</section>
<section class="sec gris-fondo" id="licencia">
  <div class="wrap">
    <div class="titulo">{tag('Serie Professional · licencia perpetua')}<h2>Hecho a su medida. <span class="gris">Arranque, horas y licencia perpetua, al contado o en cuotas. Sin suscripción.</span></h2></div>
    <div class="tres">{''.join(panel(t, d, f'<p class="monto">{m}<small>{p}</small></p>') for t, m, p, d in TARIFAS)}</div>
    {tabla_modos()}
  </div>
</section>
<section class="sec">
  <div class="wrap">
    <div class="tres">
      {panel('Desarrollo adicional', 'Para lo que se sume después.', '<p class="monto">$35<small>la hora</small></p>')}
      {panel('Capacitación adicional', 'Para su equipo, cuantas necesite.', '<p class="monto">$60<small>por sesión</small></p>')}
      {panel('Fuera de Guayaquil', 'Visitas con viáticos. La migración de datos complejos se cotiza aparte.', '<p class="monto">+ viáticos<small>por visita</small></p>')}
    </div>
    <p class="fino">Precios en dólares de los Estados Unidos de América, más impuestos de ley. El costo de Google Workspace, si lo tiene, lo paga su empresa.</p>
    {faq(preguntas)}
    {banda('Pida su cotización', 'Le respondemos por WhatsApp con un número, no con un folleto.', 'Cotizar por WhatsApp', wa('Hola AEY, quiero una cotización.'))}
  </div>
</section>'''
    return documento("precios", "Precios · AEY Enterprise Solutions",
                     "Precios de AEY: serie Home por suscripción (Go $19; Stock y Corporate, próximamente) y serie Professional con licencia perpetua de $3.500, en cuotas si lo prefiere.", cuerpo)


# ---------- Nosotros ----------
def nosotros():
    principios = [("Del Excel al sistema", "No miramos sus cifras: miramos su operación. Lo que hoy se copia a mano en Excel pasa a formularios y documentos que se generan solos: menos fricción, menos errores, y cada dato queda medido y convertido en estadística."),
                  ("Diseñar para quien lo usa", "La cajera, la bodega y la gerente ven lo suyo, con botones que dicen lo que hacen."),
                  ("Lo simple, bien hecho", "Pocas pantallas, claras, que su equipo entiende el primer día."),
                  ("Sus datos son suyos", "Viven en la cuenta de Google de su empresa. Si un día se va, se los lleva."),
                  ("Cerca de usted", "Soporte por WhatsApp, con nombre y apellido, esté donde esté."),
                  ("Crecer por etapas", "Empiece con lo que necesita hoy; el resto se suma cuando haga falta."),
                  ("Del incendio al proceso", "Lo que hoy se resuelve como contingencia queda ordenado en un proceso, con responsable y seguimiento.")]
    bio = '<p class="bio">Diseña soluciones de gestión con una mirada transversal: los números, los procesos y las personas que hacen el trabajo todos los días. Antes de escribir una sola pantalla, se sienta a entender cómo funciona la operación: qué entra, qué sale, quién decide y dónde se pierde el tiempo.</p><p class="bio">Piensa la gestión como la transmisión de un motor: recibe la dirección, la reparte entre las áreas y la convierte en ejecución coordinada. Su meta es que cada empresa pase de apagar incendios a trabajar con procesos, responsables y seguimiento.</p>'
    cuerpo = f'''{encabezado(tag('Nosotros'), 'Somos AEY.', 'Ingeniería aplicada a que su negocio funcione.',
                 'AEY Enterprise Management Solutions diseña sistemas de gestión para empresas, emprendimientos y la economía popular y solidaria.',
                 btn('Escribir por WhatsApp', wa('Hola AEY, quiero conversar sobre mi empresa.')), '<div class="cuadro grano"><img src="logos/aey-isotipo-blanco.png" alt="" width="1162" height="496" loading="lazy"><p>The Business Engineering Company</p></div>')}
<section class="sec orgullo-sec">
  <div class="wrap">
    <div class="orgullo grano rise">
      <div class="orgullo-txt"><h2>Orgullosamente guayaquileños. <span class="gris">Nacimos aquí y trabajamos con empresas de cualquier lugar.</span></h2></div>
      <div class="orgullo-charms" aria-hidden="true">{charm("guayaquil", "ch ch-bandera")}{charm("iguana", "ch ch-iguana")}{charm("faro", "ch ch-faro")}{charm("encebollado", "ch ch-enceb")}</div>
    </div>
  </div>
</section>
<section class="sec">
  {cita(bio)}
</section>
<section class="sec gris-fondo">
  <div class="wrap">
    <div class="titulo">{tag('Cómo pensamos')}<h2>Que su empresa no dependa de esfuerzos individuales. <span class="gris">Así diseñamos cada sistema.</span></h2></div>
    <div class="tres">{''.join(panel(t, d) for t, d in principios)}</div>
  </div>
</section>
<section class="sec">
  <div class="wrap">
    {banda('Hablemos de su negocio', 'Cuéntenos qué quiere ordenar y le decimos cómo.', 'Escribir por WhatsApp', wa('Hola AEY, quiero conversar sobre mi empresa.'))}
  </div>
</section>'''
    return documento("nosotros", "Nosotros · AEY Enterprise Solutions",
                     "AEY, The Business Engineering Company, fundada en Guayaquil por Christian Sandoval Alvarado: sistemas de gestión para empresas y emprendimientos.", cuerpo)


if __name__ == "__main__":
    (AQUI / "index.html").write_text(inicio(), encoding="utf-8")
    for k in LINEAS:
        (AQUI / f"{k}.html").write_text(linea(k), encoding="utf-8")
    for nombre, f in (("home", home), ("professional", professional), ("precios", precios), ("nosotros", nosotros)):
        (AQUI / f"{nombre}.html").write_text(f(), encoding="utf-8")
    print("Listo: index, home, stock, corporate, go, professional, precios, nosotros")
