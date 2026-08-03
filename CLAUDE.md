# CLAUDE.md — eComm Hub

Instrucciones para Claude Code / Codex en este proyecto. Hereda las reglas
compartidas de `../project-standards/` (`ai_rules.md`, `style_guide.md`).
Este archivo contiene solo lo específico de este proyecto.

## Qué es

Hub estático que reúne todas las páginas internas del área de eCommerce en un
solo lugar, para que no estén dispersas. Un solo `index.html` autocontenido
sin backend, sin build step y sin dependencias externas.

## Stack y arquitectura

- Frontend: HTML/CSS/Vanilla JS · GitHub Pages
- Sin backend, sin GAS, sin Google Sheets, sin autenticación
- `index.html` es autocontenido: CSS inline en `<style>`, JS inline en `<script>`
- Fonts: DM Sans desde Google Fonts (única dependencia externa)

## Reglas específicas

- **`index.html` es autocontenido** — no agregar archivos CSS/JS separados sin consultar.
- **No hacer push** sin confirmación explícita del usuario.
- **No agregar backend ni auth** — es y debe ser estático puro.
- **Freeze zone: sección de cards** — la lista de proyectos (7 `<a class="card">`) no se edita sin autorización explícita (nombres, URLs, descripciones son datos validados).
- Sin versionado embebido en config.js (no existe). Actualizar `CHANGELOG.md` al hacer cambios funcionales.

## Documentación estándar compartida

La documentación estándar compartida se encuentra en `../project-standards/`:

- [`../project-standards/ai_rules.md`](../project-standards/ai_rules.md) — reglas de colaboración con IA
- [`../project-standards/style_guide.md`](../project-standards/style_guide.md) — colores, tipografía, componentes CSS, Git
- [`../project-standards/pcc_task_format.md`](../project-standards/pcc_task_format.md) — formato de tareas para cargar en PCC

> Este proyecto no usa GAS, Google Sheets ni patrón de login — los demás docs de `project-standards/` no aplican.

### Entorno de trabajo

- El desarrollo se realiza desde `C:\Users\gluna\Documents\Repos`
- No usar OneDrive/SharePoint como carpeta de desarrollo
- GitHub es la fuente principal para versionado y colaboración
- OneDrive/SharePoint queda reservado para documentación funcional: archivos compartidos, PDFs, presentaciones, actas e imágenes
