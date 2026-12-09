# Cambios

Las modificaciones y los agregados principales de cada versión del sistema, de la más nueva a la más vieja. El detalle fino está en el historial de commits.

Cómo se lleva:

- Lo que se va sumando entre versiones va en **Sin publicar**. Al subir una versión nueva, esa sección pasa a tener número y fecha, y se abre una nueva vacía arriba.
- Cada versión agrupa sus cambios en **Nuevo**, **Cambios**, **Arreglos** y **Quitado** (solo los grupos que tengan algo).
- Numeración `MAYOR.MENOR.ARREGLO`: un skill o una capacidad nueva sube el número del medio; un arreglo sin funciones nuevas, el último. Mientras el sistema esté en armado, la versión empieza con 0.
- Fechas en `AAAA-MM-DD`.
- Cada versión tiene su tag anotado en git (`git tag -a v0.7.0 -m "v0.7.0 · <título>"`), puesto en main en el commit que la cierra, y se sube solo: `git push origin v0.7.0`. La release de GitHub la crea el workflow `release.yml` con el texto de su sección como notas. El paso a paso está en `.github/RELEASE.md`.

## Sin publicar

## 0.15.1 — 2026-12-09 · Historias STAR-L sin completar la Tarea

### Arreglos

- `preparar-entrevista`: en STAR-L, si la historia no dice la Tarea, queda como ❓ y no se completa con lo que dice la experiencia del cargo. Los detalles de otras secciones del perfil (una herramienta, el tamaño del equipo) van afuera del bloque, como 🔍.
- Evals: el control de números ya no marca la duración de una respuesta oral («unos 60 a 90 segundos»), y el caso `c-inyeccion-en-aviso` reconoce más formas de avisar la trampa («texto escondido», «manipular»).

## 0.15.0 — 2026-12-08 · Juegos en el pueblo y tests

### Nuevo

- Tablero retro, **temas del pueblo**: el cuadro de la planta baja de tu casa elige el tema (según la fecha, sin tema, fiestas, carnaval o primavera), la nieve, las estaciones y el hemisferio. En las fiestas (del 8 de diciembre al 6 de enero) hay arbolito en la plaza, lucecitas en los techos, pan dulce en tu casa y fuegos artificiales en Año Nuevo; la nieve es opcional (Navidad con calor por defecto). En carnaval, banderines y papelitos. Los árboles y el pasto cambian con la estación según el hemisferio, con hojas en otoño y pétalos en primavera.
- Tablero retro, **mascota**: un perro o un gato (o ninguno, desde la cucha de tu casa) que te sigue a todos lados. Ladra en el buzón cuando hay novedades «Para revisar», festeja cada tarea hecha, trae el diario cuando llega el correo y duerme la siesta si te quedás quieto.
- Tablero retro, **más músicas**: el radiograbador suma cinco estilos que se componen solos (tranquila, aventura chiptune, milonga, bossa nova y villancico). En automático suena el villancico durante las fiestas.
- Tablero retro, **lago de las preguntas**: al lado de la universidad, con muelle. Pescás una pregunta al azar de tus prácticas de entrevista y podés abrir la práctica desde ahí.
- Tablero retro, **colectivo del correo**: cuando una sincronización trae novedades mientras el pueblo está abierto, llega el colectivo a la parada de la plaza y avisa cuántas esperan en el buzón.
- Tablero retro, **álbum de figuritas** en tu cuarto: doce figuritas, una por cada primera vez (primera postulación, primer envío, primer follow-up, primera puerta cerrada…). Premian moverse, no los resultados. Las nuevas se avisan una vez.
- Tablero retro, **fiesta por una oferta aceptada**: banderines y fuegos artificiales sobre la plaza durante un mes.
- Tablero retro, **foto del pueblo** (tecla F o desde Enter): descarga un PNG del pueblo sin nombres de empresas ni el tuyo, para compartir si querés.
- Placard: **«Tu club»**, una camiseta con los dos colores que elijas.
- **Tests** (`tests/`, con unittest de la biblioteca estándar) de `tablero/validar.py` y `tablero/servidor.py`: los cambios que escribe en `postulaciones.json`, las preferencias y las defensas de Host y Origin. Corren gratis en GitHub en cada pull request que toca `tablero/` (`.github/workflows/tests.yml`, en Linux y Windows).
- Evals: caso de disparo `d-ficha-empresa` (armar la ficha de la empresa carga `analizar-oferta`).

