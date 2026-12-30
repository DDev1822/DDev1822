# Proyectos y herramientas

[Abrir portafolio interactivo](https://ddev1822.github.io/DDev1822/) · [Volver al perfil](README.md)

Esta selección reúne proyectos de minería, educación, cartografía y audio. En los desarrollos de acceso restringido describo mi aporte y las herramientas utilizadas. Los enlaces de código llevan a recursos públicos.

## DSRL Global Simulator

**Simulación 3D** · Visor y motor de escenarios

[![Curva económica y tajo 3D en una simulación académica de la ley de corte.](docs/recursos/productos/simulador-base.jpg)](docs/recursos/productos/simulador-base.jpg)

[Escenario base](docs/recursos/productos/simulador-base.jpg) · [Global AI](docs/recursos/productos/simulador-ia.jpg)

Integré un visor 3D de seis fases de minado con el análisis de tonelaje y valor actual neto. El usuario puede comparar escenarios antes de modificar sus supuestos.

El asistente de IA propone cambios. La persona que analiza el plan revisa los ajustes y decide cuáles aplicar.

`TypeScript` · `React` · `Three.js` · `Azure OpenAI` · `Cloudflare Workers`

## GÉNESIS · DS LearnLab

**Tecnología educativa** · Piloto local con datos simulados

[![Pantalla de acceso al campus de ingeniería de DS LearnLab.](docs/recursos/productos/genesis-campus.png)](docs/recursos/productos/genesis-campus.png)

[Campus](docs/recursos/productos/genesis-campus.png) · [Panel docente](docs/recursos/productos/genesis-docente.png)

Dirijo el desarrollo de un campus para la formación minera. El piloto local conecta dirección, coordinación, docentes y estudiantes. Probamos la publicación, entrega y calificación de tareas con datos simulados.

El piloto utiliza Python, JavaScript y SQLite. El núcleo académico usa FastAPI y PostgreSQL. En un ensayo separado evaluamos la búsqueda y cita de materiales de Kai Copilot con 84 consultas sintéticas.

`Python` · `JavaScript` · `SQLite` · `FastAPI` · `PostgreSQL`

## Observatorio de Conflictos Mineros del Perú

**Cartografía web** · Mapa interactivo publicado

[![Mapa de calor de los conflictos mineros del Perú en abril de 2026, con base cartográfica de OpenStreetMap.](docs/recursos/productos/observatorio-mapa.jpg)](docs/recursos/productos/observatorio-mapa.jpg)

[Mapa · abr. 2026](docs/recursos/productos/observatorio-mapa.jpg) · [Relaciones](docs/recursos/productos/observatorio-relaciones.png)

Publiqué un mapa que relaciona hechos, territorios y actores. Cada caso reúne documentos que permiten contrastar los relatos antes de sacar conclusiones.

También se pueden comparar las inscripciones del Registro Integral de Formalización Minera por departamento y fecha. El portal tiene fines académicos.

`TypeScript` · `Next.js` · `React` · `Leaflet` · `React Flow` · `Zod`

[Abrir el mapa](https://ddev1822.github.io/Conflictos_Mineros/) · [Código en GitHub](https://github.com/DDev1822/Conflictos_Mineros)

## PlanMinUPN

**Docencia con IA** · Plantilla docente pública

[![Visor de los 42 sondajes de Quebrada Verde, el caso de demostración docente DS00.](docs/recursos/productos/planmin-sondajes.png)](docs/recursos/productos/planmin-sondajes.png)

[Sondajes 3D](docs/recursos/productos/planmin-sondajes.png) · [Litología](docs/recursos/productos/planmin-litologia.png)

Diseñé la experiencia de Planeamiento de Minado y guié a cinco equipos en el uso de Python y agentes de IA. Cada equipo programó sus propios algoritmos para validar datos y visualizar trayectorias de sondajes en 3D.

La plantilla pública organiza el trabajo, las pruebas y la documentación. Los algoritmos de los estudiantes son de sus respectivos equipos.

`Python` · `PyCharm` · `Git` · `GitHub` · `Excel` · `Agentes de IA`

[Ver plantilla en GitHub](https://github.com/DDev1822/PlanMinUPN)

## DS TailingsLab

**Relaves y cierre de minas** · Piloto conceptual con datos sintéticos

[![Con un 55 % del acopio A y acceso directo a la obra, los relaves del plan simulado ocupan 65.300 m³.](docs/recursos/productos/tailingslab-mina.png)](docs/recursos/productos/tailingslab-mina.png)

[Mina](docs/recursos/productos/tailingslab-mina.png) · [42 planes](docs/recursos/productos/tailingslab-planes.png)

Desarrollé un simulador que combina 21 mezclas de dos acopios con dos rutas para transportar el material de cobertura. Evalúa 42 planes semanales y descarta los que exceden el límite de agua fresca o la capacidad del depósito de relaves.

Con 68.000 m³ de capacidad, 28 planes cumplen ambos límites. Al subir la tasa de descuento real del 10 % al 16 %, cambia el plan de mayor valor. La mezcla pasa de 55 % de A con acceso directo a 75 % de A con remanejo.

`JavaScript` · `Canvas 2D` · `SVG` · `HTML` · `CSS` · `CSV` · `JSON`

[Probar simulador](https://ddev1822.github.io/DDev1822/tailingslab.html#simulador) · [Comparar escenarios](https://ddev1822.github.io/DDev1822/tailingslab.html#escenarios)

## DS MATRIX · Interiores 3D

**Fotogrametría en Linux** · Ensayo local con imágenes sintéticas

[![Corte frontal de la sala sintética en el visor de DS MATRIX, con 72 vistas alineadas y ocho texturas.](docs/recursos/productos/interiores-sala.png)](docs/recursos/productos/interiores-sala.png)

[Sala 3D](docs/recursos/productos/interiores-sala.png) · [Revisión de fotos](docs/recursos/productos/interiores-lote.png)

Desarrollé un flujo local para planificar la captura, revisar las fotos y explorar la malla en 3D. En Linux con WSL 2, un servicio en Python coordina el procesamiento con NodeODM en Docker. La GPU busca coincidencias entre imágenes y la CPU comprueba la geometría con OpenSfM.

En una prueba sin conexión, el sistema alineó las 72 vistas de una sala sintética. El visor abrió una malla de 462.319 triángulos con ocho texturas. El corte frontal permite inspeccionar el interior y detectar huecos en la reconstrucción.

`Linux` · `Python` · `Docker` · `WSL 2` · `NodeODM` · `OpenSfM` · `JavaScript` · `WebGL`

## MFV–LUJO

**Planeamiento minero** · Estudio computacional

[![Valor actual neto de los ocho planes de extracción frente al óptimo de referencia del experimento.](docs/recursos/productos/mfv-lujo-planes.png)](docs/recursos/productos/mfv-lujo-planes.png)

[Ocho planes](docs/recursos/productos/mfv-lujo-planes.png) · [Comparación](docs/recursos/productos/mfv-lujo-comparacion.png)

Modelé el flujo de valor y comparé ocho calendarios de extracción. Para cada alternativa verifiqué el orden de los bloques, la capacidad de producción y el balance de inventarios.

El módulo de optimización de vida de mina usa SciPy y HiGHS. Los ocho planes corresponden a un experimento de comparación con un evaluador común.

`Python` · `NumPy` · `pandas` · `Matplotlib` · `SciPy` · `HiGHS`

## DrillStone RoadLab

**Análisis de acarreo** · Visor de diagnóstico

[![Red de acarreo sobre el modelo del tajo en el tablero de demostración de DrillStone RoadLab.](docs/recursos/productos/roadlab-terreno.png)](docs/recursos/productos/roadlab-terreno.png)

[Vías en 3D](docs/recursos/productos/roadlab-terreno.png) · [Impacto por tramo](docs/recursos/productos/roadlab-tramos.png)

Diseñé un visor 3D que combina topografía, ciclos de acarreo y demoras. Comparar flotas y recorridos permite localizar dónde se pierde tiempo y plantear una inspección.

El análisis identifica puntos que requieren revisión en campo. Las diferencias observadas pueden tener varias causas.

`Python` · `NumPy` · `pandas` · `PyArrow` · `Parquet` · `HTML` · `JavaScript`

## DS MATRIX

**Fotogrametría** · Prototipo móvil y visor web

[![Malla de una cantera de ejemplo en el visor web de DS MATRIX, con procesamiento simulado.](docs/recursos/productos/matrix-cantera.png)](docs/recursos/productos/matrix-cantera.png)

[Cantera 3D](docs/recursos/productos/matrix-cantera.png) · [Visor móvil](docs/recursos/productos/matrix-movil.png)

Diseñé un prototipo móvil para planificar capturas con dron, revisar imágenes y explorar modelos texturizados. El mapa y el visor permiten cambiar de escala y punto de vista.

El visor se probó localmente en el navegador con tres mallas previamente procesadas en NodeODM.

`React Native` · `Expo` · `Node.js` · `NodeODM` · `Three.js` · `Leaflet`

## CRIS

**Asistente de operaciones** · Asistente de consulta

[![Consulta de producción en CRIS con datos simulados del turno y las fuentes de la respuesta.](docs/recursos/productos/cris-turno.png)](docs/recursos/productos/cris-turno.png)

[Turno](docs/recursos/productos/cris-turno.png) · [Tramos críticos](docs/recursos/productos/cris-prioridades.png)

Desarrollé un asistente para consultar indicadores de operación minera. CRIS busca los resultados, identifica la fuente y conserva los datos en modo de solo lectura.

La API valida lo que solicita el asistente. El código incluye un adaptador para Azure OpenAI y mantiene los cálculos en el sistema de análisis.

`Python` · `FastAPI` · `Pydantic` · `HTTPX` · `Azure OpenAI`

## CHAMPSME · Allin Kaq

**Exploración** · Flujo de validación de datos

[![Modelo conceptual preliminar de la veta V1 y los lentes de brecha de Allin Kaq en coordenadas locales.](docs/recursos/productos/champsme-geometria.png)](docs/recursos/productos/champsme-geometria.png)

[Modelo 3D](docs/recursos/productos/champsme-geometria.png) · [Consola](docs/recursos/productos/champsme-consola.png)

Automaticé el control de calidad de las tablas de exploración en el caso conceptual Allin Kaq. El programa identifica registros duplicados y errores que pueden alterar la trayectoria.

A partir de las mediciones de orientación reconstruí los sondajes con el método de mínima curvatura. La herramienta se ejecuta desde la línea de comandos.

`Python` · `Pydantic` · `PyYAML` · `Typer` · `Rich` · `pytest`

## GENEX Engine

**Evaluación académica** · Motor de evaluaciones

[![En GENEX, una matrícula ficticia permite elegir un ejercicio para el turno reservado.](docs/recursos/productos/genex-reserva.png)](docs/recursos/productos/genex-reserva.png)

[Reserva](docs/recursos/productos/genex-reserva.png) · [Entrega](docs/recursos/productos/genex-entrega.png)

Diseñé las evaluaciones de Gestión y Planeamiento de Minado. GENEX genera casos individuales, comprueba los resultados y permite reservar un turno de examen.

La generación de documentos combina plantillas de Excel, Word y PDF. La revisión de resultados se realiza antes de entregar cada caso.

`Python` · `FastAPI` · `SQLite` · `openpyxl` · `python-docx` · `ReportLab`

## DrillStone Road Control

**Inspección de vías** · Aplicación móvil

[![Mapa de pérdida de velocidad y valor en un escenario de demostración de Road Control.](docs/recursos/productos/road-control-tablero.png)](docs/recursos/productos/road-control-tablero.png)

[Prioridades](docs/recursos/productos/road-control-tablero.png) · [Inspección](docs/recursos/productos/road-control-campo.png)

Creé una aplicación móvil para registrar inspecciones de vías de acarreo y comparar las intervenciones pendientes. La prioridad incorpora el impacto operativo y el costo estimado.

El cliente móvil se conecta a una API de Python. SQLite es una de las opciones de almacenamiento para el registro de inspecciones.

`TypeScript` · `React Native` · `Expo` · `Python` · `FastAPI` · `SQLite`

## Kai Security Py

**Programación en el aula** · Prototipo local

[![Catálogo docente de Kai Security Py con dos cursos de ejemplo.](docs/recursos/productos/kai-security-catalogo.png)](docs/recursos/productos/kai-security-catalogo.png)

[Cursos](docs/recursos/productos/kai-security-catalogo.png) · [Rúbrica](docs/recursos/productos/kai-security-rubrica.png)

Desarrollé un prototipo local para supervisar evaluaciones de programación. El docente puede recuperar una sesión interrumpida y revisar el resultado de la calificación automática.

El prototipo combina un complemento para PyCharm con una aplicación docente y rúbricas de evaluación. La revisión final queda en manos del profesor.

`Python` · `SQLite` · `Tkinter` · `Java` · `IntelliJ Platform` · `PyCharm`

## D.U.R.O. Audio Pro

**Audio digital** · Estudio de grabación local

[![Edición multipista de Pródigo con las formas de onda, los arreglos y el mezclador de D.U.R.O.](docs/recursos/productos/duro-produccion.png)](docs/recursos/productos/duro-produccion.png)

[Producción](docs/recursos/productos/duro-produccion.png) · [Cabina vocal](docs/recursos/productos/duro-cabina.png)

Desarrollé una cabina de grabación para comparar tomas vocales frase por frase. Permite medir ruido y detectar saturación antes de seleccionar la interpretación.

La interfaz en React organiza la escucha y la selección de tomas. El procesamiento de señal en Python prepara la mezcla para exportarla.

`Python` · `NumPy` · `SciPy` · `SoundFile` · `React` · `TypeScript` · `Vite`
