# Projects and tools

[Open interactive portfolio](https://ddev1822.github.io/DDev1822/en/) · [Back to profile](README.en.md)

Selected work across mining, education, mapping and audio. For restricted projects, I describe my contribution and the tools used. Source links lead to public resources.

## DSRL Global Simulator

**3D simulation** · Viewer and scenario engine

[![Economic curve and 3D pit in a classroom simulation of cut-off grade.](docs/recursos/productos/simulador-base.jpg)](docs/recursos/productos/simulador-base.jpg)

[Base scenario](docs/recursos/productos/simulador-base.jpg) · [Global AI](docs/recursos/productos/simulador-ia.jpg)

I integrated a six-phase 3D mine viewer with tonnage and net present value analysis. Users can compare scenarios before changing their assumptions.

An AI assistant suggests changes. The analyst reviews each proposal and decides whether to apply it.

`TypeScript` · `React` · `Three.js` · `Azure OpenAI` · `Cloudflare Workers`

## GÉNESIS · DS LearnLab

**Education technology** · Local pilot with synthetic data

[![Sign-in screen for the DS LearnLab engineering campus.](docs/recursos/productos/genesis-campus.png)](docs/recursos/productos/genesis-campus.png)

[Campus](docs/recursos/productos/genesis-campus.png) · [Instructor view](docs/recursos/productos/genesis-docente.png)

I lead development of a mining education platform. Its local pilot connects administrators, program coordinators, teachers and students. We tested assignment publication, submission and grading with synthetic data.

The pilot uses Python, JavaScript and SQLite. The academic core uses FastAPI and PostgreSQL. A separate test used 84 synthetic queries to evaluate how Kai Copilot finds and cites course materials.

`Python` · `JavaScript` · `SQLite` · `FastAPI` · `PostgreSQL`

## Mining Conflicts Observatory of Peru

**Web mapping** · Published interactive map

[![Peruvian mining conflicts heat map for April 2026, with a basemap by OpenStreetMap contributors.](docs/recursos/productos/observatorio-mapa.jpg)](docs/recursos/productos/observatorio-mapa.jpg)

[Map · Apr 2026](docs/recursos/productos/observatorio-mapa.jpg) · [Relationships](docs/recursos/productos/observatorio-relaciones.png)

I published an interactive map that connects events, places and stakeholders. Each case brings together documents so readers can compare accounts and form their own conclusions.

The portal also compares records in Peru’s mining formalization registry by region and date. It is designed for academic use.

`TypeScript` · `Next.js` · `React` · `Leaflet` · `React Flow` · `Zod`

[Open map](https://ddev1822.github.io/Conflictos_Mineros/) · [Code on GitHub](https://github.com/DDev1822/Conflictos_Mineros)

## PlanMinUPN

**AI-assisted teaching** · Public teaching template

[![3D view of 42 drillholes at Quebrada Verde, the DS00 teaching example.](docs/recursos/productos/planmin-sondajes.png)](docs/recursos/productos/planmin-sondajes.png)

[3D drillholes](docs/recursos/productos/planmin-sondajes.png) · [Lithology](docs/recursos/productos/planmin-litologia.png)

I designed the course project and guided five teams in the use of Python and AI agents. Each team wrote its own algorithms to validate data and visualize drillhole trajectories in 3D.

The public starter repository organizes project work, tests and documentation. Each team owns its student-written algorithms.

`Python` · `PyCharm` · `Git` · `GitHub` · `Excel` · `AI agents`

[View starter repository](https://github.com/DDev1822/PlanMinUPN)

## DS TailingsLab

**Tailings and mine closure** · Conceptual pilot with synthetic data

[![With 55% of the feed from stockpile A and direct access to the site, the simulated plan uses 65,300 m³ of tailings storage.](docs/recursos/productos/tailingslab-mina.png)](docs/recursos/productos/tailingslab-mina.png)

[Mine](docs/recursos/productos/tailingslab-mina.png) · [42 plans](docs/recursos/productos/tailingslab-planes.png)

I built a simulator that compares 21 blends from two stockpiles and two routes for delivering cover material to a closure site. It rules out any of the 42 weekly plans that exceed the freshwater limit or the available tailings storage capacity.

At 68,000 m³ of storage, 28 plans meet both limits. Raising the real discount rate from 10% to 16% changes the highest-value plan from 55% A with direct access to 75% A with rehandling.

`JavaScript` · `Canvas 2D` · `SVG` · `HTML` · `CSS` · `CSV` · `JSON`

[Try simulator](https://ddev1822.github.io/DDev1822/en/tailingslab.html#simulador) · [Compare scenarios](https://ddev1822.github.io/DDev1822/en/tailingslab.html#escenarios)

## DS MATRIX · Interiores 3D

**Photogrammetry on Linux** · Local test with synthetic images

[![Clipped view of the synthetic room in DS MATRIX, with 72 aligned images and eight textures.](docs/recursos/productos/interiores-sala.png)](docs/recursos/productos/interiores-sala.png)

[3D room](docs/recursos/productos/interiores-sala.png) · [Photo review](docs/recursos/productos/interiores-lote.png)

I built a local workflow to plan a capture, review photos and explore the resulting 3D mesh. On Linux under WSL 2, a Python service coordinates NodeODM in Docker. The GPU finds image matches and the CPU checks their geometry with OpenSfM.

In an offline test, the system aligned all 72 views of a synthetic room. The viewer loaded a mesh with 462,319 triangles and eight textures. A front clipping plane lets you inspect the interior and identify gaps in the reconstruction.

`Linux` · `Python` · `Docker` · `WSL 2` · `NodeODM` · `OpenSfM` · `JavaScript` · `WebGL`

## MFV–LUJO

**Mine planning** · Computational study

[![Net present value of eight extraction schedules against the reference optimum in the experiment.](docs/recursos/productos/mfv-lujo-planes.png)](docs/recursos/productos/mfv-lujo-planes.png)

[Eight plans](docs/recursos/productos/mfv-lujo-planes.png) · [Comparison](docs/recursos/productos/mfv-lujo-comparacion.png)

I modeled value flows and compared eight mining schedules. For each one I checked block precedence, production capacity and inventory balance.

The life-of-mine optimization module uses SciPy and HiGHS. The eight schedules came from a comparison experiment with a common evaluator.

`Python` · `NumPy` · `pandas` · `Matplotlib` · `SciPy` · `HiGHS`

## DrillStone RoadLab

**Haulage analysis** · Diagnostic viewer

[![Haul roads on a 3D pit model in the DrillStone RoadLab demo dashboard.](docs/recursos/productos/roadlab-terreno.png)](docs/recursos/productos/roadlab-terreno.png)

[3D roads](docs/recursos/productos/roadlab-terreno.png) · [Segment costs](docs/recursos/productos/roadlab-tramos.png)

I designed a 3D viewer that combines terrain, haul cycles and delays. Comparing fleets and routes helps locate time losses and focus field inspections.

The analysis flags sections for field review. Several factors can account for a difference in travel time.

`Python` · `NumPy` · `pandas` · `PyArrow` · `Parquet` · `HTML` · `JavaScript`

## DS MATRIX

**Photogrammetry** · Mobile prototype and web viewer

[![Sample quarry mesh in the DS MATRIX web viewer using simulated processing.](docs/recursos/productos/matrix-cantera.png)](docs/recursos/productos/matrix-cantera.png)

[3D quarry](docs/recursos/productos/matrix-cantera.png) · [Mobile viewer](docs/recursos/productos/matrix-movil.png)

I designed a mobile prototype for planning drone image capture, checking imagery and exploring textured models. The map and viewer support changes in scale and viewpoint.

The viewer was tested locally in a browser with three meshes previously processed in NodeODM.

`React Native` · `Expo` · `Node.js` · `NodeODM` · `Three.js` · `Leaflet`

## CRIS

**Operations assistant** · Query assistant

[![CRIS answers a shift production question using simulated data and shows the sources behind the answer.](docs/recursos/productos/cris-turno.png)](docs/recursos/productos/cris-turno.png)

[Shift](docs/recursos/productos/cris-turno.png) · [Priority segments](docs/recursos/productos/cris-prioridades.png)

I built an assistant for querying mining indicators. CRIS retrieves results, identifies their sources and keeps the underlying data read-only.

The API validates requests. The code includes an Azure OpenAI adapter and leaves calculations to the analytics system.

`Python` · `FastAPI` · `Pydantic` · `HTTPX` · `Azure OpenAI`

## CHAMPSME · Allin Kaq

**Exploration** · Data validation workflow

[![Preliminary 3D model of the V1 vein and breccia lenses at Allin Kaq in local coordinates.](docs/recursos/productos/champsme-geometria.png)](docs/recursos/productos/champsme-geometria.png)

[3D model](docs/recursos/productos/champsme-geometria.png) · [Console](docs/recursos/productos/champsme-consola.png)

I automated checks on exploration tables for the conceptual Allin Kaq case. The program flags duplicate records and errors that could distort the trajectory.

I used survey measurements and the minimum curvature method to reconstruct the drillhole paths. The tool runs from a command line.

`Python` · `Pydantic` · `PyYAML` · `Typer` · `Rich` · `pytest`

## GENEX Engine

**Academic assessment** · Assessment engine

[![A test registration in GENEX shows the exercise choices for a reserved exam slot.](docs/recursos/productos/genex-reserva.png)](docs/recursos/productos/genex-reserva.png)

[Booking](docs/recursos/productos/genex-reserva.png) · [Submission](docs/recursos/productos/genex-entrega.png)

I designed assessments for mining management and planning. GENEX creates individual cases, checks results and manages exam reservations.

The document workflow combines Excel, Word and PDF templates. Results are checked before each case is issued.

`Python` · `FastAPI` · `SQLite` · `openpyxl` · `python-docx` · `ReportLab`

## DrillStone Road Control

**Road inspections** · Mobile application

[![Road Control maps speed and value losses in a demo scenario.](docs/recursos/productos/road-control-tablero.png)](docs/recursos/productos/road-control-tablero.png)

[Priorities](docs/recursos/productos/road-control-tablero.png) · [Inspection](docs/recursos/productos/road-control-campo.png)

I built a mobile app to record haul road inspections and compare pending work. The priority calculation considers operational impact and estimated intervention cost.

The mobile client connects to a Python API. SQLite is one storage option for inspection records.

`TypeScript` · `React Native` · `Expo` · `Python` · `FastAPI` · `SQLite`

## Kai Security Py

**Programming education** · Local prototype

[![Kai Security Py instructor catalogue with two sample courses.](docs/recursos/productos/kai-security-catalogo.png)](docs/recursos/productos/kai-security-catalogo.png)

[Courses](docs/recursos/productos/kai-security-catalogo.png) · [Rubric](docs/recursos/productos/kai-security-rubrica.png)

I developed a local prototype for supervised coding assessments. The teacher can restore an interrupted session and review the automated score.

The prototype combines a PyCharm plugin with a teacher application and grading rubrics. Teachers make the final assessment.

`Python` · `SQLite` · `Tkinter` · `Java` · `IntelliJ Platform` · `PyCharm`

## D.U.R.O. Audio Pro

**Digital audio** · Local recording studio

[![Multitrack editing of Pródigo with waveforms, arrangements and the D.U.R.O. mixer.](docs/recursos/productos/duro-produccion.png)](docs/recursos/productos/duro-produccion.png)

[Production](docs/recursos/productos/duro-produccion.png) · [Vocal booth](docs/recursos/productos/duro-cabina.png)

I built a recording workspace to compare vocal takes phrase by phrase. It measures noise and identifies clipping before a performance is selected.

The React interface supports listening and selection. Python signal processing prepares the final mix for export.

`Python` · `NumPy` · `SciPy` · `SoundFile` · `React` · `TypeScript` · `Vite`
