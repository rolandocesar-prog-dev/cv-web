# Diseño — Rediseño oscuro del CV web

## 1. Decisiones

| Tema                     | Decisión                                                               | Motivo                                                                                                  |
| ------------------------ | ---------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| Tema                     | Solo oscuro (`color-scheme: dark`)                                     | Es la propuesta elegida; un tema claro sería otro diseño que mantener.                                  |
| Tipografía               | Geist + Geist Mono (Google Fonts, `display=swap`)                      | Sans neutra y técnica con mono de la misma familia; reemplaza a Newsreader, Manrope y JetBrains Mono.   |
| Datos del panel de repos | Escritos en el HTML                                                    | Sin llamadas a la API de GitHub: sin límites de uso, sin JS para el contenido y legible por buscadores. |
| Demo del asistente RAG   | Copia propia en `img/demo-rag.gif` (960×720, 0,2 MB), `loading="lazy"` | Sin depender de otro repositorio; el tamaño reservado evita saltos de diseño.                           |
| Habilidades              | Tres grupos visibles, sin pestañas                                     | Se lee de un vistazo; se elimina `js/modules/tabs.js`.                                                  |
| Navegación en celular    | Se reutiliza el menú a pantalla completa (`js/modules/menu.js`)        | Ya es accesible (foco, Escape, bloqueo del fondo en iOS).                                               |
| Iconos                   | Flechas de texto (↗ ↓ →) y los símbolos existentes del sprite          | El sprite se genera con PowerShell; no se regenera en este cambio.                                      |
| PDF                      | Sin cambios                                                            | El contenido del CV no cambia; solo cambia la presentación web.                                         |

## 2. Tokens (`:root` en `css/styles.css`)

```css
--bg: #0c0d0f; /* fondo */
--bg-raised: #121417; /* paneles y tarjetas destacadas */
--bg-card: #0f1013; /* tarjetas */
--line: #23262b; /* bordes */
--line-strong: #3a3e45; /* bordes de botones y nodos */
--text: #ecedee; /* 16,9:1 sobre --bg */
--text-soft: #c4c8cd; /* stack, 11,6:1 */
--text-muted: #9ba1a8; /* textos secundarios, 7,3:1 */
--text-faint: #8a9098; /* etiquetas pequeñas, 5,9:1 */
--accent: #f0b450; /* ámbar, 10,8:1; texto sobre ámbar: --bg */
```

Escala: contenedor de 1200 px con margen lateral `clamp(16px, 4vw, 48px)`; secciones con
`clamp(64px, 8vw, 112px)` de relleno vertical; títulos con `clamp()`.

## 3. Estructura de la página

```
header.header            nombre · nav (≥ 940 px) · English · botón Menú (< 940 px)
nav#site-menu.menu       menú a pantalla completa (sin cambios de comportamiento)
main#main
  section#hero           disponibilidad · h1 · rol y propuesta · resumen · acciones
                         + aside.repo-status (table con caption)
  section.figures        ul de 4 cifras
  section#ecosystem      01 / caso principal — ul.eco de 4 nodos; conectores con etiqueta y líneas por CSS
  section#projects       02 / proyectos — article.featured (RAG + GIF) + 6 article.project-card
  section#apps           03 / en producción — 4 apps con enlaces a tiendas
  section#skills         04 / stack — núcleo · IA y calidad · complementario · idiomas
  section#education      05 / trayectoria — formación + otros trabajos (filas con etiqueta)
  section#contact        06 / contacto — CTA, correo, teléfono, LinkedIn, GitHub, CV
footer.footer            © año · nombre
button.back-to-top
```

Los `id` de las secciones existentes se conservan (`hero`, `projects`, `apps`, `skills`,
`education`, `contact`) para no romper enlaces ya compartidos; `about` desaparece porque su
contenido pasa a la portada y a las cifras.

## 4. CSS

Un solo `css/styles.css`, por bloques en este orden: tokens, base y reset, utilidades (`.container`,
`.sr-only`, `.mono`, `.skip-link`, `.reveal`), botones y enlaces, cabecera, menú, portada y panel de
repos, cifras, ecosistema, proyectos, apps, stack, trayectoria, contacto, pie, volver arriba y
movimiento reducido. Nomenclatura `bloque__elemento--modificador`, como hasta ahora.

Diseño adaptable sin consultas de medios salvo en la cabecera (940 px), en el diagrama del
ecosistema (760 px: en celular se apila en una columna con conectores verticales) y en los datos
del caso en producción (480 px: de una a dos columnas fijas, para que no quede una celda vacía): flex con `flex-wrap` y
cuadrículas `repeat(auto-fit, minmax(min(Npx, 100%), 1fr))`. Las líneas entre celdas se dibujan con
`gap: 1px` sobre el color de borde, para que no queden bordes sueltos al apilarse.

## 5. JavaScript

`js/main.js` inicia `header`, `menu`, `reveal`, `year`, `back-to-top` y `console-banner` (con los
colores nuevos). Se borra `tabs.js`. El contenido no depende de JS: sin JS todo es visible porque
`.reveal` solo se oculta con la clase `js` en `<html>`.

