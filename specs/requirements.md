# Requisitos — Rediseño oscuro del CV web («Dossier técnico»)

## Contexto

El CV web (`cv-web`, GitHub Pages) tiene hoy una dirección editorial crema y terracota. Se evaluaron
dos propuestas en un lienzo de diseño y Rolando eligió la **Propuesta A — Dossier técnico**: tema
oscuro, una sola tipografía sans con su mono, un solo acento ámbar y los proyectos presentados con
evidencia (pruebas, CI, cifras medidas) antes que con adjetivos.

Público (ampliado el 2026-12-25, ver RF-21): reclutadores y equipos técnicos que revisan el sitio
en escritorio y en celular, en español o en inglés.

## Alcance

- Dentro: `index.html`, `css/styles.css`, `js/`, la versión en inglés generada (`en/index.html` +
  `tools/en.json`), metadatos para buscadores y redes, imagen de previsualización y README.
- Fuera: el contenido y el diseño de los PDF del CV (`tools/generar_cv_pdf.py`); el texto del CV
  no cambia, así que los PDF siguen válidos y no se regeneran. El sprite `img/icons.svg` no se
  regenera (su script es de PowerShell); se usan solo los símbolos que ya contiene.

## Requisitos funcionales

### RF-01 Identidad visual

- RF-01.1 El sitio DEBE usar un tema oscuro único (fondo `#0c0d0f`), la tipografía Geist para el
  texto y Geist Mono para metadatos, y un solo color de acento (ámbar `#f0b450`).
- RF-01.2 El acento DEBE usarse solo para estado, cifras clave, etiquetas de sección y la acción
  principal; nunca como relleno decorativo.
- RF-01.3 El sitio NO DEBE usar degradados de fondo, emoji ni tarjetas con borde lateral de color.

### RF-02 Cabecera y navegación

- RF-02.1 La cabecera DEBE mostrar el nombre, los enlaces a las secciones y el cambio de idioma.
- RF-02.2 CUANDO el ancho de la ventana sea menor que 940 px, la navegación DEBE pasar al menú a
  pantalla completa existente (botón «Menú», cierre con «Cerrar», Escape o cualquier enlace).
- RF-02.3 La página DEBE conservar el enlace «Saltar al contenido principal».

### RF-03 Portada

- RF-03.1 La portada DEBE mostrar disponibilidad y ubicación, el nombre como único `h1`, el rol,
  la propuesta de valor, el resumen profesional actual y las acciones «Ver proyectos» y «Descargar
  CV (PDF)», más enlaces a GitHub y LinkedIn.
- RF-03.2 La portada DEBE mostrar un panel «estado de los repositorios» con los 7 proyectos
  propios, su número de pruebas y su CI, como tabla accesible (encabezados de columna y título).
- RF-03.3 Las cifras del panel DEBEN coincidir con las de las tarjetas de proyecto.

### RF-04 Cifras

- RF-04.1 La página DEBE mostrar las cuatro cifras actuales: 5+ años, 4 apps publicadas,
  7 proyectos abiertos con CI y 1.000+ pruebas automatizadas.

### RF-05 Caso principal: ecosistema de inventario

- RF-05.1 La página DEBE presentar la API de inventario, el panel web, el agente MCP y el escáner
  de facturas como un sistema, con la API al centro y la relación de cada cliente con ella.
- RF-05.2 El diagrama DEBE entenderse sin las líneas: los nodos son una lista con texto, cada
  conector lleva su etiqueta en texto (por ejemplo «HTTP · JWT») y las líneas son decorativas.

### RF-06 Proyectos

- RF-06.1 La página DEBE destacar el asistente RAG con su demo animada, su cifra medida (100 %), su
  stack y sus enlaces.
- RF-06.2 La página DEBE mostrar los otros 6 proyectos como tarjetas con área, título, descripción
  breve, una cifra medida, stack y enlaces (código y demo o prueba en línea).
- RF-06.3 La tarjeta de la API DEBE conservar la cuenta de demostración pública y la del panel, la
  indicación «Usar la cuenta de demostración».
