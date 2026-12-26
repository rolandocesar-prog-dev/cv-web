# Tareas — Rediseño oscuro del CV web

Cada tarea es un commit (Conventional Commits en español). Se marca `[x]` al terminarla.

## Hito R1 — Especificación

- [x] 1. Specs del rediseño (`requirements.md`, `design.md`, `tasks.md`).

## Hito R2 — Página

- [x] 2. Rediseño oscuro de la página en español e inglés: estructura nueva en `index.html`,
      `css/styles.css` reescrito con los tokens, `js/main.js` sin pestañas (se borra `tabs.js`),
      banner de consola con los colores nuevos, demo del RAG en `img/demo-rag.gif`, traducciones
      en `tools/en.json` y `en/index.html` regenerado (RF-01 a RF-11, RNF-01 a RNF-05).

## Hito R3 — Buscadores y redes

- [x] 3. Metadatos del tema oscuro (`theme-color`, `color-scheme`) y `lastmod` en el sitemap
      (RF-12.1, RF-12.3).
- [x] 4. Imagen de previsualización oscura: `img/og-image.svg` y `img/og-image.png` (RF-12.2).

- [x] 6. Verificación del sitio en Google Search Console: archivo `googlebf3e1cb51b9db208.html`
      en la raíz, tal como lo entrega Google (excluido de Prettier).

## Hito R4 — Cierre

- [x] 5. Verificación en escritorio y celular, en español e inglés (capturas, axe, enlaces a los
      PDF) y README actualizado (tipografías, dirección visual, estructura).

## Hito C — Caso en producción (2026-12)

Rama `feat/caso-erico`. No se fusiona a `main` hasta que Erico autorice su nombre, el enlace y
las pantallas (RF-13.7).

- [x] 7. Specs del caso en producción y de la experiencia con fechas (RF-13 a RF-19).
- [x] 8. Sección «en producción» con el caso de Erico, portada, panel, cifras, orden y rótulos,
      stack y metadatos, en español e inglés (RF-13.1 a RF-13.5, RF-14, RF-15, RF-17, RF-19).
- [x] 9. Pantallas con datos de demostración en el caso (RF-13.4).
- [x] 10. Experiencia con fechas en la trayectoria, en español e inglés (RF-16).
- [x] 11. Los dos PDF con la experiencia primero y el caso de Erico (RF-18).
- [x] 12. Verificación en escritorio y celular, en español e inglés (cabecera de 940 a 1000 px,
      axe, PDF) y README.
- [ ] 13. Testimonio de Erico (RF-13.6), cuando lo entregue.
- [x] 14. Publicar: fusionar a `main` con el permiso de Erico (RF-13.7; lo dio el 2026-12-18);
      si se publica otro día, poner esa fecha en el `lastmod` del sitemap.
- [x] 15. Imagen de previsualización con el caso en producción y `?v=4` (RF-20).

## Hito D — El portafolio le habla al negocio (2026-12-25)

Rama `feat/enfoque-negocio`, publicada el 2026-12-26 con la confirmación de Erico (RF-26.3) y el
permiso de Rolando. Cada tarea deja `en/index.html` al día (RF-29.1).

- [x] 16. Specs del cambio de enfoque (RF-21 a RF-29).
- [x] 17. Cabecera, portada, cifras y metadatos (RF-21.3, RF-22, RF-23, RF-24, RF-29.2).
- [x] 18. Problemas con sus demostraciones (RF-25).
- [x] 19. Caso de Erico, antes y ahora, y apps (RF-26).
- [x] 20. Cómo trabajo y contacto (RF-27, RF-22.3).
- [x] 21. Parte técnica en lista compacta y orden final (RF-21.2, RF-28).
- [x] 22. Imagen de previsualización con la promesa y `?v=5` (RF-29.3).
- [x] 23. Verificación en escritorio y celular, en español e inglés, y README.
- [x] 24. Publicar con el permiso de Rolando y de Erico; ese día, `lastmod` del sitemap. Rolando
      aprobó los textos el 2026-12-25 y avisó de la confirmación de Erico el 2026-12-26.
- [x] 25. Demostración del asistente con una ferretería ficticia, también en celular (RF-25.5), y su
      número de pruebas al día.

## Fuera de este cambio

- Regenerar `img/icons.svg` sin los símbolos que ya no se usan (`build-sprite.ps1`, en Windows).
- Foto profesional nueva (pendiente de Rolando).
- Registrar el sitio en Bing Webmaster Tools (con la cuenta de Rolando; se puede importar desde Search Console).