## 6. Inglés

Se mantiene `tools/build-en.mjs` sin cambios de lógica. Cada texto nuevo lleva su entrada en
`tools/en.json`, **también los que no tienen tildes** (el script solo detecta español por las
tildes, así que «Trayectoria» pasaría sin traducir). El script falla si sobra una entrada, lo que
limpia las que ya no se usan. Se conservan los textos exactos que el script reemplaza (`swap`): el
enlace `.lang-switch`, el `href` del PDF, el asunto `Oportunidad%20laboral` y los
`data-label-open/close` del menú.

Comprobación adicional: tras generar, se buscan en `en/index.html` palabras españolas frecuentes
sin tilde (`de`, `con`, `para`, `pruebas`, `proyectos`…) fuera de los nombres propios.

## 7. Buscadores

- `<meta name="theme-color" content="#0c0d0f">` y `<meta name="color-scheme" content="dark">`.
- `sitemap.xml` con `<lastmod>` en las dos URL.
- `img/og-image.svg` rehecha en oscuro con el titular vigente y exportada a PNG 1200×630 con
  Chromium (Playwright) y las fuentes Geist locales.
- La dirección de la imagen lleva una versión (`og-image.png?v=N`): LinkedIn y otras redes guardan
  la imagen por su dirección y solo la vuelven a descargar si esta cambia.

## 8. Verificación

1. `npm run build:en`, `npm run check:en`, `npm run lint`, `npm run format:check`.
2. Capturas con Playwright a 1440 px y a 390 px, en español y en inglés: sin desplazamiento
   horizontal, sin textos cortados.
3. axe (WCAG A/AA) sin violaciones críticas ni graves.
4. Enlaces a los dos PDF presentes y con `download`.

## 9. Caso en producción (cambio 2026-12)

| Tema           | Decisión                                                                                                                                                                      | Motivo                                                                              |
| -------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------- |
| Ubicación      | Sección nueva `#production` antes de `#ecosystem`; los `id` existentes no cambian                                                                                             | Es la evidencia más fuerte, y los enlaces ya compartidos siguen funcionando.        |
| Cifras de uso  | Redondeadas hacia abajo, con su periodo: 900+, 200+ y 30+                                                                                                                     | Puede haber pedidos de prueba; además siguen siendo ciertas cuando crecen.          |
| Pantallas      | Capturas del sistema en local con los datos de ejemplo del seed, en WebP con tamaño reservado. Respaldo: las pantallas del diseño B, con la leyenda «Diseño de las pantallas» | Las galerías reales tienen fotos de menores; los datos del seed no tienen personas. |
| Código         | Privado del cliente: «lo recorro contigo en una entrevista»                                                                                                                   | Convierte la falta de código en una invitación.                                     |
| Datos del caso | `dl.case-facts` en cuadrícula con líneas de 1 px (`gap: 1px` sobre `--line`)                                                                                                  | El mismo recurso que el resto del sitio; se apila solo en celular.                  |
| Bitácora       | Reutiliza `.rows` (fecha + título + texto)                                                                                                                                    | El patrón ya existe en la trayectoria.                                              |
| Panel          | Dos `table` dentro de `.repo-status`: producción y código abierto                                                                                                             | Cada tabla tiene sus propios encabezados; más simple que grupos de filas.           |
| Testimonio     | `figure.quote` solo cuando exista el texto de Erico                                                                                                                           | Nada de relleno en la página.                                                       |
| PDF            | Experiencia antes de las apps; los 4 trabajos chicos pasan a la experiencia independiente                                                                                     | Mantener las 2 páginas con el caso nuevo.                                           |

Estructura nueva de `main#main`:

```
section#hero        disponibilidad (con freelance) · h1 · propuesta · resumen · acciones
                    + aside.repo-status (tabla «en producción» + tabla «código abierto»)
section.figures     ul de 5 cifras (900+ fotos vendidas con el acento)
section#production  01 / en producción — article.featured (caso + pantallas) + bitácora
section#ecosystem   02 / ecosistema
section#projects    03 / proyectos
section#apps        04 / en tiendas
section#skills      05 / stack (Next.js, Supabase y Cloudflare al núcleo)
section#education   06 / trayectoria — experiencia con fechas + formación
section#contact     07 / contacto
```

CSS: un bloque «En producción» entre «Secciones» y «Ecosistema» (`.case-facts`, `.phones`,
`.phone`, `.case-log`), y en el bloque de la portada, la línea entre las dos tablas del panel.

Verificación: la de §8, más la cabecera entre 940 y 1000 px (la navegación con un enlace más no
debe partirse ni empujar el botón de idioma).