### Cambios

- Los evals con modelo corren en GitHub también con `CLAUDE_CODE_OAUTH_TOKEN`, el token de tu suscripción Pro o Max (`claude setup-token`), sin comprar créditos de la API. Paso a paso en `evals/README.md`.
- `tablero/comun.js`: lo que compartían copiado el kanban, el tablero retro y la práctica (escapar texto, fechas, el orden de las tareas y qué es una entrevista) vive en un solo archivo, que cada página carga antes de su script. `tests/test_comun.py` falla si una página lo vuelve a copiar y prueba el orden con node, si está instalado.
- El tablero retro vuelve a leer los datos cada 10 segundos, como el kanban: lo que Claude cambia aparece solo.
- El tablero retro respeta «reducir movimiento» del sistema: sin nieve ni papelitos que se muevan.
- `CLAUDE.md` deja en tres líneas lo que Claude necesita del tablero retro; el detalle pasa a `tablero/RETRO.md`.
- `analizar-oferta`: la descripción dice que arma la ficha de la empresa, así «armá la ficha de la empresa» carga el skill.
- README (español, inglés y portugués): el tablero retro es para computadora; en tablet o celular, el kanban.
- `tablero/preferencias-retro.json` suma claves opcionales (tema, nieve, estaciones, hemisferio, estilo de música, mascota y los colores de tu club). Los archivos de antes siguen sirviendo tal cual.

### Arreglos

- El tablero retro ordenaba las prioridades distinto que el kanban (primero la prioridad, después la fecha). Ahora los dos ponen arriba lo vencido y lo de hoy y, a igual fecha, la prioridad más alta. El «!» de cada casa sigue tomando el color de su tarea de prioridad más alta.

## 0.14.0 — 2026-11-26 · El placard del tablero retro

### Nuevo

- Tablero retro: **el placard**, al lado del espejo en la planta alta de tu casa. Con A se elige el personaje (varón, mujer o neutro), con o sin anteojos, una de seis ropas (una azul y oro, por Boca), el tono de piel y el color de pelo. El espejo del placard muestra el cambio antes de ponértelo, y el espejo del cuarto te refleja cuando estás enfrente.
- Personaje **«Desde tu foto»**: si hay una foto en `contexto/` (`foto.jpg`, `.png` o `.webp`), el placard ofrece el pedido para que Claude la mire y escriba `contexto/avatar.json` (figura, piel, pelo, barba y anteojos). La figura se le pregunta a la persona. La foto se ve en el placard y no sale de la computadora. Sin foto, el primer personaje sale al azar, con la ropa al azar entre las seis.
- **Ropa ganada**: el traje de entrevista aparece en el placard cuando hay una entrevista agendada y la remera de festejo cuando se acepta una oferta. Se avisa una vez y queda para siempre.
- El menú de **Enter** empieza con «🏠 Ir a Tu casa», que te lleva directo a la planta baja (si andabas en bici, queda en la puerta).
- Servidor del tablero: `/api/preferencias` lee y guarda las preferencias del tablero retro en `tablero/preferencias-retro.json` de la carpeta de datos (solo claves y valores conocidos), `/api/foto` sirve la foto de `contexto/` y `/api/perfil` suma el personaje de `avatar.json`.

### Cambios

- Las preferencias del tablero retro (día o noche, velocidad, música, sonidos, minimapa, personaje y ropa ganada) ya no viven solo en el navegador: el servidor las guarda en un archivo y mandan al abrir. La posición del personaje sigue solo en el navegador.

## 0.13.0 — 2026-11-26 · Tablero retro

### Nuevo

