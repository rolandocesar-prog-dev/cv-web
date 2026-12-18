# Portfolio — Rolando César Vásquez Tavera

Sitio estático de CV / portfolio. HTML semántico, CSS moderno con tokens y JavaScript en módulos ES, sin frameworks ni build.

Dirección visual «Dossier técnico»: tema oscuro, Geist + Geist Mono y un solo acento ámbar. Los requisitos, el diseño y el plan de cada cambio están en [`specs/`](./specs).

## Stack

- HTML5 + CSS3 (custom properties)
- JavaScript ES Modules (vanilla)
- Iconos self-hosted (sprite SVG)
- Geist + Geist Mono (Google Fonts)

## Estructura

```
cv-web/
├── index.html           (versión en español, la fuente)
├── en/index.html        (versión en inglés, generada: no se edita a mano)
├── css/styles.css
├── js/
│   ├── main.js
│   └── modules/         (header, menú, revelado, año, volver arriba, banner)
├── img/
│   ├── icons.svg        (sprite SVG)
│   ├── icons-src/       (SVG fuente para regenerar el sprite)
│   ├── og-image.png     (previsualización al compartir)
│   ├── og-image.svg     (fuente editable del PNG)
│   ├── demo-rag.gif     (demo del asistente RAG, copia de su repositorio)
│   ├── erico-galeria.webp (pantalla del caso en producción, con datos de demostración)
│   ├── erico-pago.webp  (pantalla de pago del mismo caso)
│   ├── perfil-web.webp  (foto del JSON-LD)
│   └── perfil.ico
├── tools/
│   ├── build-en.mjs      (genera en/index.html)
│   ├── en.json           (traducciones de la página)
│   ├── generar_cv_pdf.py (genera los dos PDF del CV)
│   ├── cv_en.py          (contenido en inglés del PDF)
│   └── requirements.txt
├── specs/                (requisitos, diseño y tareas de cada cambio)
├── CV_Rolando_Vasquez_Tavera.pdf
├── CV_Rolando_Vasquez_Tavera_EN.pdf
├── robots.txt
├── sitemap.xml
└── README.md
```

## Uso local

Abre `index.html` directamente en el navegador o sírvelo con cualquier servidor estático de tu preferencia.

> El sitio usa módulos ES nativos (`type="module"`), por lo que algunas funciones requieren servirse vía HTTP en lugar de abrirse como archivo local (`file://`).

## Versión en inglés

`en/index.html` se genera desde `index.html` con las traducciones de `tools/en.json`. Tras cambiar
la página en español, actualiza la tabla y vuelve a generarla:

```bash
npm run build:en
```

El script falla si queda un texto en español sin traducir o una traducción que ya no se usa, y el
CI comprueba con `npm run check:en` que `en/index.html` esté al día.

## Caso en producción

La sección «en producción» muestra Erico Fotografías, el sistema de un cliente real. Su código es
privado: aquí solo hay texto y dos pantallas.

- Las pantallas (`img/erico-*.webp`, 780×1688) salen del sistema corriendo en local con los datos
  de demostración del proyecto. **Nunca se usan fotos de las galerías reales**: muchas son de
  colegios.
- Las cifras salen de la base de producción y se publican redondeadas hacia abajo (900+ fotos
  vendidas, 200+ pedidos, 30+ eventos con ventas), porque puede haber pedidos de prueba. Están en
  la portada, en la sección del caso, en `tools/en.json` y en los dos PDF: al actualizarlas,
  cambia todos esos lugares.

## CV en PDF

`CV_Rolando_Vasquez_Tavera.pdf` (español) y `CV_Rolando_Vasquez_Tavera_EN.pdf` (inglés) se generan
con ReportLab desde `tools/generar_cv_pdf.py`. El contenido en español está en ese script y el
inglés en `tools/cv_en.py`: al cambiar uno, cambia también el otro y vuelve a generarlos:

```bash
python -m venv tools/.venv
tools/.venv/Scripts/pip install -r tools/requirements.txt   # Linux/macOS: tools/.venv/bin/
tools/.venv/Scripts/python tools/generar_cv_pdf.py
```

## Imagen de previsualización

`img/og-image.png` (1200×630) es la que usan LinkedIn, WhatsApp y X. `img/og-image.svg` es su fuente editable: tras cambiarla, vuelve a exportarla a PNG a 1200×630 con las fuentes Geist y Geist Mono disponibles (por ejemplo, abriéndola en un navegador con las fuentes instaladas y capturándola con Playwright); sin ellas el texto cambia de tipografía.

Las redes guardan la imagen según su dirección: al cambiarla, sube también la versión `?v=N` de `og:image` y `twitter:image` en `index.html` (hoy `?v=3`) y vuelve a generar la versión en inglés; si no, LinkedIn sigue mostrando la anterior. Para refrescarla en LinkedIn: [Post Inspector](https://www.linkedin.com/post-inspector/).

Las cifras de pruebas del panel de la portada y de las tarjetas están escritas en `index.html`: si cambia el número de pruebas de un proyecto, actualiza las dos y el total de la sección de cifras.

## Licencia

MIT — ver [LICENSE](./LICENSE).