- RF-06.4 La demo animada DEBE cargarse de forma diferida y con dimensiones reservadas.

### RF-07 Apps publicadas

- RF-07.1 La página DEBE listar GoPlus, GoPlus Driver, Llévame App y Llévame Driver con su
  categoría y sus enlaces a las tiendas, y la aclaración de que el lanzamiento comercial lo
  gestionó cada empresa. NO DEBE mostrar cifras de usuarios, descargas ni pedidos.

### RF-08 Stack e idiomas

- RF-08.1 La página DEBE mostrar las habilidades en tres grupos visibles a la vez (núcleo, IA y
  calidad, complementario), sin pestañas, e incluir los idiomas (español nativo, inglés técnico B1).

### RF-09 Trayectoria

- RF-09.1 La página DEBE mostrar la formación (Ingeniería en Sistemas en curso con su proyecto de
  grado, Técnico Superior del INCOS, bachillerato) y los otros trabajos con su stack.
- RF-09.2 El trabajo de grado DEBE llamarse «proyecto de grado».

### RF-10 Contacto y pie

- RF-10.1 La sección de contacto DEBE ofrecer correo (con asunto prellenado), teléfono, LinkedIn,
  GitHub y la descarga del CV en PDF.
- RF-10.2 El pie DEBE mostrar el año actual y el nombre completo.

### RF-11 Versión en inglés

- RF-11.1 `en/index.html` DEBE seguir generándose desde `index.html` con `npm run build:en`, sin
  textos en español visibles salvo los nombres propios de la lista `KEEP`.
- RF-11.2 La versión en inglés DEBE enlazar el PDF en inglés y el asunto del correo en inglés.

### RF-12 Buscadores y redes

- RF-12.1 La página DEBE declarar `color-scheme: dark` y un `theme-color` igual al fondo.
- RF-12.2 La imagen de previsualización (`img/og-image.png`, 1200×630) DEBE usar el nuevo estilo y
  el titular vigente; `img/og-image.svg` es su fuente editable.
- RF-12.3 El sitemap DEBE indicar la fecha de la última modificación de cada versión.
- RF-12.4 Se DEBEN conservar `canonical`, `hreflang`, Open Graph, Twitter y el JSON-LD `Person`.

## Requisitos no funcionales

- RNF-01 Adaptable: SIN desplazamiento horizontal desde 320 px; las cuadrículas pasan a una
  columna en celular y los objetivos táctiles miden al menos 44 px.
- RNF-02 Accesible: contraste de texto ≥ 4,5:1 (≥ 3:1 en texto de 24 px o más), foco visible,
  HTML semántico, y animaciones desactivadas CUANDO el usuario pida movimiento reducido.
- RNF-03 Sin dependencias nuevas de ejecución ni frameworks: HTML, CSS con variables y módulos ES.
- RNF-04 Calidad: `npm run check:en`, `npm run lint` y `npm run format:check` en verde (son los
  pasos del CI).
- RNF-05 Sin código muerto: se borran los módulos y estilos que el nuevo diseño ya no usa.

---

## Cambio 2026-12 — Caso en producción y experiencia con fechas

### Contexto

El CV abría con proyectos de demostración, y con la IA hoy cualquiera arma muchos proyectos: lo que
distingue es un sistema con usuarios reales. La galería de Erico Fotografías
(`ericofotografias.com`) está en producción desde el 2026-10-11: sus clientes eligen, pagan y
reciben sus fotos. Rolando es su único desarrollador desde agosto de 2026. El código es privado del
cliente y las galerías tienen fotos de menores (colegios y kínder).

Las cifras de uso salen de una consulta de solo lectura a la base de producción del 2026-12-17:
227 pedidos pagados, 920 fotos vendidas y 35 galerías con ventas. Como puede haber pedidos de
prueba, se publican redondeadas hacia abajo: **200+ pedidos pagados, 900+ fotos vendidas y 30+
eventos con ventas**. Los demás datos del caso se verificaron en el repositorio del cliente: en
línea el 2026-10-11 (constitución del 2026-09-18), 101 PR fusionados, 16 ADR, USD 6–12 al mes, una
galería de 741 fotos y la CI de ~24 a ~11 minutos por cambio.