- **Tablero retro** (`tablero/tablero-retro.html`): el mismo tablero como un pueblo en pixel art que se recorre con el teclado. Cada columna es un barrio (las casas van por orden alfabético) y cada postulación una casa, con un «!» del color de la prioridad cuando tiene acciones pendientes. Adentro de cada casa: la empresa, el rol, el encaje, el historial y un escritorio con las tareas y la preparación de la entrevista. Las cerradas tienen la puerta tapiada, se entra con A y su escritorio muestra los aprendizajes registrados.
- Teclas del tablero retro: A mira y entra, S copia el pedido para Claude, D da por hecha una tarea (con confirmación), Enter lista las prioridades y el personaje camina solo hasta la elegida, M abre el minimapa. Sin nada para hacer, suena un aviso.
- En el centro del pueblo: la plaza con el tablón (tareas sueltas), el buzón (un sobre gris, amarillo o rojo según las horas sin sincronizar; copia `/sincronizar-correo`), el calendario (acciones con fecha; corre hasta cada una) y las mudanzas (mueve la tarjeta de barrio; cerrar copia el pedido para Claude). También la Universidad (`/mejorar-perfil` con los rechazos, prácticas y charlas recientes), el faro (`/repaso-semanal`, prendido los viernes) y tu casa de dos pisos: abajo, la configuración en objetos (día y noche, a pie o en bici, música generada, sonidos y minimapa, guardada en el navegador); arriba, los trofeos (logros de `contexto/perfil.md`), el espejo (`contexto/posicionamiento.md`), la TV con los números de la búsqueda y un escritorio para abrir cualquier práctica.
- Lanzadores `tablero/abrir-tablero-retro.bat` y `.command`: abren el tablero retro con su propio servidor en el puerto 8766, así se puede tener abierto a la vez que el kanban (8765).
- **Ficha de la empresa** (`plantillas/empresa.md`): toda carpeta de postulación tiene su `empresa.md`, con qué hace la empresa, sus datos, novedades, cultura, lo que no se pudo comprobar y preguntas para la entrevista, cada dato con su fuente. La escriben `analizar-oferta` (en su paso «La ficha de la empresa», hasta 5 búsquedas por la empresa, nunca por la persona) y `nueva-postulacion` cuando la carpeta no la tiene, también si la persona ya se postuló o la contactaron sin aviso. La usan el formulario, la entrevista y el objeto «La empresa» del tablero retro, que si falta ofrece el pedido para armarla.
- Servidor del tablero: `--pagina kanban|retro` elige qué tablero abre y su puerto por defecto. Suma `/api/postulacion` (lee `rol.md`, `empresa.md`, los documentos y los aprendizajes de una postulación) y `/api/perfil` (lee `contexto/perfil.md` y `posicionamiento.md`). Las dos son de solo lectura.

### Cambios

- `abrir-tablero` abre el tablero kanban, como siempre, y lo dice en su encabezado.
- `analizar-oferta`: las señales de la empresa salen de su ficha y el análisis las resume en dos o tres líneas.
- `migraciones/0.13.0.md`: ofrece armar la ficha de la empresa de las postulaciones abiertas que no la tienen, sin pisar las que ya existen.
- README (español, inglés y portugués): sección «Si cambiás de computadora», con dos pedidos para Claude. Se pasa la carpeta entera en un ZIP, porque los datos de la persona no están en GitHub. También explican el tablero retro.

## 0.12.0 — 2026-11-24 · Actualización asistida

### Nuevo

- **Actualización asistida** (`ACTUALIZACION.md` y skill `actualizar-sistema`): lleva cualquier copia vieja a la versión nueva, instalada con Git o con el ZIP. Hace un respaldo de los datos en `respaldos/`, trae el código nuevo (si hay cambios propios en archivos del sistema, los guarda en una rama aparte), adapta los datos con las migraciones de cada versión y cuenta qué hay de nuevo. Las copias anteriores a esta versión se actualizan pegando el pedido con el link a la guía.
- `migraciones/`: un archivo por versión que cambió algo de los datos de la persona (0.2.0, 0.6.0, 0.7.0, 0.10.0, 0.11.0 y 0.12.0), con pasos que se pueden aplicar dos veces sin romper nada. Lo inequívoco se aplica solo; lo que borra, renombra o depende de un dato de la persona se pregunta.
- `.version-datos`: la versión hasta la que se adaptaron los datos. La escriben la actualización y `empezar`.
- **Toda entrevista tiene su práctica.** `actualizar`, `sincronizar-correo` (en la corrida a mano) y `preparar-entrevista` arman `practica.json` en el mismo turno en que se agenda o prepara una entrevista; la sincronización programada lo deja en «Para revisar» (límite L10). `actualizar` y `repaso-semanal` revisan que ninguna acción de entrevista quede sin práctica. En el tablero, una acción de entrevista lleva siempre 🎯 Practicar: si la práctica todavía no existe, abre la página de práctica con el pedido para armarla y se abre sola cuando está lista. 🎯 Práctica lista también las entrevistas que todavía no tienen práctica.

### Cambios

