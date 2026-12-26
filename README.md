# AEY Enterprise Solutions · sitio web

Sitio de ventas de AEY: **The Business Engineering Company.** Portada, AEY Stock, AEY Corporate y AEY Go, con precios, preguntas frecuentes y contacto por formulario o correo (infoaey@proton.me).

Mismo modo de trabajo que TrustCare: la página pública vive en GitHub Pages y la parte de Google (Apps Script + una hoja de cálculo propia) recibe los datos.

| Parte | Dónde | Qué hace |
|---|---|---|
| Sitio | GitHub Pages (`index.html`, `stock.html`, `corporate.html`, `go.html`) | Páginas estáticas, rápidas y que Google puede indexar. |
| Formulario | Apps Script (`apps-script/`) | Cada solicitud llega a AEY skynet (Solicitudes). El script guarda una copia en la hoja y avisa a infoaey@proton.me. |

Si los dos envíos fallan, el sitio ofrece escribir al correo con los datos ya puestos: nunca se pierde un contacto.

## Editar

Los textos están en `build.py` (una sola cabecera y un solo pie para las cuatro páginas). Después de cambiar algo:

```
python3 build.py
```

El inglés (`en/`) se arma de las páginas en español con `en.json` (español → inglés). Si `build.py` avisa de textos sin inglés, quedan listados en `interno-fuente/en-faltan.json`: agréguelos a `en.json` y vuelva a correrlo.

Estilos en `css/web.css`; comportamiento (filtros, suscripción o licencia, formulario) en `js/aey.js`.

## Ver en local

```
node dev-server.mjs
```

y abrir http://localhost:8795.

## Publicar

1. **Formulario (Apps Script):** `cd apps-script && clasp create --type webapp --title "AEY · Sitio web" && clasp push && clasp deploy`. Abrir el editor, ejecutar `probar` una vez para autorizar y crear la hoja. Copiar la URL `/exec` de la implementación en `AVISO` de `js/aey.js`. Si la URL responde «Acceso denegado», crear la implementación desde el editor (Implementar → Nueva implementación → Aplicación web → Cualquier usuario): la creada con `clasp deploy` puede quedar sin acceso público.
2. **Sitio (GitHub Pages):** subir esta carpeta a un repositorio y activar Pages en la rama `main`, carpeta raíz.

Precios en dólares, más impuestos de ley.

© 2026 Christian N. Sandoval Alvarado, con el nombre comercial AEY Enterprise Management Solutions.