Este cambio modifica RF-02.2 (el menú pasa de 860 a 940 px, porque la navegación suma un enlace y
ya no entra), RF-03, RF-04, RF-05, RF-07 y RF-09, y amplía el alcance a los PDF.

### Requisitos funcionales

#### RF-13 Caso en producción

- RF-13.1 Antes del ecosistema de inventario, la página DEBE tener la sección «01 / en producción»
  (`#production`) con el caso de Erico Fotografías: qué hace el sistema, el rol de Rolando (único
  desarrollador: requisitos, desarrollo, despliegue, operación y mantenimiento), el periodo
  (ago. 2026 — hoy), el stack y un enlace al sitio.
- RF-13.2 La sección DEBE mostrar las cifras de uso redondeadas hacia abajo, con su periodo, y los
  datos de operación: en línea desde, eventos con ventas, costo mensual y cambios publicados.
- RF-13.3 La sección DEBE incluir la bitácora «Lo que pasó en producción»: cada entrada con su
  fecha, lo que pasó y lo que se hizo, comprobable en el repositorio del cliente.
- RF-13.4 Las imágenes DEBEN ser pantallas con datos de demostración. La página NO DEBE mostrar
  ninguna foto real de las galerías.
- RF-13.5 La sección DEBE aclarar que el código es privado del cliente y ofrecer recorrerlo en una
  entrevista.
- RF-13.6 CUANDO Erico entregue su testimonio, la sección DEBE mostrarlo con su nombre. Mientras
  tanto, la página NO DEBE tener marcadores ni textos de relleno.
- RF-13.7 Este cambio NO DEBE fusionarse a `main` ni publicarse hasta que Erico autorice su nombre,
  el enlace y las pantallas.

#### RF-14 Portada y cifras (modifica RF-03 y RF-04)

- RF-14.1 La disponibilidad DEBE incluir los proyectos freelance.
- RF-14.2 La propuesta de valor y el resumen DEBEN mencionar el sistema en producción con clientes
  reales, y la acción principal DEBE llevar a `#production`.
- RF-14.3 El panel de la portada DEBE mostrar primero el sistema en producción (dominio, desde
  cuándo y estado) y después los 7 repos con sus pruebas y su CI, en dos tablas accesibles.
- RF-14.4 La fila de cifras DEBE mostrar cinco: 5+ años, 900+ fotos vendidas (con el acento), 4 apps
  publicadas en tiendas, 7 proyectos abiertos con CI y 1.000+ pruebas.

#### RF-15 Orden y rótulos (modifica RF-05 y RF-07)

- RF-15.1 Las secciones DEBEN numerarse en el orden nuevo, en la página y en el menú: 01 en
  producción, 02 ecosistema, 03 proyectos, 04 en tiendas, 05 stack, 06 trayectoria, 07 contacto.
- RF-15.2 La sección de apps NO DEBE rotularse «en producción»: el lanzamiento comercial lo gestionó
  cada empresa.
- RF-15.3 La navegación y el menú DEBEN incluir «En producción».

#### RF-16 Experiencia con fechas (modifica RF-09)

- RF-16.1 La trayectoria DEBE mostrar primero la experiencia y después la formación. Cada
  experiencia DEBE tener su periodo, su rol y el cliente o la empresa, de la más reciente a la más
  antigua.
- RF-16.2 Las fechas DEBEN ser las que confirme Rolando. Si un dato no se conoce, se muestra lo
  confirmado (por ejemplo, solo el año), nunca uno inventado.

#### RF-17 Stack

- RF-17.1 El núcleo DEBE incluir Next.js, Supabase y Cloudflare, que se usan en producción.

#### RF-18 PDF

- RF-18.1 Los dos PDF DEBEN poner la experiencia antes de las apps, con el caso de Erico primero y
  las mismas cifras redondeadas, y seguir en 2 páginas.