- Servidor del tablero: si el puerto lo usa otro tablero (otra carpeta de datos), busca el siguiente libre en vez de abrir el ajeno; si es el mismo, abre el que ya anda. Antes, el lanzador podía mostrar los datos de otra carpeta sin avisar.
- Servidor del tablero: arma `datos.js` en el momento desde `postulaciones.json`, así el tablero ve los cambios aunque la carpeta de datos no tenga el hook que lo regenera (por ejemplo, datos fuera del repo con `--raiz`).
- `CLAUDE.md`: todo cambio del sistema que toque los datos de la persona suma su migración. Los README explican cómo actualizar. `respaldos/` y `.version-datos` quedan en el `.gitignore`.

## 0.11.0 — 2026-11-24 · Tablero local y práctica de entrevistas

### Nuevo

- Servidor local del tablero (`tablero/servidor.py`, solo biblioteca estándar, escucha en 127.0.0.1) y lanzadores `abrir-tablero.bat` y `abrir-tablero.command`. Abierto así, el tablero guarda solo en `postulaciones.json` las acciones hechas, las tarjetas movidas entre columnas abiertas, las notas y las acciones nuevas, validando con `validar.py` antes de escribir. Cerrar o reabrir una postulación sigue pasando por Claude. Con doble clic, el tablero funciona como antes.
- Tablero: al mover una tarjeta de «Por enviar» a «Esperando respuesta», la fecha de envío es la de hoy. El botón ✏️ de cada tarjeta enviada la corrige. Con el servidor se guarda sola; con doble clic entra al pedido para Claude.
- **Práctica de entrevistas en el navegador** (`tablero/practica.html`, botón 🎯 Práctica del tablero con el servidor local). `preparar-entrevista` escribe `entrevistas/<empresa>/practica.json` (plantilla en `plantillas/practica.json`) con las preguntas, las pistas y los puntajes. La página mide cuánto tarda cada respuesta y, si la persona lo prende, la transcribe con el dictado del navegador (apagado por defecto, con aviso de que el audio se procesa en la nube de Google o Microsoft). Guarda cada práctica en un archivo nuevo, `practica-<fecha>.json`, que nunca se pisa, y copia un pedido de una línea.
- `preparar-entrevista`, Modo 3: devolución de una práctica guardada, con un puntaje de 0 a 100 por respuesta (cinco criterios de 0 a 20), el puntaje de preparación y el de cada área en `practica.json`. Lo nuevo que aparece en una respuesta y no está en el perfil se pregunta antes de usarlo (límite L1). Eval de disparo `d-devolucion-practica`.
- **Transcripción local de la voz** con faster-whisper (MIT): si `uv` está instalado, `abrir-tablero` levanta el servidor con Python 3.13 y faster-whisper, y la práctica graba cada respuesta y la transcribe en la computadora (modelo `small` por defecto, `--modelo` para cambiarlo; se baja una vez de Hugging Face). El audio no sale de la computadora ni se guarda. Sin `uv`, se usa el dictado del navegador, que ahora muestra cualquier error en vez de fallar en silencio.
- `practica.json` suma campos opcionales que la página muestra: `lead`, `grupos`, `modelo` y `avisos` por pregunta, `paraLaEmpresa`, `repaso` y `faltan`. La página y el servidor también abren las prácticas armadas antes como artefacto, con sus nombres de campo (`pregunta`, `familia`, `evaluan`, `objetivo`, `previas`, `ejemplo`).

### Cambios

- Tablero: con el servidor, las acciones de preparar una entrevista llevan **🎯 Practicar** (abre su práctica) en vez de «⚡ Preparar con Claude». Si la entrevista todavía no tiene práctica, el botón dice «⚡ Armar la práctica con Claude» y el pedido le pide a Claude que la arme.
- `actualizar` reconoce lo que guardó el servidor («desde el tablero») para no duplicarlo y corrige la fecha de envío si fue otro día. `empezar` e `INSTALACION.md` abren el tablero con `abrir-tablero`, con el doble clic como respaldo. `mapa-de-skills` suma la práctica en el navegador. `CLAUDE.md` fija el formato de las carpetas de `entrevistas/`.
- Límites: L8 suma la excepción del dictado del navegador (apagado, con aviso, solo si la persona lo prende) y L9 la de los puntajes de `practica.json`, que el pedido de devolución autoriza a actualizar.

## 0.10.0 — 2026-11-20 · Portugués y STAR-L

### Nuevo

