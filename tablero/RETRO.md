# El tablero retro por dentro

`tablero/tablero-retro.html` muestra los datos de `postulaciones/postulaciones.json` como un pueblo en pixel art. Se abre con `abrir-tablero-retro` (`.bat` en Windows, `.command` en Mac), que levanta el servidor local en el puerto 8766. Con `?ejemplo` en la dirección muestra un pueblo de prueba.

El pueblo se usa con el teclado de una computadora; en tablet o celular, el kanban. Este archivo es para quien mantiene el sistema y para Claude cuando hace falta el detalle. Las reglas que Claude no puede romper están en `CLAUDE.md`.

## Qué lee y qué escribe

- **Lee** `datos.js` cada 10 segundos (como el kanban), `rol.md`, `empresa.md` y los aprendizajes de cada postulación (`/api/postulacion`), `contexto/perfil.md`, `posicionamiento.md` y `avatar.json` (`/api/perfil`), las prácticas de `entrevistas/` (`/api/practicas` y `/api/practica`) y la foto de `contexto/` (`/api/foto`).
- **Escribe** por el servidor solo lo mismo que el kanban: acción hecha y tarjeta movida entre columnas abiertas. Cerrar o reabrir una postulación queda como pedido para Claude.
- **Preferencias:** el servidor las guarda en `tablero/preferencias-retro.json` de la carpeta de datos (`/api/preferencias`, fuera del repositorio) y también quedan en el navegador. Al abrir, manda el archivo. Pasan solo claves y valores conocidos: `dia`, `velocidad`, `musica`, `efectos`, `minimapa`, `avatar` (con `club` si elegiste los colores de tu club), `ganadas`, `tema`, `nieve`, `estaciones`, `hemisferio`, `estiloMusica` y `mascota`. La posición del personaje y las figuritas ya vistas quedan solo en el navegador.

## El pueblo

- Cada columna es un barrio y cada postulación una casa, por orden alfabético. Un «!» del color de la prioridad más alta marca acciones pendientes.
- **Prioridades** (Enter) ordena las tareas igual que el kanban: primero lo vencido y lo de hoy, después por fecha y, a igual fecha, por prioridad. El orden vive en `tablero/comun.js`, junto con lo demás que comparten las tres páginas. Las cerradas tienen la puerta tapiada: se entra con A.
- Adentro de cada casa: la empresa (`empresa.md`), el rol, el encaje, el historial y un escritorio con las tareas y la preparación de la entrevista.
- **La plaza:** el tablón (tareas sueltas), el buzón (sobre gris, amarillo o rojo según las horas sin sincronizar), el calendario, las mudanzas y la **parada del colectivo**.
- **El colectivo del correo:** cuando `sync.ultima` cambia mientras el pueblo está abierto, llega a la parada, toca bocina y avisa cuántas novedades esperan en el buzón.
- **La Universidad** (`/mejorar-perfil` con lo aprendido), **el faro** (`/repaso-semanal`, prendido los viernes) y **tu casa**.
- **El lago de las preguntas**, entre la universidad y la calle: con A se tira la caña y se pesca una pregunta al azar de `entrevistas/*/practica.json`. Desde ahí se abre la práctica. Sin prácticas, «hoy no pica nada» y ofrece el pedido para armar una.

## Tu casa

- **Planta baja, la configuración en objetos:** casco (a pie o en bici), radio (música y estilo), lámpara (día y noche), timbre (sonidos), globo (minimapa), **cuadro** (tema, nieve, estaciones y hemisferio) y **cucha** (mascota).
- **Planta alta:** cama, trofeos (los logros de `contexto/perfil.md`, tal cual), espejo (`posicionamiento.md`), placard, escritorio para practicar, TV con los números de la búsqueda y **álbum de figuritas**.

## El personaje y el placard

- Tres figuras (varón, mujer, neutro), anteojos, piel y pelo, y siete ropas: seis fijas (una azul y oro, por Boca) y **«Tu club»**, con camiseta y detalle de los colores que elijas.
- **Ropa ganada:** el traje de entrevista aparece con una entrevista agendada y la remera de festejo con una oferta aceptada. Se avisa una vez y queda para siempre.
- **«Desde tu foto»:** si hay `contexto/foto.jpg` (o `.png`, `.webp`), el placard ofrece el pedido para que Claude escriba `contexto/avatar.json`:

  ```json
  {"base": "varon|mujer|neutro", "piel": "#rrggbb", "pelo": "#rrggbb", "barba": false, "anteojos": false, "nota": "una línea", "fecha": "AAAA-MM-DD"}
  ```

  La base se le pregunta a la persona, no se deduce de la foto. La foto no sale de la computadora (límite L8). Sin foto, el primer personaje sale al azar.

## La mascota

Un perro o un gato que va siempre a la baldosa que dejaste, un paso atrás. Ladra (o maúlla) cerca del buzón cuando hay novedades en «Para revisar», salta con un corazón cuando das una tarea por hecha, trae el diario cuando llega el colectivo y duerme la siesta después de 25 segundos sin moverte. Nunca reta: si no hay novedades, descansa.

## Temas y estaciones

- **Según la fecha:** fiestas del 8 de diciembre al 6 de enero, carnaval del 1 de febrero al 4 de marzo, primavera en su primer mes (del 21 de septiembre al 21 de octubre en el sur, del 20 de marzo al 20 de abril en el norte). También se puede fijar uno o ninguno.
- **Fiestas:** arbolito en la plaza, lucecitas que titilan en los techos, pan dulce en tu casa y fuegos artificiales el 31 de diciembre y el 1 de enero. La nieve está apagada por defecto (Navidad con calor) y, si se prende, también nieva en invierno.
- **Carnaval:** banderines en la plaza y papelitos.
- **Estaciones:** el pasto y los árboles cambian según el mes y el hemisferio; caen hojas en otoño y pétalos en primavera.
- **Oferta aceptada:** banderines y fuegos artificiales sobre la plaza durante un mes desde la última novedad de esa postulación.
- Con «reducir movimiento» prendido en el sistema, no caen nieve, hojas ni papelitos.

## La música

Se compone sola, compás a compás, con Web Audio: nunca suena igual y no usa archivos. Cada estilo es una receta (tempo, compás, acordes, ritmos, escala, bajo y acompañamiento): tranquila, aventura chiptune, milonga (en menor, con el 3-3-2 de la habanera), bossa nova (acordes con séptima y bajo sincopado) y villancico (en 3/4, con campanitas). En automático suena el villancico durante las fiestas y la tranquila el resto del año.

## Las figuritas

Doce, una por cada primera vez: postulación, análisis de encaje, envío, tarea hecha, follow-up, mudanza de barrio, correo sincronizado, respuesta de una empresa, práctica de entrevista, repaso semanal, puerta cerrada y oferta. Salen de los datos, sin archivo propio. La primera vez que se abre el pueblo, las que ya tenías entran sin aviso; después, cada nueva se avisa una vez.

## La foto del pueblo

La tecla **F** (o «📸 Sacar una foto del pueblo» en el menú de Enter) descarga un PNG con el dibujo del pueblo y un pie con la cantidad de casas y la fecha. No lleva nombres de empresas ni el de la persona.

## Teclas

Flechas para moverse · **A** mirar y entrar · **S** copiar el pedido para Claude · **D** dar por hecha una tarea · **Enter** prioridades, «Ir a Tu casa» y la foto · **M** minimapa · **F** foto · **Esc** cerrar.