#### RF-19 Inglés y buscadores

- RF-19.1 Todo texto nuevo DEBE tener su entrada en `tools/en.json`, y `en/index.html` DEBE
  regenerarse.
- RF-19.2 La descripción, Open Graph y el JSON-LD DEBEN reflejar el sistema en producción y el stack
  nuevo, y el sitemap DEBE actualizar `lastmod`.

#### RF-20 Imagen de previsualización

- RF-20.1 `img/og-image.svg` y su PNG de 1200×630 DEBEN mostrar el caso en producción: la tarjeta de
  `ericofotografias.com` con las fotos vendidas y sus datos, con las mismas cifras redondeadas que la
  página (RF-13.2).
- RF-20.2 La línea bajo el titular DEBE decir que el software está en producción con clientes reales.
- RF-20.3 La versión de la dirección de la imagen DEBE subir a `?v=4` en `og:image` y
  `twitter:image`, en español y en inglés, para que las redes no sigan mostrando la anterior.

### Fuera de este cambio

- La página del caso completo y el GIF del recorrido (siguiente iteración).

---

## Cambio 2026-12-25 — El portafolio le habla al negocio

### Contexto

La página estaba escrita para reclutadores y equipos técnicos: en su texto no aparecían «problema»,
«solución» ni «negocio», no había ningún enlace a WhatsApp y, en el celular, el contacto quedaba 17
pantallas más abajo. Rolando quiere atraer primero a **negocios de Tarija y Bolivia**: quien entra
tiene que entender qué puede hacer por su negocio, a partir de los problemas que ya resolvió. Lo
técnico sigue en la página, al final, y los PDF no cambian: los lee quien contrata personal.

Datos confirmados por Rolando el 2026-12-25:

- Antes del sistema, Erico sacaba las fotos, coordinaba por WhatsApp, imprimía e iba a entregarlas;
  el cliente recién veía la foto impresa, sin poder elegir antes.
- De Radio Móvil Andaluz se muestra el desarrollo del sistema.
- Cobra por etapas, según cada entrega; no trabaja con precio cerrado. Después de publicar hay un
  tiempo de garantía (**un mes**), y mantenimiento opcional que se cobra aparte.
- Su servicio incluye el análisis y el asesoramiento completo al negocio, no solo el desarrollo.

Este cambio modifica el público de la página, RF-02 (navegación), RF-03 y RF-14 (portada y
cifras), RF-05 y RF-06 (ecosistema y proyectos), RF-07, RF-10, RF-13, RF-15 y RF-20.

### Requisitos funcionales

#### RF-21 Público y orden

- RF-21.1 La página DEBE dirigirse primero a dueños de negocios y empresas de Tarija y Bolivia. El
  texto anterior a la parte técnica DEBE hablar del problema del visitante, sin siglas técnicas ni
  nombres de tecnologías.
- RF-21.2 El orden DEBE ser: portada, cifras, problemas, caso real, apps, cómo trabajo, contacto y,
  después, la parte técnica (proyectos, stack y trayectoria).
- RF-21.3 Las secciones NO se numeran. La navegación y el menú DEBEN mostrar «Qué resuelvo»,
  «Casos», «Cómo trabajo», «Contacto» y «CV y código». CUANDO la ventana mida menos de 1000 px, la
  navegación DEBE pasar al menú (antes 940 px, RF-02.2), con el cambio de idioma dentro de él.

#### RF-22 Contacto por WhatsApp

- RF-22.1 La cabecera, la portada, el cierre de los problemas y el contacto DEBEN tener un enlace a
  WhatsApp con el mensaje ya empezado.
- RF-22.2 MIENTRAS el visitante recorra la página, el enlace de la cabecera DEBE seguir a la vista,
  en escritorio y en celular.
- RF-22.3 La sección de contacto DEBE preguntar por el problema del visitante y ofrecer WhatsApp
  (acción principal), teléfono y correo.

#### RF-23 Portada (modifica RF-03 y RF-14)

