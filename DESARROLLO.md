# Portafolio de Danny Valderrama

[Ver el sitio en español](https://ddev1822.github.io/DDev1822/) · [Open in English](https://ddev1822.github.io/DDev1822/en/) · [Perfil de GitHub](https://github.com/DDev1822)

GitHub Pages publica la carpeta `docs` de la rama `main` de este repositorio. El generador `perfil.py` enlaza la web desde el perfil y el catálogo en ambos idiomas. Para preparar una copia sin ese enlace puedes usar la variable de entorno `PAGES_VERIFICADA=0`.

## Desarrollo local

El perfil de GitHub se lee en [español](README.md) y [English](README.en.md). La web estática está en `docs`. No necesita un servidor de aplicaciones ni servicios de terceros.

## Editar el catálogo

1. Actualiza `contenido/proyectos.json`. Cada ficha tiene una clave estable, un grupo, herramientas y textos en dos idiomas. Los seis campos de cada idioma son nombre, especialidad, resumen, aporte, detalle y alcance.
2. Conserva dos vistas de producto por ficha en `docs/recursos/productos`. En el catálogo, el campo `screens` guarda el nombre de cada archivo, sus dimensiones y, en ambos idiomas, la etiqueta y la descripción. La primera imagen aparece en la tarjeta. Si el proyecto carece de capturas, se usa `docs/recursos/figuras/<clave>.svg`. Los enlaces opcionales deben apuntar a recursos públicos.
3. Desde la raíz del repositorio, genera el contenido y compruébalo con Python 3.9 o posterior.

```sh
python generar.py
python perfil.py
python -m unittest discover -s pruebas -v
```

Abre `docs/index.html` o `docs/en/index.html` en un navegador. Para revisar la navegación desde un servidor estático local puedes usar `python -m http.server 8000 --bind 127.0.0.1 --directory docs`.

Los archivos HTML y Markdown ya están generados. Los textos de la biografía y los premios están en `formacion.py`. La selección breve de proyectos del perfil se controla en `perfil.py`. Las portadas PNG son vistas estáticas del modelo.

## Navegación y capturas

La barra permanece visible al desplazarse. El símbolo de DrillStone y **DS DeepDev (DDev1822)** llevan al inicio. La plantilla común de `generar.py` coloca el identificador debajo del nombre hasta 550 px y entre 811 y 1159 px. Así deja sitio a los enlaces cuando aparece la navegación horizontal. En pantallas pequeñas, el botón de menú despliega los enlaces y Escape vuelve al botón. Cada sección conserva espacio para la barra cuando se abre mediante un enlace directo.

Los [15 proyectos](docs/index.html?proyectos=todos#proyectos) incluyen dos vistas cada uno. Elige una y pulsa **Ampliar** para abrir el original. Las pantallas verticales mantienen sus proporciones. Con JavaScript desactivado, las [fichas estáticas](docs/casos.html) muestran ambas vistas.

El [simulador de DS TailingsLab](docs/tailingslab.html#simulador) permite ajustar la mezcla, la ruta, la capacidad, el agua y la tasa real. El cálculo local compara 42 planes con datos sintéticos de la demostración. Usa las tablas de resultados de `tailings-model.js` y el dibujo de `tailings-mine.js`. La descarga CSV se crea en el navegador. Si la base es inviable, la diferencia económica es teórica.

[DS MATRIX · Interiores 3D](docs/casos.html#interiores) documenta un flujo de fotogrametría sobre Linux con WSL 2, Python y Docker. Las dos capturas proceden de un ensayo con imágenes sintéticas.

La ficha de [DS TailingsLab](docs/tailingslab.html) y su [versión en inglés](docs/en/tailingslab.html) comparan tres capacidades con una tasa del 10 %. La [comparación de tasas](docs/tailingslab.html#tasa) fija la capacidad en 68.000 m³ y el agua en 34.000 m³. Para cada tasa se compara el mejor plan viable de cada ruta con la misma mezcla base del 40 % de A con remanejo. Los importes son sintéticos, consideran una sola obra y se redondean al final. Ambas comparaciones funcionan sin JavaScript.

Antes de reemplazar una captura, comprueba que no exponga datos de alumnos, cuentas privadas o rutas locales. Las descripciones en ambos idiomas deben distinguir entre una demostración, un modelo conceptual y un resultado de campo.

El simulador muestra un ejercicio académico. En GÉNESIS se ven el acceso y un curso piloto. El mapa histórico corresponde a abril de 2026 e incluye la atribución de Leaflet y [OpenStreetMap](https://www.openstreetmap.org/copyright). Los ejemplos de PlanMinUPN proceden de Quebrada Verde, el conjunto de demostración docente DS00 con 42 sondajes.

## Credenciales y currículum

El archivo `contenido/formacion.json` contiene certificados, especializaciones, cursos y ejercicios con enlaces públicos. Los nombres de las versiones del plan de estudios distinguen certificaciones diferentes. La ficha Full-Stack muestra la carga aproximada de ese programa. Las horas de las distintas credenciales se superponen.

En `microsoft` se distinguen el plan, las cuatro rutas y los módulos de Azure y C#. En ambos idiomas se usan enlaces al catálogo. Los comprobantes personales y el historial de la cuenta quedan fuera de este árbol. Enlaces directos a [Microsoft Learn](docs/index.html#microsoft-learn), [Azure](docs/index.html#learn-azure) y [C#](docs/index.html#learn-csharp).

El sitio, el perfil y sus versiones en inglés enlazan al [CV público en español](docs/cv/Danny-Valderrama.pdf). Reemplaza ese archivo solo por una copia preparada para compartir. Mantén los respaldos de la universidad, las capturas de certificados y el CV de uso personal fuera del repositorio.

[Perfil](docs/index.html#perfil), [Formación](docs/index.html#formacion) y [Premios](docs/index.html#premios) son secciones independientes y aparecen en ese orden. La foto se sirve desde `docs/recursos/danny-valderrama.png`. Es una copia local de la foto de perfil de DDev1822 en GitHub, de 460 × 460 píxeles.

El menú de Formación y las pestañas comparten las categorías de `education_links` en `formacion.py`. Los destinos son [Desarrollo full-stack](docs/index.html#fullstack), [IA en Azure y C#](docs/index.html#microsoft-learn), [Datos y MLOps](docs/index.html#universidades) y [Cursos y talleres](docs/index.html#cursos). El botón junto a Formación abre el selector. Las flechas izquierda y derecha cambian de pestaña, Inicio y Fin llevan a los extremos. Sin JavaScript se muestran las cuatro secciones seguidas.

La lista de [certificaciones](docs/index.html#certificaciones) y las dos listas de módulos mantienen sus enlaces directos. Al cambiar de idioma se conserva el destino.

## Modelo de bloques

`muestra.py` genera el conjunto sintético a partir de una semilla fija. El archivo `docs/ejemplo/bloques.csv` suministra las leyes al programa Python y, mediante `generar.py`, a ambas páginas. La visualización interactiva está en `docs/recursos/modelo.js`.

Cada bloque tiene igual masa. Se incluyen los bloques con ley mayor o igual al umbral, se calcula la media aritmética y se redondea el resultado a dos decimales. Si no hay bloques seleccionados, la interfaz muestra una raya.

```sh
python docs/ejemplo/ley_corte.py --corte 0.55
```

El conjunto tiene 24 × 20 coordenadas y emplea porcentajes de cobre. Los datos y el relieve son ilustrativos. La altura de las columnas representa ley, no altitud ni tonelaje.

## Recursos

El sitio utiliza la familia Inter con [licencia SIL Open Font License](docs/recursos/Inter-LICENSE.txt). Las 30 imágenes de producto se muestran completas en las fichas. Las ilustraciones SVG se conservan como respaldo. Los signos de DrillStone y DrillStone RoadLab identifican los proyectos de la marca.

## Perfil académico y fondos

En `formacion.py`, la función `profile_section` contiene las dos versiones del perfil y el recuento de trabajos de titulación. Para revisarlo, cuenta cada publicación una sola vez. Un mismo trabajo puede acreditar una asesoría y un jurado. Las presidencias se incluyen en los jurados. Al actualizar el recuento, revisa los textos en ambos idiomas, las pruebas de `pruebas/test_sitio.py` y la página de docencia del CV.

La carpeta `docs/recursos/fondos/` contiene cinco imágenes WebP y seis ilustraciones SVG. La portada y el filtro de minería utilizan escenas de DS MineLab. El chip, el aula y la medalla son ilustraciones generadas para ambientar la página. Las imágenes de los proyectos y el retrato se guardan por separado.

Los estilos de `docs/recursos/estilo.css` usan `:has()` con `aria-pressed` en Proyectos y `aria-selected` en Formación. Los navegadores sin ese selector mantienen la ilustración inicial de cada sección. Los fondos decorativos se ocultan al imprimir y en el modo de colores forzados. La navegación conserva el mismo comportamiento en los dos idiomas.
