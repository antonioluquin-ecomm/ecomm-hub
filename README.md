# eCommerce Hub

Todas las páginas internas del área de eCommerce en un solo lugar, para no tener links dispersos.

## Qué es

Hub estático que reúne todas las páginas y herramientas internas del área de eCommerce. Reemplaza la necesidad de tener links sueltos guardados en chats, mails o documentos.

## Stack

- Frontend: HTML/CSS/Vanilla JS · GitHub Pages
- Sin backend, sin build step. Estilos UI v3 en `assets/css/` (copias de `project-standards/ui3`, se actualizan con `sync.py`)

## URL

```
https://antonioluquin-ecomm.github.io/ecomm-hub/
```

## Cómo usar

Abrir la URL. Clic en la tarjeta del proyecto deseado.

## Cómo validar

- Antes de publicar: `python tools/check-links.py` (verifica que las 12 URLs respondan)
- "Ordenar por" (hub, nombre o categoría) y vista Tarjetas o Lista; se recuerdan en el navegador. La búsqueda resalta lo que coincide
- Estrella en cada tarjeta para marcarla favorita (se muestra primero) y fila "Abiertas recientemente"; se guardan en el navegador, no se comparten entre equipos
- Con texto en el buscador, Enter abre la tarjeta resaltada (la primera coincidencia)
- Un enlace como `.../ecomm-hub/#cat=vtex&q=bookmark` abre el hub ya filtrado

- Todos los links abren en nueva pestaña
- Toggle de tema (ícono de luna/sol) funciona y persiste al recargar
- El layout es responsive en mobile