- RF-23.1 El `h1` DEBE ser una promesa dirigida al visitante. El nombre queda en la cabecera, en el
  título de la página y en el pie.
- RF-23.2 La portada DEBE contar el antes y el ahora de un cliente real, con la cifra redondeada de
  RF-13.2, y mostrar las pantallas de ese sistema con datos de demostración (RF-13.4).

#### RF-24 Cifras (modifica RF-04 y RF-14.4)

- RF-24.1 La fila de cifras DEBE mostrar cuatro que le importen a un negocio: 900+ fotos vendidas,
  3 semanas de desarrollo, USD 6–12 al mes en servidores y 4 apps publicadas.
- RF-24.2 El costo mensual DEBE rotularse como costo de los servidores, para que no se confunda con
  el precio del trabajo de Rolando.

#### RF-25 Problemas

- RF-25.1 La sección `#problems` DEBE mostrar seis problemas. Cada uno: el problema con las palabras
  de un cliente, la solución en una o dos frases y dónde verla.
- RF-25.2 Cada problema DEBE decir si la solución es de un cliente real o una demostración. Un
  proyecto propio NO DEBE presentarse como trabajo para un cliente.
- RF-25.3 CUANDO el visitante abra una demostración, DEBE verla en la misma página con una
  explicación sin jerga. SI no hay JavaScript, el enlace DEBE abrir la imagen.
- RF-25.4 Al final, la sección DEBE invitar a escribir a quien no encuentre su problema.
- RF-25.5 Cada demostración DEBE mostrar una situación que el dueño de un negocio reconozca, con datos
  ficticios, y DEBE leerse en un celular sin ampliar la imagen. La explicación DEBE decir que el
  negocio es ficticio.

#### RF-26 Caso real (modifica RF-13)

- RF-26.1 `#production` DEBE comparar cómo trabajaba Erico antes y cómo trabaja ahora, solo con lo
  que confirmó Rolando, y mostrar el resultado con las cifras redondeadas de RF-13.2.
- RF-26.2 La bitácora DEBE pasar a ser «Lo que resolví después de publicarlo»: cada entrada, un
  problema y su solución, comprobables en el repositorio del cliente. Lo que solo interesa a un
  equipo técnico pasa a la parte técnica.
- RF-26.3 Este cambio NO DEBE publicarse hasta que Erico confirme el relato de cómo trabajaba antes
  y la mención de la compra de galerías completas.

#### RF-27 Cómo trabajo

- RF-27.1 `#process` DEBE explicar el servicio en cinco pasos: análisis del negocio, plan por
  etapas, construcción con pruebas del cliente, publicación con garantía y acompañamiento.
- RF-27.2 DEBE decir que se cobra por etapas según cada entrega y que el mantenimiento se cobra
  aparte, y que la garantía dura un mes desde la publicación. MIENTRAS Rolando no los defina, NO
  DEBE mostrar precios.

#### RF-28 Parte técnica (modifica RF-05, RF-06 y RF-10)

- RF-28.1 Después del contacto, `#projects` DEBE presentarse a equipos técnicos y reclutadores, con
  el CV en PDF, el correo con el asunto prellenado, GitHub y LinkedIn.
- RF-28.2 El caso de Erico (código privado) y los 7 proyectos abiertos DEBEN mostrarse en una lista
  compacta: qué demuestra cada uno, su stack y sus enlaces, con el número de pruebas de cada
  proyecto abierto.
- RF-28.3 La API DEBE conservar su cuenta de demostración pública.
- RF-28.4 La entrada de Radio Móvil Andaluz DEBE describir solo el desarrollo del
  sistema.

#### RF-29 Inglés, buscadores y redes

- RF-29.1 Todo texto nuevo DEBE tener su traducción, incluido el mensaje de WhatsApp.
- RF-29.2 El título, la descripción, Open Graph y Twitter DEBEN hablarle al negocio y nombrar Tarija
  y Bolivia.
- RF-29.3 `img/og-image.svg` y su PNG DEBEN mostrar la promesa de la portada, con la versión `?v=5`
  en las dos páginas.