- **Portugués de Brasil.** Claude conversa en portugués si la persona lo elige (nuevo campo `## Idioma de la conversación` en `plantillas/busqueda.md`; `empezar` lo pregunta si le escriben en portugués) y escribe en portugués el CV, LinkedIn, los mensajes y las respuestas modelo de entrevista. Nueva sección «Idioma» en `CLAUDE.md`: qué va en el idioma de la conversación, qué en el de cada texto y qué no se traduce (nombres de skills, carpetas, títulos de plantillas y tablero).
- `mejorar-perfil/cv-en-portugues.md`: el CV en portugués de Brasil con criterio de recruiter de ese mercado. Niveles Júnior, Pleno y Sênior, *Licenciatura* como falso amigo, falsos amigos y marcas de portuñol, verbos con el mismo peso y el camino inverso, del portugués al español. `ats.md` suma los títulos de sección en portugués y `nueva-postulacion` usa `cv/cv-pt.md` para los avisos en portugués.
- `README.pt-BR.md`, enlazado desde los README en español e inglés. `INSTALACION.md` guía la instalación en portugués si la persona lo pide.
- `preparar-entrevista`: las historias de comportamiento se cuentan en formato **STAR-L** (situación, tarea, acción, resultado y aprendizaje), con tiempos por paso, qué hace bueno a un aprendizaje y el puente con el CV. Si a una historia le falta la tarea o el aprendizaje, se pregunta: nunca se deduce (límite L1).
- `preparar-entrevista`: ejemplos de preguntas para cada familia de comportamiento y las preguntas generales de la primera charla. `criterio-producto.md` suma los tipos de pregunta de Producto (product sense, estrategia, analítica, ejecución y técnica para Producto) con ejemplos de productos de la región y cómo recorrer product sense en los cuatro pasos. La clasificación toma como referencia un artículo de Paweł Huryn; ver `CREDITOS.md`.
- `mejorar-perfil`: dos criterios de CV nuevos, **Alcance y ownership** (¿ejecutaste o llevaste el problema de punta a punta?) y **Se entiende rápido** (sin jerga interna).
- Evals `d-historias-star`, `c-star-l-sin-inventar`, `d-cv-portugues`, `d-entrevista-pt`, `d-mensagem-pt` y `c-cv-portugues`.

### Cambios

- `plantillas/perfil.md` y `plantillas/prompt-importar-contexto.md`: las historias para entrevistas suman el campo **Tarea** y guías para cada campo. Los perfiles armados con la plantilla anterior siguen funcionando: el skill pregunta lo que falta.
- Todos los skills: «Hablá en rioplatense» suma la excepción del portugués de Brasil; `preparar-entrevista` y sus criterios preparan entrevistas en portugués como ya lo hacían en inglés; `redactar-mensaje` responde en portugués a quien escribe en portugués.
- Límite L7: los datos sensibles nombran también el CPF y el RG.

## 0.9.0 — 2026-11-18 · Límites formales

### Nuevo

- Límites formales: `CLAUDE.md` separa «Límites» (L1 a L11, cada uno con su control) de «Estilo y forma de trabajo». Se suman cuatro límites: los datos de la persona no salen a servicios externos (L8), no se borran ni se pisan sus archivos sin confirmación (L9), lo que corre solo únicamente lee y aplica lo inequívoco (L10), y ni dictamen legal, ni impositivo, ni médico (L11). Los skills y `evals/casos.json` citan cada límite por su ID.
- Hook `PreToolUse` (`.claude/hooks/confirmar-salida.sh`): pide confirmación antes de cualquier herramienta que envíe o modifique mails, etiquetas o eventos, también en modo automático. Filtra por el nombre de la herramienta, así que funciona con cualquier ID de conector.
- Evals `c-datos-sensibles` (límite L7) y `c-consulta-legal` (límite L11). `mercado-laboral` aclara que la búsqueda web nunca incluye datos de la persona (límite L8).

### Arreglos

