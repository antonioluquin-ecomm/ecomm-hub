# Project Workflow — eComm Hub

> Template base: `../project-standards/project_workflow_template.md`

## 1. Propósito

Hub estático que reúne todas las páginas internas del área de eCommerce en un
solo lugar para que no estén dispersas. No tiene lógica de negocio — solo links, estilos y toggle de tema.

## 2. Stack

| Capa | Tecnología |
|------|-----------|
| Frontend | HTML/CSS/Vanilla JS (autocontenido en `index.html`) |
| Hosting | GitHub Pages (rama `main`, raíz del repo) |
| Fonts | DM Sans — Google Fonts (única CDN externa) |
| Backend | Ninguno |
| Auth | Ninguna |

## 3. Estructura del repo

```
/
├─ index.html          App completa (CSS + JS inline)
├─ README.md
├─ CHANGELOG.md
├─ CLAUDE.md
├─ AGENTS.md
├─ .gitignore
└─ docs/
   ├─ project_workflow.md   (este archivo)
   └─ roadmap.md
```

## 4. Freeze zones

| Archivo / Sección | Motivo |
|-------------------|--------|
| Sección `<a class="card">` (7 cards) | Nombres, URLs y descripciones de proyectos — solo editar con autorización explícita |
| Tokens CSS en `:root` | Deben mantenerse sincronizados con `project-standards/style_guide.md §3` |
| Anti-flash script (primer `<script>` en `<head>`) | Lógica crítica de tema — un error aquí causa flash visible al cargar |

## 5. Flujo de trabajo

1. Editar `index.html` (único archivo de la app)
2. Verificar preview local
3. Commit con prefijo convencional (`feat:`, `fix:`, `style:`, `docs:`)
4. Push con confirmación del usuario
5. GitHub Pages publica automáticamente desde `main`

## 6. Convenciones

| Elemento | Convención |
|----------|-----------|
| Tema localStorage key | `hub_theme` (`'light'` / `'dark'`) |
| Card order | Orden de creación de proyectos (no alfabético) |
| Card icon | 2 iniciales del proyecto en mayúsculas |

## 7. Aprendizajes

_(vacío — proyecto nuevo)_
