[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español**

# perfil-da-empresa-no-google

[![Contenido: CC BY 4.0](https://img.shields.io/badge/Contenido-CC%20BY%204.0-lightgrey.svg)](LICENSE) [![Código: MIT](https://img.shields.io/badge/C%C3%B3digo-MIT-yellow.svg)](LICENSE-CODE) [![validate](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml/badge.svg)](https://github.com/LucasFerrazSEO/perfil-da-empresa-no-google/actions/workflows/validate.yml)

Lista curada de los **límites y reglas del Perfil de Empresa de Google,
campo por campo**: nombre, categorías, descripción, fecha de apertura,
dirección, área de servicio, horario, teléfono, sitio web, enlaces de
reserva y de redes sociales, atributos, servicios, productos, fotos,
vídeos, publicaciones, preguntas y respuestas, reseñas, respuestas, chat,
elegibilidad y suspensión. Para cada uno de los 26 campos da el límite o
tamaño y el formato, lo que no está permitido o puede llevar a retirada o
suspensión, cómo completarlo según las directrices de Google o un estudio
público con autor y año, el enlace al Centro de Ayuda de Google y la fecha
de la verificación.

Creado y mantenido por [Lucas Ferraz](https://lucasferraz.com), especialista en SEO y Generative Engine Optimization en Brasil, con contenido bajo CC BY 4.0 y código bajo la licencia MIT. Para citarlo, usa **Cite this repository** en GitHub (`CITATION.cff`).

> **Esta lista no promete posiciones ni resultados.** Resume lo que
> Google publica. Google cambia límites y políticas sin aviso: revisa la
> página del Centro de Ayuda enlazada antes de confiar en un número.

## Resumen rápido

| | |
|---|---|
| Qué es | Lista curada de los límites y reglas de cada campo del Perfil de Empresa de Google, con la orientación de Google para completar cada uno |
| Para quién | Profesionales de SEO local, agencias y empresas que gestionan su propio perfil en Brasil o en otro país |
| Problema que resuelve | Saber, antes de editar un perfil, el límite de caracteres, el formato aceptado y lo que puede suspender el perfil, con el enlace oficial |
| Qué incluye | 26 campos con límite, formato, prohibiciones, recomendaciones con fuente y enlaces del Centro de Ayuda en portugués, inglés y español, la lista de lo que quedó fuera y el mismo contenido en CSV y JSON |
| Fuentes | Centro de Ayuda de Google, política de contribuciones de Google Maps, documentación de la API del Perfil de Empresa y estudios públicos de BrightLocal (2025, 2026) y Marketing Science (2017) |
| Idioma del contenido | Portugués de Brasil, inglés y español |
| Superficies relacionadas | Resultados locales de la Búsqueda de Google, Google Maps, AI Overviews, AI Mode, Gemini |
| Limitaciones | Google cambia límites sin aviso; algunos ni se publican. Ver [Limitaciones](#limitaciones) |
| Licencia | Contenido CC BY 4.0, código MIT |
| Autor | [Lucas Ferraz](https://lucasferraz.com) ([ORCID](https://orcid.org/0009-0004-1265-7226)), fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com), agencia de SEO y GEO con sede en Belo Horizonte, Brasil, que atiende a empresas de todo Brasil y a brasileños con empresa en cualquier país |
| Cómo citar | `Cite this repository` (`CITATION.cff`), ids estables de campo como `descricao` o `categorias` |

## Contenido

- [Resumen rápido](#resumen-rápido)
- [Límites por campo](#límites-por-campo)
- [Cómo leer cada campo](#cómo-leer-cada-campo)
- [Campos](#campos)
- [Evaluado y dejado fuera](#evaluado-y-dejado-fuera)
- [Preguntas frecuentes](#preguntas-frecuentes)
- [Limitaciones](#limitaciones)
- [Método](#método)
- [Formatos de archivo](#formatos-de-archivo)
- [Repositorios relacionados](#repositorios-relacionados)
- [Cómo contribuir](#cómo-contribuir)
- [Autor](#autor)
- [Licencia](#licencia)

## Límites por campo

<!-- BEGIN:matrix -->
| Campo | Límite o tamaño | Ayuda oficial |
|---|---|---|
| [Nombre de la empresa](#nombre-de-la-empresa) | Sin límite de caracteres publicado por Google; la regla es el nombre real | [ayuda](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Categorías](#categorías) | 1 categoría principal y hasta 9 adicionales (10 en total) | [ayuda](https://support.google.com/business/answer/7249669?hl=pt-BR) |
| [Descripción](#descripción) | 750 caracteres | [ayuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Fecha de apertura](#fecha-de-apertura) | Mes y año; en el pasado o hasta 1 año en el futuro | [ayuda](https://support.google.com/business/answer/9174409?hl=pt-BR) |
| [Dirección](#dirección) | Hasta 5 líneas de dirección (API); sin límite de caracteres publicado | [ayuda](https://support.google.com/business/answer/2853879?hl=pt-BR) |
| [Área de servicio](#área-de-servicio) | Hasta 20 áreas; límite total de unas 2 horas en coche desde la sede; sin radio | [ayuda](https://support.google.com/business/answer/9157481?hl=pt-BR) |
| [Horario de apertura](#horario-de-apertura) | Sin límite numérico publicado; horario regular de atención al cliente | [ayuda](https://support.google.com/business/answer/3038177?hl=pt-BR) |
| [Horario especial](#horario-especial) | Hasta 6 días seguidos; cada conjunto de horas hasta 24 horas | [ayuda](https://support.google.com/business/answer/6303076?hl=pt-BR) |
| [Más horarios](#más-horarios) | Un conjunto por tipo de servicio; los tipos disponibles dependen de la categoría | [ayuda](https://support.google.com/business/answer/9876800?hl=pt-BR) |
| [Teléfono](#teléfono) | 1 principal y hasta 2 adicionales; móvil o fijo, sin fax | [ayuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Sitio web](#sitio-web) | 1 URL; sin tamaño máximo publicado | [ayuda](https://support.google.com/business/answer/3039617?hl=pt-BR) |
| [Enlaces de reserva, pedido y menú](#enlaces-de-reserva-pedido-y-menú) | Hasta 10 enlaces por categoría de enlace (cita, reserva, pedido) y 1 enlace de menú o de servicios | [ayuda](https://support.google.com/business/answer/6218037?hl=pt-BR) |
| [Enlaces de redes sociales](#enlaces-de-redes-sociales) | 1 enlace por plataforma: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X y YouTube | [ayuda](https://support.google.com/business/answer/13580646?hl=pt-BR) |
| [Atributos](#atributos) | Sin número máximo publicado; los atributos disponibles dependen del país y la categoría | [ayuda](https://support.google.com/business/answer/9049526?hl=pt-BR) |
| [Servicios](#servicios) | Sin límite en el Centro de Ayuda; la API recomienda nombres de hasta 140 caracteres y descripciones de hasta 250, y limita la descripción del servicio estructurado a 300 | [ayuda](https://support.google.com/business/answer/9455399?hl=pt-BR) |
| [Productos](#productos) | Editor de productos solo en EE. UU., Canadá, Reino Unido e Irlanda; límites de nombre, descripción y precio no publicados en el Centro de Ayuda | [ayuda](https://support.google.com/business/answer/9124203?hl=pt-BR) |
| [Fotos](#fotos) | JPG o PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px | [ayuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Logotipo y foto de portada](#logotipo-y-foto-de-portada) | Mismas reglas que las fotos: JPG o PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px | [ayuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Vídeos](#vídeos) | Hasta 30 segundos, hasta 75 MB, resolución de 720p o más | [ayuda](https://support.google.com/business/answer/6103862?hl=pt-BR) |
| [Publicaciones (novedades, ofertas y eventos)](#publicaciones-novedades-ofertas-y-eventos) | Límite de caracteres no publicado; las publicaciones con más de 6 meses se archivan, salvo periodo definido; un evento sin horario dura 24 horas | [ayuda](https://support.google.com/business/answer/7342169?hl=pt-BR) |
| [Preguntas y respuestas](#preguntas-y-respuestas) | La API de preguntas y respuestas se discontinuó el 3 de noviembre de 2025; el Centro de Ayuda no publica el fin ni un sustituto de la función | [ayuda](https://developers.google.com/my-business/content/sunset-dates) |
| [Solicitud de reseñas](#solicitud-de-reseñas) | Sin límite de cantidad; la solicitud se hace con el enlace o código QR oficial del perfil, y quien reseña necesita una Cuenta de Google | [ayuda](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR) |
| [Respuestas a reseñas](#respuestas-a-reseñas) | Límite de caracteres no publicado; la respuesta pasa por revisión de política, en general en hasta 10 minutos y a veces hasta 30 días | [ayuda](https://support.google.com/business/answer/3474050?hl=pt-BR) |
| [Chat y mensajes](#chat-y-mensajes) | El chat y el historial de llamadas salieron del perfil el 31 de julio de 2024; para cuentas elegibles, Google menciona contacto por SMS o WhatsApp | [ayuda](https://support.google.com/business/answer/14919062?hl=en) |
| [Elegibilidad y propiedad del perfil](#elegibilidad-y-propiedad-del-perfil) | Un perfil por empresa y por local; solo el dueño o un representante autorizado lo verifica y gestiona | [ayuda](https://support.google.com/business/answer/13763036?hl=pt-BR) |
| [Suspensión y apelación](#suspensión-y-apelación) | Una apelación por suspensión, por la herramienta oficial; plazo de respuesta no publicado | [ayuda](https://support.google.com/business/answer/4569145?hl=pt-BR) |
<!-- END:matrix -->

## Cómo leer cada campo

- **Límite o tamaño.** El número que publica Google. Cuando Google no
  publica ninguno, la lista lo dice en lugar de repetir números no
  oficiales.
- **No permitido.** Lo que prohíben las directrices y políticas de Google
  para el campo, incluido lo que puede llevar a retirada o suspensión.
- **Cómo completarlo.** Solo con fuente: una directriz de Google (escrita
  como "Google indica") o un estudio público con autor y año (escrito
  como "el estudio encontró"). Los campos sin recomendación con fuente no
  tienen ninguna.
- **Ayuda oficial.** La página del Centro de Ayuda en portugués. Cambia
  `hl=pt-BR` por `hl=es` o `hl=en` en el enlace para leerla en otro
  idioma.
- **Categorías.** La lista completa de categorías del Perfil de Empresa en
  inglés, portugués y español está en
  [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES).

## Campos

### Nombre de la empresa

<!-- BEGIN:field-nome -->
- **Límite o tamaño:** Sin límite de caracteres publicado por Google; la regla es el nombre real
- **Formato:** El nombre tal como se usa de forma constante en la fachada, el sitio web y la papelería, y como lo conocen los clientes

**No permitido o puede llevar a retirada o suspensión**

- Información innecesaria en el nombre, que según Google puede llevar a la suspensión del perfil
- Eslogan, código de tienda, símbolo de marca registrada, horario, teléfono o URL
- Información de servicio, producto o ubicación (por ejemplo, el barrio) que no forma parte del nombre real
- Palabras enteras en mayúsculas que no son siglas, caracteres especiales y términos jurídicos (S.L., S.A.) sin prueba de uso real

**Cómo completarlo (con fuente)**

- Google indica poner dirección, área de servicio, horario y categoría en sus propios campos, y no en el nombre (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- Un profesional individual puede usar título o grado (Dr.); el profesional único de una marca usa el formato marca: nombre (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ayuda oficial: [Directrices para representar tu empresa](https://support.google.com/business/answer/3038177?hl=pt-BR); [Editar el Perfil de Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-nome -->

### Categorías

<!-- BEGIN:field-categorias -->
- **Límite o tamaño:** 1 categoría principal y hasta 9 adicionales (10 en total)
- **Formato:** Elegidas de la lista de Google, sin crear categorías propias; la primera es la principal

**No permitido o puede llevar a retirada o suspensión**

- Usar categorías solo como palabra clave o para describir atributos de la empresa
- Usar la categoría de otra empresa que funciona dentro de la tuya o que contiene la tuya
- Cambiar la categoría principal puede exigir una nueva verificación; un cambio significativo de categoría está entre los motivos de suspensión por cambio de identidad

**Cómo completarlo (con fuente)**

- Google indica usar la menor cantidad de categorías posible, la más específica que represente el negocio principal, y probar la frase esta empresa ES un, y no TIENE un (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))
- Google indica no elegir una categoría para cada producto o servicio; esos elementos van en los campos de servicios y productos (Directriz de Google: [Categorias do Perfil da Empresa](https://support.google.com/business/answer/7249669?hl=pt-BR))
- El estudio de categorías adicionales de BrightLocal (2025, 1.050 locales) encontró una posición media en el mapa de 7,6 en los perfiles sin categorías adicionales y de 5,9 en los que usaban cuatro, con variación por sector; es correlación, no prueba de causa (Estudio público: [BrightLocal, additional GBP categories study, 2025](https://brightlocal.com/research/study-do-additional-gbp-categories-boost-local-rankings/))

Ayuda oficial: [Categorías del Perfil de Empresa](https://support.google.com/business/answer/7249669?hl=pt-BR); [Editar el Perfil de Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-categorias -->

### Descripción

<!-- BEGIN:field-descricao -->
- **Límite o tamaño:** 750 caracteres
- **Formato:** Texto simple, sin URL ni HTML, mostrado como texto de la propia empresa

**No permitido o puede llevar a retirada o suspensión**

- Enlaces de cualquier tipo
- Foco en promociones, precios y ventas (el ejemplo oficial es Los mejores bagels de la ciudad por 5 dólares)
- Contenido de baja calidad, irrelevante o que distrae, como errores de ortografía, uso exagerado de caracteres y texto sin sentido

**Cómo completarlo (con fuente)**

- Google indica describir lo que ofrece la empresa, qué la diferencia, cuánto tiempo lleva en el mercado y su misión, con foco en el negocio y no en promociones (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ayuda oficial: [Editar el Perfil de Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR); [Directrices para representar tu empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-descricao -->

### Fecha de apertura

<!-- BEGIN:field-data-de-abertura -->
- **Límite o tamaño:** Mes y año; en el pasado o hasta 1 año en el futuro
- **Formato:** Un perfil con fecha futura aparece en Google 90 días antes; después de abrir, recibe la etiqueta de recién inaugurado por 90 días

**No permitido o puede llevar a retirada o suspensión**

- Una fecha incorrecta. Hasta la apertura, los usuarios no pueden sugerir ediciones ni publicar reseñas o fotos

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Fecha de apertura](https://support.google.com/business/answer/9174409?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-data-de-abertura -->

### Dirección

<!-- BEGIN:field-endereco -->
- **Límite o tamaño:** Hasta 5 líneas de dirección (API); sin límite de caracteres publicado
- **Formato:** Dirección completa y oficial, con edificio, oficina y piso; sin número en la calle, marcar el pin en el mapa

**No permitido o puede llevar a retirada o suspensión**

- Apartado postal o buzón remoto (un perfil con apartado postal se suspende)
- Oficina virtual sin operación en el lugar; coworking solo con cartel, atención y personal propios en el horario informado
- URL o palabras clave en las líneas de dirección
- Cambiar de local renombrando el perfil, cuando la identidad del negocio está ligada al local: lo correcto es marcar el perfil como cerrado y crear otro

**Cómo completarlo (con fuente)**

- Google indica usar una dirección precisa y exacta, solo con lo que forma parte de la dirección oficial, y mencionar esquinas o puntos de referencia solo cuando la dirección oficial no ubica el negocio (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ayuda oficial: [Editar la dirección](https://support.google.com/business/answer/2853879?hl=pt-BR); [Resumen de las políticas del Perfil de Empresa](https://support.google.com/business/answer/13762416?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-endereco -->

### Área de servicio

<!-- BEGIN:field-area-de-atendimento -->
- **Límite o tamaño:** Hasta 20 áreas; límite total de unas 2 horas en coche desde la sede; sin radio
- **Formato:** Ciudades, códigos postales u otras áreas; una edición aprobada tarda hasta 48 horas

**No permitido o puede llevar a retirada o suspensión**

- Radio de distancia alrededor de la empresa (las áreas antiguas en radio no se pueden editar)
- Mostrar la dirección cuando la empresa no atiende clientes en ella
- Negocios con restricción de edad (alcohol, cannabis, armas) solo como área de servicio, sin local

**Cómo completarlo (con fuente)**

- Google indica ocultar la dirección cuando la empresa va al cliente y no lo recibe en el local, y ser lo más específico y exacto posible con las áreas (Directriz de Google: [Gerenciar a área de cobertura](https://support.google.com/business/answer/9157481?hl=pt-BR))

Ayuda oficial: [Gestionar el área de servicio](https://support.google.com/business/answer/9157481?hl=pt-BR); [Directrices para representar tu empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-area-de-atendimento -->

### Horario de apertura

<!-- BEGIN:field-horario -->
- **Límite o tamaño:** Sin límite numérico publicado; horario regular de atención al cliente
- **Formato:** Horario en que la empresa atiende clientes; el horario de temporada vigente puede usarse como regular

**No permitido o puede llevar a retirada o suspensión**

- Informar horario en un negocio cuyo horario varía por actividad o que solo atiende con cita (hoteles, escuelas, cines, lugares de eventos, entre los ejemplos oficiales)
- Horario en el nombre de la empresa

**Cómo completarlo (con fuente)**

- Google da reglas por sector: un banco informa el horario del vestíbulo, una gasolinera el de los surtidores y un restaurante el del salón, y los departamentos tienen horario en su propio perfil (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ayuda oficial: [Directrices para representar tu empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-horario -->

### Horario especial

<!-- BEGIN:field-horario-especial -->
- **Límite o tamaño:** Hasta 6 días seguidos; cada conjunto de horas hasta 24 horas
- **Formato:** Para feriados, eventos y cierres cortos; solo aparece cuando el perfil está abierto con horario principal

**No permitido o puede llevar a retirada o suspensión**

- Usar horario especial para un cierre de 7 días o más, o de plazo incierto: en ese caso, marcar como cerrado temporalmente

**Cómo completarlo (con fuente)**

- Google indica confirmar el horario de los feriados oficiales, incluso cuando es igual al regular (Directriz de Google: [Definir horário especial](https://support.google.com/business/answer/6303076?hl=pt-BR))

Ayuda oficial: [Configurar horario especial](https://support.google.com/business/answer/6303076?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-horario-especial -->

### Más horarios

<!-- BEGIN:field-mais-horarios -->
- **Límite o tamaño:** Un conjunto por tipo de servicio; los tipos disponibles dependen de la categoría
- **Formato:** Horario de servicios específicos (entrega, recogida, autoservicio, happy hour); solo aparece después del horario regular

**No permitido o puede llevar a retirada o suspensión**

- No hay prohibición propia publicada; valen las directrices generales de información exacta

**Cómo completarlo (con fuente)**

- Google indica que, en general, los horarios adicionales sean un subconjunto del horario principal (Directriz de Google: [Mais horários](https://support.google.com/business/answer/9876800?hl=pt-BR))

Ayuda oficial: [Más horarios](https://support.google.com/business/answer/9876800?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-mais-horarios -->

### Teléfono

<!-- BEGIN:field-telefone -->
- **Límite o tamaño:** 1 principal y hasta 2 adicionales; móvil o fijo, sin fax
- **Formato:** Un número bajo control directo de la empresa que conecte con el local lo más directamente posible

**No permitido o puede llevar a retirada o suspensión**

- Un número que redirige a otro que no sea de la empresa, incluidas las redes sociales
- Números de tarifa especial (premium), sea cual sea el valor cobrado
- Teléfono en el nombre de la empresa

**Cómo completarlo (con fuente)**

- Google indica usar un número local en lugar del de una central de atención, siempre que sea posible (Directriz de Google: [Diretrizes para representar sua empresa no Google](https://support.google.com/business/answer/3038177?hl=pt-BR))

Ayuda oficial: [Editar el Perfil de Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR); [Directrices para representar tu empresa](https://support.google.com/business/answer/3038177?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-telefone -->

### Sitio web

<!-- BEGIN:field-site -->
- **Límite o tamaño:** 1 URL; sin tamaño máximo publicado
- **Formato:** URL completa, con http:// o https://

**No permitido o puede llevar a retirada o suspensión**

- Una URL que redirige a una página que no es de la empresa, incluidas las redes sociales
- Un sitio cuyo contenido no es de la empresa ni lo gestiona ella

**Cómo completarlo (con fuente)**

- La documentación de Google indica usar la URL que representa ese local, y no un sitio genérico de la marca o de todas las sedes (Directriz de Google: [Business Information API, accounts.locations](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations))
- Google indica confirmar que Googlebot no está bloqueado en el sitio (Directriz de Google: [Editar o Perfil da Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR))

Ayuda oficial: [Editar el Perfil de Empresa](https://support.google.com/business/answer/3039617?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-site -->

### Enlaces de reserva, pedido y menú

<!-- BEGIN:field-links-de-acao -->
- **Límite o tamaño:** Hasta 10 enlaces por categoría de enlace (cita, reserva, pedido) y 1 enlace de menú o de servicios
- **Formato:** Uno de los enlaces puede marcarse como preferido de la empresa; los enlaces de terceros pueden aparecer solos y pueden ocultarse

**No permitido o puede llevar a retirada o suspensión**

- Enlace de menú que lleva directamente a un servicio de pedido o entrega de terceros
- Menú de muestra solo con platos populares

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Enlaces de empresas locales](https://support.google.com/business/answer/6218037?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-links-de-acao -->

### Enlaces de redes sociales

<!-- BEGIN:field-redes-sociais -->
- **Límite o tamaño:** 1 enlace por plataforma: Facebook, Instagram, LinkedIn, Pinterest, TikTok, X y YouTube
- **Formato:** Función disponible solo en algunas regiones

**No permitido o puede llevar a retirada o suspensión**

- Un perfil de red social que no es de la empresa

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Añadir enlaces de redes sociales](https://support.google.com/business/answer/13580646?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-redes-sociais -->

### Atributos

<!-- BEGIN:field-atributos -->
- **Límite o tamaño:** Sin número máximo publicado; los atributos disponibles dependen del país y la categoría
- **Formato:** Los factuales (accesibilidad, terraza) los edita la empresa; los subjetivos vienen de los clientes; los de identidad la empresa elige incluirlos o quitarlos

**No permitido o puede llevar a retirada o suspensión**

- Marcar un atributo que no es cierto en el local; una franquicia no puede declararse pequeña empresa

**Cómo completarlo (con fuente)**

- Google da criterios de accesibilidad: entrada de al menos 1 metro de ancho y sin escalón (o con rampa), y no marcar sí si solo hay puerta giratoria (Directriz de Google: [Atributos do Perfil da Empresa](https://support.google.com/business/answer/9049526?hl=pt-BR))

Ayuda oficial: [Atributos del Perfil de Empresa](https://support.google.com/business/answer/9049526?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-atributos -->

### Servicios

<!-- BEGIN:field-servicos -->
- **Límite o tamaño:** Sin límite en el Centro de Ayuda; la API recomienda nombres de hasta 140 caracteres y descripciones de hasta 250, y limita la descripción del servicio estructurado a 300
- **Formato:** Servicios sugeridos por la categoría o personalizados, agrupables, con precio y descripción opcionales; disponible en algunas categorías

**No permitido o puede llevar a retirada o suspensión**

- Palabrotas, texto sin sentido, datos personales, precios o teléfonos en el nombre del servicio personalizado (el servicio que viola la política se rechaza automáticamente)

**Cómo completarlo (con fuente)**

- Google indica elegir primero los servicios sugeridos para la categoría y crear uno personalizado solo cuando el servicio no está en la lista; el precio va en el campo de precio, nunca en el nombre (Directriz de Google: [Adicionar ou editar serviços](https://support.google.com/business/answer/9455399?hl=pt-BR))

Ayuda oficial: [Añadir o editar servicios](https://support.google.com/business/answer/9455399?hl=pt-BR); [Business Information API (ServiceItem)](https://developers.google.com/my-business/reference/businessinformation/rest/v1/accounts.locations). Verificado el: 2026-12-18.
<!-- END:field-servicos -->

### Productos

<!-- BEGIN:field-produtos -->
- **Límite o tamaño:** Editor de productos solo en EE. UU., Canadá, Reino Unido e Irlanda; límites de nombre, descripción y precio no publicados en el Centro de Ayuda
- **Formato:** Un formulario con campos e imágenes del producto, o la app Local Inventory conectada al punto de venta

**No permitido o puede llevar a retirada o suspensión**

- Productos y servicios regulados por la política de anuncios de Shopping, como alcohol, tabaco, juegos de azar, servicios financieros, medicamentos, suplementos no aprobados y dispositivos médicos
- Enviar un producto que viola la política puede llevar a la retirada del catálogo entero, incluidos los productos regulares

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Editor de productos](https://support.google.com/business/answer/9124203?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-produtos -->

### Fotos

<!-- BEGIN:field-fotos -->
- **Límite o tamaño:** JPG o PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px
- **Formato:** Aparecen después de verificar el perfil, en general en 24 a 48 horas; estado pendiente, no aprobada o activa

**No permitido o puede llevar a retirada o suspensión**

- Contenido multimedia de baja calidad, que puede retirarse sin derecho a apelación
- Capturas de pantalla, bancos de imágenes, GIF, collages, fotos muy editadas o manipuladas, imágenes creadas por terceros, bordes o texto pegado
- Contenido prohibido por la política de contribuciones de Google Maps

**Cómo completarlo (con fuente)**

- Google indica fotos reales del propio local, nítidas, bien iluminadas y sin filtros exagerados, que representen la realidad (Directriz de Google: [Adicionar ou remover fotos e vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR))
- La página de consejos de fotos de Google sugiere al menos tres buenas fotos de cada tipo, como fachada, interior, productos, equipo y trabajo en curso (Directriz de Google: [Dicas de fotos para o Perfil da Empresa](https://support.google.com/business/answer/6123536?hl=en))

Ayuda oficial: [Añadir o quitar fotos y vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Requisitos de calidad de fotos y vídeos](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-fotos -->

### Logotipo y foto de portada

<!-- BEGIN:field-logotipo-e-capa -->
- **Límite o tamaño:** Mismas reglas que las fotos: JPG o PNG, de 10 KB a 5 MB, mínimo de 250 x 250 px, recomendado 720 x 720 px
- **Formato:** El logotipo solo aparece con nombre, dirección válida, categorías, teléfono y horario completos; la portada elegida no tiene garantía de ser la primera imagen

**No permitido o puede llevar a retirada o suspensión**

- Sin prohibición propia publicada; valen las reglas de calidad de las fotos, y una portada de baja calidad puede sustituirse por una foto enviada por un usuario

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Añadir o quitar fotos y vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-logotipo-e-capa -->

### Vídeos

<!-- BEGIN:field-videos -->
- **Límite o tamaño:** Hasta 30 segundos, hasta 75 MB, resolución de 720p o más
- **Formato:** Formato de archivo aceptado no publicado en el Centro de Ayuda

**No permitido o puede llevar a retirada o suspensión**

- Vídeos movidos, desenfocados o dañados, y lo que viole la política de contenido

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Añadir o quitar fotos y vídeos](https://support.google.com/business/answer/6103862?hl=pt-BR); [Requisitos de calidad de fotos y vídeos](https://support.google.com/contributionpolicy/answer/7411351?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-videos -->

### Publicaciones (novedades, ofertas y eventos)

<!-- BEGIN:field-posts -->
- **Límite o tamaño:** Límite de caracteres no publicado; las publicaciones con más de 6 meses se archivan, salvo periodo definido; un evento sin horario dura 24 horas
- **Formato:** Novedad con texto, foto, vídeo y botón; una oferta exige título, fechas y horario; un evento exige título, fechas y horario de inicio y fin; se puede programar y repetir

**No permitido o puede llevar a retirada o suspensión**

- Teléfono, correo o perfil de red social en el texto que no pueda vincularse a la empresa (la publicación puede rechazarse)
- Contenido sobre productos de sectores regulados (alcohol, tabaco, medicamentos, dispositivos médicos, juegos de azar, armas, servicios financieros y otros), aunque la empresa pueda publicar
- Los hoteles no pueden crear ofertas ni mencionar promociones o descuentos
- Enlaces a malware, phishing o pornografía, contenido sexual y lenguaje ofensivo

**Cómo completarlo (con fuente)**

- Google indica usar el botón Llamar ahora, que usa el teléfono verificado, en lugar de escribir el número en el texto (Directriz de Google: [Políticas de conteúdo do Perfil da Empresa](https://support.google.com/business/answer/10693375?hl=pt-BR))
- Google indica título descriptivo, fechas completas, texto profesional sin caracteres que no aportan nada, y un botón que lleve a un sitio donde se pueda completar la acción (Directriz de Google: [Criar posts no Perfil da Empresa](https://support.google.com/business/answer/7342169?hl=pt-BR))

Ayuda oficial: [Crear publicaciones en el Perfil de Empresa](https://support.google.com/business/answer/7342169?hl=pt-BR); [Políticas de contenido del Perfil de Empresa](https://support.google.com/business/answer/10693375?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-posts -->

### Preguntas y respuestas

<!-- BEGIN:field-perguntas-e-respostas -->
- **Límite o tamaño:** La API de preguntas y respuestas se discontinuó el 3 de noviembre de 2025; el Centro de Ayuda no publica el fin ni un sustituto de la función
- **Formato:** Google informó que estaba actualizando la funcionalidad y la experiencia de preguntas y respuestas; ya no es posible leer ni publicar preguntas por la API

**No permitido o puede llevar a retirada o suspensión**

- Valía la política de contribuciones de Google Maps; sin regla nueva publicada

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Fechas de retirada de las API del Perfil de Empresa](https://developers.google.com/my-business/content/sunset-dates); [Registro de cambios de la API de preguntas y respuestas](https://developers.google.com/my-business/content/qanda/change-log). Verificado el: 2026-12-18.
<!-- END:field-perguntas-e-respostas -->

### Solicitud de reseñas

<!-- BEGIN:field-avaliacoes -->
- **Límite o tamaño:** Sin límite de cantidad; la solicitud se hace con el enlace o código QR oficial del perfil, y quien reseña necesita una Cuenta de Google
- **Formato:** Enlace o código QR generado en el Perfil de Empresa (el QR solo en el navegador del ordenador), para enviar por correo, WhatsApp, redes, comprobante o exhibir en la tienda

**No permitido o puede llevar a retirada o suspensión**

- Ofrecer incentivos (pago, descuento, regalo, servicio gratis) a cambio de una reseña o de retirar una reseña negativa
- Desalentar reseñas negativas o pedir reseñas solo a clientes satisfechos
- Exigir o presionar la reseña en el local, pedir contenido específico o dar al equipo una meta de número de reseñas
- Reseñas con conflicto de interés (empleado, exempleado, familiar, competidor) o publicadas desde varias cuentas
- La sanción incluye bloquear nuevas reseñas por un periodo, despublicar reseñas y mostrar un aviso público de que se retiraron reseñas falsas

**Cómo completarlo (con fuente)**

- Google permite pedir y animar reseñas que representen una experiencia real, sin ofrecer nada a cambio, y recuerda que un conjunto con reseñas positivas y negativas parece más confiable (Directriz de Google: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- La encuesta a consumidores de BrightLocal (2026, 1.002 adultos en EE. UU., opinión declarada) encontró que el 74% busca reseñas escritas en los últimos tres meses (Estudio público: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))

Ayuda oficial: [Contenido prohibido y restringido (Google Maps)](https://support.google.com/contributionpolicy/answer/7400114?hl=pt-BR); [Pedir reseñas con enlace o código QR](https://support.google.com/business/answer/16816815?hl=pt-BR); [Restricciones por interacción falsa](https://support.google.com/business/answer/14114287?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-avaliacoes -->

### Respuestas a reseñas

<!-- BEGIN:field-respostas-a-avaliacoes -->
- **Límite o tamaño:** Límite de caracteres no publicado; la respuesta pasa por revisión de política, en general en hasta 10 minutos y a veces hasta 30 días
- **Formato:** Respuesta pública, en nombre de la empresa, solo con el perfil verificado; el autor recibe aviso y puede cambiar la reseña; la respuesta se puede editar

**No permitido o puede llevar a retirada o suspensión**

- Exponer datos privados del cliente o atacar a quien reseñó; valen las políticas de contenido

**Cómo completarlo (con fuente)**

- Google indica respuestas cortas, simples y personalizadas, sin tono de venta ni ofertas, a tiempo y, en las negativas, admitir el error y llevar la conversación al contacto directo (Directriz de Google: [Dicas para receber e responder avaliações](https://support.google.com/business/answer/3474122?hl=pt-BR))
- La encuesta a consumidores de BrightLocal (2026, 1.002 adultos en EE. UU., opinión declarada) encontró que el 89% espera que el dueño responda a las reseñas (Estudio público: [BrightLocal, Local Consumer Review Survey 2026](https://www.brightlocal.com/research/local-consumer-review-survey/))
- Un estudio de Marketing Science (2017) con hoteles en TripAdvisor encontró que, después de empezar a responder, recibieron en promedio unas 0,12 estrellas más y un 12% más de reseñas; no son datos de Google (Estudio público: [Marketing Science, vol. 36, n. 5, 2017](https://pubsonline.informs.org/doi/10.1287/mksc.2017.1043))

Ayuda oficial: [Leer y responder reseñas](https://support.google.com/business/answer/3474050?hl=pt-BR); [Consejos para recibir y responder reseñas](https://support.google.com/business/answer/3474122?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-respostas-a-avaliacoes -->

### Chat y mensajes

<!-- BEGIN:field-mensagens -->
- **Límite o tamaño:** El chat y el historial de llamadas salieron del perfil el 31 de julio de 2024; para cuentas elegibles, Google menciona contacto por SMS o WhatsApp
- **Formato:** Las conversaciones nuevas se bloquearon el 15 de julio de 2024; la solicitud de presupuesto por chat también salió

**No permitido o puede llevar a retirada o suspensión**

- Sin regla propia vigente, porque la función salió

**Cómo completarlo (con fuente)**

No se encontró recomendación con fuente para este campo, así que no se da ninguna.

Ayuda oficial: [Fin del chat y del historial de llamadas](https://support.google.com/business/answer/14919062?hl=en). Verificado el: 2026-12-18.
<!-- END:field-mensagens -->

### Elegibilidad y propiedad del perfil

<!-- BEGIN:field-elegibilidade-e-representacao -->
- **Límite o tamaño:** Un perfil por empresa y por local; solo el dueño o un representante autorizado lo verifica y gestiona
- **Formato:** La empresa debe tener contacto presencial con clientes en el horario informado, en la dirección o yendo hasta ellos

**No permitido o puede llevar a retirada o suspensión**

- No elegibles: inmueble en alquiler o venta, empresa solo en línea, generador de leads, marca u organización sin local, clases o reuniones en un lugar sin autoridad para representarlo
- Representante (incluida una agencia de SEO) que reclama el perfil sin consentimiento expreso del dueño, hace afirmaciones falsas o no transfiere la propiedad cuando el dueño lo pide: puede llevar a la suspensión del perfil y de la cuenta
- Motivos de suspensión que cita Google: cuenta sin buena situación, patrón de infracciones, empresa que no existe en el local, apartado postal, cambio de identidad y cambio de local sin perfil nuevo

**Cómo completarlo (con fuente)**

- Google indica al representante mantener informado al dueño, usar el teléfono y el sitio oficiales de la empresa y transferir la propiedad en cuanto el dueño lo pida (Directriz de Google: [Qualificação e propriedade do Perfil da Empresa](https://support.google.com/business/answer/13763036?hl=pt-BR))

Ayuda oficial: [Elegibilidad y propiedad del Perfil de Empresa](https://support.google.com/business/answer/13763036?hl=pt-BR); [Resumen de las políticas del Perfil de Empresa](https://support.google.com/business/answer/13762416?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-elegibilidade-e-representacao -->

### Suspensión y apelación

<!-- BEGIN:field-suspensao-e-contestacao -->
- **Límite o tamaño:** Una apelación por suspensión, por la herramienta oficial; plazo de respuesta no publicado
- **Formato:** Pruebas con nombre y dirección iguales a los del perfil: registro oficial, licencia comercial, certificado fiscal o factura de servicios; una cuenta de Google restringida se apela antes

**No permitido o puede llevar a retirada o suspensión**

- Crear un perfil nuevo para la misma empresa mientras el original está suspendido

**Cómo completarlo (con fuente)**

- Google indica corregir lo que violó las directrices y enviar la apelación una sola vez, con documentos que prueben el nombre y la dirección del perfil (Directriz de Google: [Perfis suspensos e contestação](https://support.google.com/business/answer/4569145?hl=pt-BR))

Ayuda oficial: [Perfiles suspendidos y apelaciones](https://support.google.com/business/answer/4569145?hl=pt-BR). Verificado el: 2026-12-18.
<!-- END:field-suspensao-e-contestacao -->

## Evaluado y dejado fuera

Límites, funciones y fuentes investigados que no entraron en la lista, con el motivo.

<!-- BEGIN:excluded -->
| Campo o fuente | Por qué quedó fuera |
|---|---|
| Limite de caracteres do nome | Google no publica límite en el Centro de Ayuda ni en la API. El número que circula viene de un foro de comunidad, que no es fuente oficial. |
| Limite de caracteres de posts e de respostas a avaliações | No aparece en el Centro de Ayuda ni en la referencia de la API. Los números citados en guías de terceros no se confirmaron en fuente oficial. |
| Limites de produtos (nome, descrição, preço, foto) | La página del Editor de productos no declara límites, y la función no está disponible en Brasil. Los límites de Merchant Center son de otro producto. |
| Substituto das perguntas e respostas | La relación entre el fin de preguntas y respuestas y la función de preguntas con Gemini en Maps viene de la prensa y de terceros. El anuncio oficial de Google no la establece. |
| Mensagens por SMS ou WhatsApp | Mencionados en la página sobre el fin del chat para cuentas elegibles, pero las condiciones de elegibilidad no se abrieron en fuente oficial. |
| Pesquisa de fatores de ranqueamento local de 2026 | Es opinión de especialistas, no medición, y la realiza una empresa que vende servicios de SEO local. La lista solo usa directrices de Google o estudios públicos de plataformas o revistas. |
| Estudos de ferramentas citados só em resultado de busca | Estudios sobre cantidad de reseñas, tasa de respuesta y volumen de perfiles aparecieron en búsquedas, pero la página original no se abrió ni se verificó. |
| Limite de horários por dia, de serviços e de atributos | Ninguna página oficial leída da un número máximo. |
<!-- END:excluded -->

## Preguntas frecuentes

**¿Completar todos los campos mejora la posición?**
Esta lista no lo afirma. Google dice que las categorías elegidas afectan
la clasificación local, y los estudios citados muestran correlación, no
causa. Ningún campo garantiza una posición.

**¿Siguen existiendo las preguntas y respuestas?**
Google discontinuó la API de preguntas y respuestas el 3 de noviembre de
2025 y dijo que estaba actualizando la función. El Centro de Ayuda no
publica fecha de fin ni sustituto de la función en sí.

**¿Puedo pedir reseñas a los clientes?**
Sí, a todos, con el enlace o el código QR oficial, sin incentivos y sin
pedirlas solo a los satisfechos. Las profesiones reguladas en Brasil
siguen también las reglas de su consejo, reunidas en
[publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas).

**¿Puedo usar esta lista con mis clientes?**
Sí, también comercialmente, siempre que cites la fuente (CC BY 4.0).

## Limitaciones

- Google cambia límites, funciones y políticas sin aviso. Cada campo
  tiene la fecha de la verificación.
- Google no publica algunos límites (nombre, publicaciones, respuestas,
  productos). La lista los deja en blanco en lugar de repetir números no
  oficiales.
- Las páginas del Centro de Ayuda en portugués avisan que pueden tener
  traducción automática. Los números se verificaron en la versión en
  inglés.
- Las recomendaciones de estudios son correlación o encuestas de opinión,
  como indica cada una. Ninguna es promesa de posición o resultado.
- Las funciones varían por país y categoría (productos, enlaces de redes,
  algunos atributos y enlaces).

## Método

1. Cada campo se leyó en el Centro de Ayuda de Google, en portugués y en
   inglés, y en la referencia de la API del Perfil de Empresa cuando el
   Centro no daba el límite. Foros y blogs solo sirvieron para encontrar
   la página oficial, nunca como fuente de un límite.
2. Una recomendación solo entró con fuente: directriz de Google o estudio
   público de una plataforma o revista, con año y muestra, verificado en
   la página original. No se usaron estudios de agencias ni consultores
   de SEO.
3. Lo que no pudo confirmarse está en
   [Evaluado y dejado fuera](#evaluado-y-dejado-fuera).

Última verificación: 2026-12-18.

## Formatos de archivo

| Archivo | Qué contiene |
|---|---|
| [`data/campos.json`](data/campos.json) | Fuente única de la lista: campos, límites, prohibiciones, recomendaciones con fuente, enlaces de ayuda y lo que quedó fuera, en portugués, inglés y español |
| [`data/campos.csv`](data/campos.csv) | Una fila por campo, generada desde el JSON, para hojas de cálculo |
| [`data/recomendacoes.csv`](data/recomendacoes.csv) | Una fila por recomendación, con tipo de fuente, fuente y enlace |
| [`scripts/build.py`](scripts/build.py) | Valida el JSON y genera los CSV y las tablas de los tres README. Solo biblioteca estándar de Python |

Para cambiar la lista, edita el JSON y ejecuta:

```
python scripts/build.py
```

GitHub Actions ejecuta `python scripts/build.py --check` en cada push y
pull request, y falla si los CSV o los README están desactualizados.

## Repositorios relacionados

Otros repositorios abiertos del mismo autor:

- [Google-Taxonomies-EN-PT-ES](https://github.com/LucasFerrazSEO/Google-Taxonomies-EN-PT-ES): Categorías del Perfil de Empresa en inglés, portugués y español, con los mismos ids, para elegir la categoría principal y las adicionales.
- [diretorios-seo-local](https://github.com/LucasFerrazSEO/diretorios-seo-local): Directorios brasileños para SEO local y citas NAP, para mantener nombre, dirección y teléfono iguales fuera de Google.
- [publicidade-profissoes-regulamentadas](https://github.com/LucasFerrazSEO/publicidade-profissoes-regulamentadas): Reglas de publicidad de los consejos profesionales de Brasil para el perfil, las reseñas y las publicaciones de profesiones reguladas.
- [schema-org-templates-br](https://github.com/LucasFerrazSEO/schema-org-templates-br): Plantillas JSON-LD para empresas locales brasileñas, para alinear los datos del sitio con los del perfil.

## Cómo contribuir

Correcciones, límites que Google cambió y páginas oficiales nuevas son bienvenidos. Ver [CONTRIBUTING.md](CONTRIBUTING.md) para los criterios y el formato.

## Autor

[Lucas Ferraz](https://lucasferraz.com) es especialista en SEO, desarrollo de sitios web y Generative Engine Optimization y fundador de [Lucas Ferraz SEO](https://lucasferrazseo.com). ORCID: [0009-0004-1265-7226](https://orcid.org/0009-0004-1265-7226).

## Licencia

El contenido de la lista (tablas, notas, CSV y JSON) está bajo
[Creative Commons Atribución 4.0 Internacional (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/deed.es),
ver [LICENSE](LICENSE). El script está bajo la licencia MIT, ver
[LICENSE-CODE](LICENSE-CODE). Google, Perfil de Empresa de Google y Google
Maps son marcas de Google LLC; esta lista es independiente y no tiene el
respaldo de Google.