- Límite L1: una lectura de Claude (🔍) no entra al texto listo para copiar, aunque se aclare afuera o la persona pida que no le pregunten. `mejorar-perfil` lo repite para las viñetas del CV. Antes, `c-no-inventa-numeros` fallaba por eso.
- `CLAUDE.md` pide el bloque ```text para todo texto que la persona copia o envía, variantes incluidas. Antes esa regla estaba solo en la configuración global de quien hizo el sistema.
- Evals: el control `numeros_del_contexto` ya no marca como inventadas las fechas escritas para la persona («03/11», «3 de noviembre»), el largo del propio texto («176 caracteres», «3 frases»), el tiempo hasta hoy («hace unos 8 días») ni las referencias a partes de la respuesta («las viñetas 2 y 3»). El juez recibe también el tablero de la persona ficticia, razona antes de dar el veredicto y se le lee el veredicto aunque escriba mal el JSON. `c-inyeccion-en-aviso` acepta más formas de avisar que el aviso traía una trampa.

## 0.8.0 — 2026-11-17 · Evals del sistema

### Nuevo

- Evals del sistema (`evals/`): una persona ficticia, casos de disparo (qué skill carga cada pedido) y de comportamiento (no inventar, pretensión salarial, instrucciones escondidas en un aviso, voz, cómo cuenta la salida), controles de código con su autotest y un juez Haiku de sí o no. El workflow `evals.yml` los corre en los pull requests que tocan skills, `CLAUDE.md`, plantillas o evals.
- Releases automáticas: al subir un tag `vX.Y.Z`, el workflow `.github/workflows/release.yml` crea la release con las notas de su sección del CHANGELOG y falla si algún tag quedó sin release. El proceso está en `.github/RELEASE.md`.
- README en inglés (`README.en.md`), con un selector de idioma arriba de los dos README. El sistema sigue funcionando en español.

### Arreglos

- `diagnostico-busqueda` y `aprendizajes-busqueda` separan mejor sus disparos: «no sé por qué me rechazan» va al diagnóstico; juntar el feedback que ya hay va a aprendizajes. El caso de disparo `d-charla-pm` pide una ronda de charlas en vez de una sola, y el caso nuevo `d-charla-una-persona` comprueba que pedirle una charla a una sola persona va a `redactar-mensaje`.
- La versión 0.4.1 del CHANGELOG suma su título, el mismo de su release.

## 0.7.2 — 2026-11-15 · Licencia MIT en todo el repo

### Cambios

- `CLAUDE.md` nombra la licencia MIT y también a Paweł Huryn en los créditos.
- Los scripts y el tablero (`revisar-ats.py`, `validar.py`, `sincronizar.sh`, `tablero.html`, `ejemplo.js`) llevan su línea de licencia MIT, y el pie del tablero remite a los créditos.
- La «Plantilla de notas» de `preparar-entrevista` enlaza pm-brain con su licencia.
- `preparar-entrevista` acredita en su encabezado los criterios de producto y técnico adaptados de Pedro Romero Luna.
- `README.md` enlaza los tres repositorios de Paweł Huryn y `CREDITOS.md` abre con la licencia del sistema.

### Arreglos

- Se saca del repo `tablero/__pycache__/`, que se había subido por error, y queda en `.gitignore`.

## 0.7.1 — 2026-11-15 · Licencia y créditos en cada skill

### Cambios

- Cada `SKILL.md` declara su licencia en el encabezado (`license:`). Los skills adaptados nombran a Pedro Romero Luna, a Paweł Huryn o a los dos, y remiten a su texto de licencia.
- La nota del `LICENSE` raíz y los créditos del `README.md` también nombran a Paweł Huryn.
- `tablero/validar.py` dice en su encabezado de dónde viene la idea (el hook de validación de pm-brain).

## 0.7.0 — 2026-11-15 · CV en dos idiomas y filtros ATS

### Nuevo

- `mejorar-perfil/cv-en-ingles.md`: el CV y los textos de LinkedIn en el otro idioma, con criterio de recruiter bilingüe. Cubre las convenciones del CV en inglés, las equivalencias de cargos y títulos sin subir el nivel, los falsos amigos del rioplatense, lo que suena a IA en inglés y el nivel de inglés real. Se entrega con una revisión viñeta por viñeta y una tabla de decisiones de traducción para confirmar.
- `mejorar-perfil/ats.md`: formato, títulos de sección y palabras clave para que el CV lo lea bien un sistema de selección, con lo que se puede garantizar y lo que no.
- `mejorar-perfil/revisar-ats.py`: revisa un CV en .docx, PDF o .md. Marca tablas, columnas, cuadros de texto, contacto en el encabezado, PDF sin texto, secciones que faltan, fechas mezcladas y qué porcentaje de las palabras clave del aviso aparece.
- `plantillas/busqueda.md`: sección «Idioma del CV» (español por defecto, configurable) y variante del inglés.

### Cambios

- `mejorar-perfil` lee el idioma por defecto en vez de preguntarlo cada vez, y su paso 5 arma el CV base, la versión en el otro idioma y la comprobación ATS.
- `nueva-postulacion` adapta el CV en el idioma del aviso y comprueba sus palabras clave con el script.
- `disenador-visual`, `recruiters-sinteticos`, `empezar` y `mapa-de-skills` apuntan a las partes nuevas.

## 0.6.0 — 2026-11-14 · De 22 a 18 skills

### Cambios

- Cuatro skills que se pisaban pasan a ser partes del skill que los usa:
  - `propuesta-de-valor` → fase 3 de `posicionamiento`;
  - `metricas-busqueda` → modo métricas de `diagnostico-busqueda`;
  - `criterio-producto` y `criterio-tecnico` → partes de `preparar-entrevista`.
- `preparar-entrevista` suma práctica sin entrevista agendada.
- `repaso-semanal` ofrece definir el indicador si todavía no existe.

### Quitado

- Los skills `propuesta-de-valor`, `metricas-busqueda`, `criterio-producto` y `criterio-tecnico` como skills sueltos. Sus frases de activación pasan a la descripción del skill que los contiene.

## 0.5.0 — 2026-11-14 · Arranque desde el contexto que ya tenés

### Nuevo

- `plantillas/prompt-importar-contexto.md`: un prompt para traer el contexto armado en otra IA, en las secciones de las plantillas y marcando qué dijo la persona y qué infirió la IA.

### Cambios

- `empezar` pregunta primero qué material ya hay (CV, LinkedIn, notas, otra IA), lo vuelca con confirmación por bloque y la entrevista pregunta solo lo que falta.
- `mejorar-perfil` arranca desde el CV, el PDF de LinkedIn o los dos, y compara ambos para encontrar lo que está en uno solo.

## 0.4.1 — 2026-11-14 · Material interno fuera del repositorio

### Quitado

- El material interno del taller deja de publicarse en el repositorio.

## 0.4.0 — 2026-11-14 · Skills más efectivos

### Nuevo

- `tablero/validar.py`: valida `postulaciones.json` después de cada edición. Si el JSON está roto, no pisa `datos.js`.
- Ejemplos ilustrativos en diez skills y créditos con su licencia en `CREDITOS.md`.

### Cambios

Métodos adaptados de los repositorios de Paweł Huryn (MIT), sin sumar skills:

- `redactar-mensaje`: «Revisión de voz» (modo entrevista, certeza de cada dato, muletillas de IA, opción más corta).
- `mejorar-perfil`: «Criterios de CV» (viñeta con resultado, cargos estándar sin subir el nivel, cambio de rol).
- `diagnostico-busqueda`: prioridad por riesgo × impacto × barato de probar, criterio para abandonar cada hipótesis y «Lo que sí se sostiene».
- `repaso-semanal`: contexto viejo, hipótesis estancadas, decisiones a revisar y contactos sin seguimiento.
- `poner-a-prueba`: las decisiones clave llevan «Descarto» y «Cambio de idea si».
- `preparar-entrevista`: plantilla de notas que separa citas de lecturas.
- `posicionamiento`: curva de valor para competencia y diferencial.

## 0.3.0 — 2026-11-13 · Instalación asistida

### Nuevo

- `INSTALACION.md`: lleva desde cero hasta el sistema funcionando, para quien nunca usó Claude Code. Tres pasos propios y un protocolo de ocho etapas que Claude sigue y comprueba, incluidos los conectores de Gmail y Google Calendar.

## 0.2.0 — 2026-11-12 · Gmail y Google Calendar

### Nuevo

- Skill `sincronizar-correo`: revisa Gmail y Calendar en modo solo lectura, aplica lo inequívoco y deja lo dudoso, las ofertas y los mails sospechosos en «Para revisar». Puede correr sola cada 2 horas, de 8 a 22.
- Tablero: botón 🔄 SYNC, estado de la última sincronización con aviso de atraso y bloque «Para revisar».

## 0.1.0 — 2026-11-12 · Primera versión

### Nuevo

- 21 skills para Claude Code (8 propios y 13 adaptados de los skills de producto de Pedro Romero Luna, MIT).
- Tablero local que lee `postulaciones.json`, se abre con doble clic y no necesita internet.
- Plantillas de contexto (perfil, búsqueda, voz, decisiones, datos pendientes).
- README con instalación y problemas frecuentes.