Imagen de previsualización (RF-20): la izquierda no cambia de lugar (disponibilidad, nombre,
titular y cifras), con la línea «Software en producción con clientes reales.». El panel de la
derecha deja la lista de repositorios y pasa a ser la tarjeta del caso: `ericofotografias.com` en la
barra, «● en producción», **900+** grande con el acento, «fotos vendidas en más de 200 pedidos» y
tres filas (en línea desde, eventos con ventas, costo al mes). El acento queda solo en 900+, como en
la portada; las cifras de abajo siguen siendo 4 apps, 7 proyectos con CI y 1.000+ pruebas. Se
exporta desde el SVG insertado en una página con Geist y Geist Mono de Google Fonts, capturada con
Playwright a 1200×630 cuando `document.fonts` confirma las dos fuentes.

## 10. El portafolio le habla al negocio (cambio 2026-12-25)

| Tema                | Decisión                                                                                                                       | Motivo                                                                                                                                       |
| ------------------- | ------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------------------------------------------------------------------------------------- |
| Dos públicos        | Una sola página: primero el negocio; la parte técnica va después del contacto, con su propio encabezado                        | Quien tiene un negocio termina en el contacto y no recorre lo técnico; el reclutador llega con «CV y código».                                |
| Titular             | «Dime qué te quita tiempo en tu negocio. Yo construyo el sistema que lo resuelve.»                                             | Nombra el problema del visitante y lleva directo a la acción principal.                                                                      |
| Acción principal    | Enlace `wa.me` con el mensaje ya empezado; en la cabecera fija, un botón corto                                                 | Es el canal que usan los negocios de Tarija. Al estar en la cabecera, el contacto queda siempre a mano sin un botón flotante sobre el texto. |
| Panel de la portada | Las dos pantallas del sistema de Erico en lugar de la tabla de repositorios                                                    | Un producto que se entiende de un vistazo; las pruebas y la CI pasan a la lista técnica.                                                     |
| Demostraciones      | GIF propio en `img/`, dentro de un `dialog` por problema; el enlace apunta a la imagen y `js/modules/demos.js` abre el diálogo | El visitante no sale a GitHub. Sin JavaScript, el enlace sigue sirviendo. El texto vive en el HTML, así que `build-en` lo traduce.           |
| Rótulos de los GIF  | Se recortan los que traen los de inventario y facturas; la explicación va en el diálogo                                        | Estaban escritos para técnicos («una sola consulta, queda en la dirección») y solo en español.                                               |
| Caso real           | Dos listas ordenadas, «Antes» y «Ahora», lado a lado                                                                           | La comparación se entiende sin leer un párrafo.                                                                                              |
| Proyectos           | Lista compacta de 8 filas; se quitan el diagrama del ecosistema, la tarjeta destacada del RAG y la cuadrícula                  | Ocupaban más de 5 pantallas en celular y repetían lo que ya muestran los problemas. El detalle está en el README de cada repositorio.        |
| `id` de secciones   | Nuevos: `problems` y `process`. Se conservan los demás; `ecosystem` desaparece y su enlace abre el inicio de la página         | No romper enlaces ya compartidos.                                                                                                            |

Estructura nueva:

```
header.header        nombre · nav · English · botón de WhatsApp · Menú
main#main
  section#hero       h1 con la promesa · antes y ahora de un cliente · WhatsApp + «Ver qué resuelvo»
                     + figure con dos pantallas
  section.figures    ul de 4 cifras
  section#problems   ul de 6 problemas · un dialog por demostración · invitación a escribir
  section#production «Antes» / «Ahora» · resultado · «Lo que resolví después de publicarlo»
  section#apps       GoPlus y Llévame
  section#process    ol de 5 pasos
  section#contact    WhatsApp · teléfono · correo
  section#projects   «Para equipos técnicos y reclutadores»: CV, correo, GitHub, LinkedIn · ul de 8 filas
  section#skills     sin cambios
  section#education  sin cambios de estructura
footer.footer
```

Demostraciones: `tools/recortar_demos.py` prepara los GIF desde los otros repositorios. Los de
inventario, facturas y asistente tienen una versión para celular (`source` de `picture`, por debajo
de 700 px), porque la de escritorio no se lee en una pantalla angosta. La del asistente ya no
pregunta por Kubernetes: es una ferretería ficticia, grabada en su repositorio en los dos tamaños, y
se copia sin recortar. En celular la imagen ocupa todo el ancho del diálogo, con un alto máximo de
`100dvh − 168px`: se ve entera, se lee y la explicación asoma debajo.

Cabecera: navegación desde 1000 px; por debajo, el idioma pasa al menú. Por debajo de 380 px se
oculta la marca «rv» y el botón se angosta, para que entren el nombre, el botón y el menú también en
inglés.

CSS: desaparecen los bloques del panel de repositorios, los datos del caso, el ecosistema, las
tarjetas de proyecto y los estilos de portada sin uso; se agregan «Problemas», «Demostraciones»,
«Cómo trabajo» y «Lista técnica». La cabecera cambia de menú a navegación en el ancho en que caben
el nombre, los cinco enlaces, el idioma y el botón, medido con Playwright.

Verificación: la de §8, más el botón de WhatsApp visible en la cabecera a 320, 360 y 390 px, los
diálogos con teclado (abrir, Escape, foco de vuelta en el enlace) y los enlaces a las
demostraciones sin JavaScript.
