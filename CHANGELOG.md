# Changelog — eComm Hub

## [Unreleased] — 2026-12-14

- Migración al sistema de diseño UI v3 (`data-app="hub"`, tono 60, ámbar): menú lateral con las categorías como filtros, barra superior con ruta y modo claro/oscuro, y contenido con tokens compartidos. Se reemplazó todo el CSS propio anterior por `assets/css/ui3-*.css` (copias de `project-standards/ui3` vía `sync.py`) y `assets/css/ui3-hub.css` (solo tokens).
- Tipografía: Bricolage Grotesque y Geist en lugar de DM Sans.
- Buscador con etiqueta visible; las tarjetas ya no usan flechas ni etiquetas en mayúsculas; los filtros usan el atributo `hidden`.
- Accesibilidad: el menú cerrado (móvil o contraído) sale del orden de tabulación; los filtros usan `aria-pressed`; la página sigue funcionando si el navegador bloquea `localStorage`.
- El filtro y la búsqueda quedan en la URL (`#cat=vtex&q=texto`): se pueden compartir y el botón Atrás vuelve al estado anterior.
- Favoritas: cada tarjeta tiene una estrella (botón con `aria-pressed`); las favoritas se muestran primero. Abiertas recientemente: hasta 4 herramientas abiertas desde el hub, con botón para borrar el historial; se oculta mientras hay búsqueda o filtro. Ambas se guardan solo en este navegador (`hub_favs`, `hub_recent` en `localStorage`) y la página funciona igual si el almacenamiento falla o tiene datos inválidos.
- Sin JavaScript solo se muestran las tarjetas (enlaces), sin filtros, buscador ni controles inertes; las tarjetas respetan `prefers-reduced-motion`; `.claude/` queda fuera del repo.
- Ordenar por (orden del hub, nombre o categoría; las favoritas siempre primero) y vista Tarjetas o Lista (la lista solo en pantallas anchas); ambas elecciones se recuerdan en el navegador (`hub_sort`, `hub_view`). Al buscar se resalta el texto que coincide (sin distinguir tildes ni mayúsculas). Corrige que Enter abriera la primera coincidencia del HTML en vez de la primera que se ve cuando hay favoritas u otro orden.
- Espacios ajustados: en 1366 x 600 px entran las 12 tarjetas sin desplazarse.
- Vista compacta: se quitó la marca de dos letras de las tarjetas, el título y el buscador comparten fila y la grilla pasa a 4 columnas en pantallas anchas (3, 2 y 1 al achicar). En 1366 px de ancho caben las 12 tarjetas con 700 px de alto; solo cambió el marcado interno de las tarjetas, no sus datos.
- Con texto en el buscador, Enter abre la primera coincidencia en una pestaña nueva; esa tarjeta se resalta y el estado lo anuncia ("Enter abre ...").
- Nuevo `tools/check-links.py`: verifica que las URLs de las tarjetas respondan (herramienta local, no se publica).
- El menú cerrado sale del orden de tabulación desde el CSS compartido (`ui3-rail.css`, corregido en `project-standards`); se quitó el parche local.
- Las 12 tarjetas conservan sin cambios nombre, descripción, categoría y URL; solo cambió su marcado.

## [Unreleased] — 2026-10-19

- Card "Catalogación de Productos" pasa a "Productos Web", con la URL nueva (https://productos-web-ecomm.netlify.app/). La URL vieja redirige a la nueva.

## [Unreleased] — 2026-08-24

- Agregada card "Agentes eComm" (https://agentes-ecomm.netlify.app/), categoría "Gestión".
- Agregada card "Catalogación de Productos" (https://catalogacion-productos-ecomm.netlify.app/), categoría "Gestión".

## [Unreleased] — 2026-08-18

- Agregada card "Ecommerce Docs" (https://ecommerce-docs-ecomm.netlify.app/), nueva categoría
  de filtro "Documentación".

## [Unreleased] — 2026-08-10

- Agregada card "Ventas Personalizadas" (https://ventas-personalizadas-ecomm.netlify.app/), marcada
  como en curso.
- Migración de seguridad: los 8 repos linkeados desde este hub pasaron de GitHub Pages
  (público) a Netlify (repo privado + sitio público). Se actualizaron las 8 URLs de las
  cards al dominio `*-ecomm.netlify.app` correspondiente. Nombres, descripciones y
  categorías no cambiaron.
- Renombrados en Netlify `vcc-ecomm` → `vtex-control-center-ecomm` y `pcc-ecomm` →
  `project-control-center-ecomm`, para que el nombre del sitio coincida con el del repo
  (los otros 6 ya seguían ese patrón). Cards actualizadas con las URLs nuevas.

## [Unreleased] — 2026-07-23

- Nuevo logo de marca (ícono de red/hub) en favicon y topbar, en línea con el resto de las
  herramientas internas (Commerce Hub, Project Control Center).

## [Unreleased] — 2026-07-22

- Agregada card "Design Hub" (https://antonioluquin-ecomm.github.io/design-hub/)
- Rediseño: buscador en vivo + filtro por categoría (VTEX/Gestión/Operación/Diseño), favicon
  real, skip-link y landmark `<nav>` para accesibilidad, contador dinámico de herramientas en
  el hero, tag de categoría visible en cada card. Ningún nombre/URL/descripción de card cambió.

- Optimización visual del hub: hero de mayor jerarquía, controles agrupados, grilla responsive, tarjetas más escaneables, filtros móviles y atajos de teclado.

## [1.0.0] — 2026-06-26

- Versión inicial: lobby con 7 tarjetas de proyectos, dark/light theme, layout responsive
