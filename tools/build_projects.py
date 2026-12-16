"""Build one page per project (projects/<repo>/index.html) from the content below.

Every page follows the same outline: question, data and method, results with a
"how well it works" table, limitations and how to reproduce it. Texts are in
English and Spanish; the language toggle is in assets/lang.js.

Usage:  python tools/build_projects.py
"""

from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
GH = "https://github.com/albertolozada"
RAW = "https://raw.githubusercontent.com/albertolozada"


def t(en: str, es: str) -> tuple[str, str]:
    return (en, es)


PROJECTS = [
    {
        "repo": "carbon-geo-mcp",
        "eyebrow": t("AI agents with real GIS tools", "Agentes de IA con herramientas SIG reales"),
        "title": t("GIS checks for carbon audits, run by an AI assistant through MCP",
                   "Controles SIG de auditoría de carbono ejecutados por un asistente de IA mediante MCP"),
        "lead": t("An MCP server that lets an AI assistant run the spatial checks a carbon project auditor runs, on real files, and say which CRS it used and what was missing.",
                  "Un servidor MCP que permite a un asistente de IA ejecutar sobre archivos reales los controles espaciales que hace un auditor de proyectos de carbono, indicando qué CRS usó y qué faltaba."),
        "badge": ("done", t("v0.2 available", "v0.2 disponible")),
        "tags": ["Python", "MCP", "GeoPandas", "STAC"],
        "colab": "notebooks/01_analysis.ipynb",
        "figures": [("outputs/maps/demo.gif", t("An MCP client calls six tools on the synthetic sample. Every line comes from the structured result the server returns.",
                                                 "Un cliente MCP llama a seis herramientas sobre los datos sintéticos. Cada línea sale del resultado estructurado que devuelve el servidor."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("Can an AI assistant be trusted with the routine spatial checks of a REDD+, ARR or IFM validation or verification if it is given proper tools and the same rules an auditor follows?",
                        "¿Se puede confiar a un asistente de IA los controles espaciales rutinarios de una validación o verificación REDD+, ARR o IFM si se le dan herramientas adecuadas y las mismas reglas que sigue un auditor?")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Ten tools: CRS plan, layer information, area by stratum, declared vs. calculated area, overlaps, plots in strata, forest loss by year, data completeness, imagery availability (STAC) and check maps.",
                      "Diez herramientas: plan de CRS, información de capas, área por estrato, área declarada frente a calculada, solapamientos, parcelas en estratos, pérdida de bosque por año, completitud de datos, disponibilidad de imágenes (STAC) y mapas de comprobación."),
                    t("CRS first: areas in a local Lambert Azimuthal Equal Area projection, distances in the local UTM zone, nothing measured in degrees, and every result names the CRS used.",
                      "Primero el CRS: áreas en una proyección acimutal de Lambert de igual área centrada en los datos, distancias en la zona UTM local, nada medido en grados, y cada resultado indica el CRS usado."),
                    t("Polygons are dissolved before measuring so ground is never counted twice; missing, invalid and repaired geometries are always reported.",
                      "Los polígonos se disuelven antes de medir para no contar dos veces la misma superficie; las geometrías ausentes, inválidas y reparadas se informan siempre."),
                    t("Read-only and local: only the imagery search uses the network, and it sends nothing but the bounding box and the dates.",
                      "Solo lectura y local: solo la búsqueda de imágenes usa la red, y únicamente envía el recuadro del área y las fechas."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("p", t("On a fictional 8,000 ha project in the Paraguayan Chaco with problems planted on purpose:",
                        "Sobre un proyecto ficticio de 8.000 ha en el Chaco paraguayo con problemas sembrados a propósito:")),
                ("ul", [
                    t("The open forest stratum measures 2,851 ha against 2,800 ha declared (+1.8 %, outside a 1 % tolerance), and overlaps the dense forest by 50 ha.",
                      "El estrato de bosque abierto mide 2.851 ha frente a 2.800 ha declaradas (+1,8 %, fuera de una tolerancia del 1 %) y se solapa 50 ha con el bosque denso."),
                    t("150 ha of the project (1.9 %) fall inside the fictional reserve; forest loss 2015-2024 is 289 ha (3.6 %) with full raster coverage.",
                      "150 ha del proyecto (1,9 %) caen dentro de la reserva ficticia; la pérdida de bosque 2015-2024 es de 289 ha (3,6 %) con cobertura completa del ráster."),
                    t("The CRS plan predicts the 0.05 % UTM area distortion that explains why strata drawn as 8,000 ha in UTM measure 8,004 ha in an equal-area projection.",
                      "El plan de CRS anticipa la distorsión de área UTM de 0,05 % que explica por qué unos estratos dibujados con 8.000 ha en UTM miden 8.004 ha en una proyección de igual área."),
                ]),
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("table", [t("Check", "Control"), t("Expected", "Esperado"), t("Result", "Resultado")], [
                    [t("Strata overlap, declared area, overlap with the protected area", "Solape de estratos, área declarada, solape con el área protegida"), t("3 planted problems", "3 problemas sembrados"), t("3 found, no false alarms", "3 encontrados, sin falsas alarmas")],
                    [t("Plots outside, in the wrong stratum, near the boundary, duplicated", "Parcelas fuera, en estrato equivocado, cerca del borde, duplicadas"), t("5 planted problems", "5 problemas sembrados"), t("5 found, no false alarms", "5 encontrados, sin falsas alarmas")],
                    [t("Tests with known answers", "Tests con respuesta conocida"), t("23 tests", "23 tests"), t("22 passed, 1 skipped (network test)", "22 superados, 1 omitido (test de red)")],
                ]),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("Cloud cover comes from the catalog, scene by scene: a scene reported as 10 % cloudy can be fully cloudy over the project.",
                      "La nubosidad viene del catálogo, escena por escena: una escena con 10 % de nubes puede estar cubierta por completo sobre el proyecto."),
                    t("A layer labelled with the wrong projected CRS is not flagged; the CRS plan returns its WGS84 bounds so its location can be checked.",
                      "Una capa etiquetada con un CRS proyectado equivocado no se marca; el plan de CRS devuelve sus límites en WGS84 para comprobar su ubicación."),
                    t("Summaries and check maps reach the AI model that is connected: confidentiality obligations apply before using it on client data.",
                      "Los resúmenes y los mapas llegan al modelo de IA conectado: hay que revisar las obligaciones de confidencialidad antes de usarlo con datos de clientes."),
                    t("The tools cover routine checks and do not replace the auditor's judgement.",
                      "Las herramientas cubren controles rutinarios y no sustituyen el criterio del auditor."),
                ]),
            ]),
        ],
    },
    {
        "repo": "deforestation-hotspots-colombia",
        "eyebrow": t("Forest monitoring from space", "Monitoreo forestal desde el espacio"),
        "title": t("Where deforestation clusters in Colombia, and what it means for VM0048 risk maps",
                   "Dónde se agrupa la deforestación en Colombia y qué implica para los mapas de riesgo de VM0048"),
        "lead": t("Tree cover loss is strongly clustered, and the clusters of one period help predict where the next period's loss goes: adding them to a VT0007-style benchmark risk map roughly halves the allocation error in the Amazon deforestation arc.",
                  "La pérdida de cobertura arbórea está muy agrupada, y los focos de un periodo ayudan a predecir dónde irá la pérdida del siguiente: añadirlos a un mapa de riesgo de referencia al estilo VT0007 reduce casi a la mitad el error de asignación en el arco de deforestación amazónico."),
        "badge": ("done", t("Available", "Disponible")),
        "tags": ["PySAL", "gis-mcp", "VM0048", "Hansen GFC"],
        "colab": "notebooks/01_analysis.ipynb",
        "figures": [
            ("outputs/maps/timelapse_2001_2025.gif", t("Tree cover loss year by year, 2001-2025, in Chocó and the Amazon deforestation arc. Background: Landsat-derived tree cover of 2000.",
                                                       "Pérdida de cobertura arbórea año a año, 2001-2025, en el Chocó y el arco amazónico. Fondo: cobertura arbórea de 2000 derivada de Landsat.")),
        ],
        "sections": [
            (t("Question", "Pregunta"), [
                ("ul", [
                    t("Is tree cover loss spatially clustered in the Amazon deforestation arc (Meta, Guaviare, Caquetá, Putumayo) and in Chocó, and how have the clusters moved between 2001 and 2025?",
                      "¿Está agrupada espacialmente la pérdida de cobertura arbórea en el arco amazónico (Meta, Guaviare, Caquetá, Putumayo) y en el Chocó, y cómo se han desplazado los focos entre 2001 y 2025?"),
                    t("Can an AI agent run the analysis with real GIS tools (gis-mcp) and get the same numbers as a script?",
                      "¿Puede un agente de IA hacer el análisis con herramientas SIG reales (gis-mcp) y obtener las mismas cifras que un script?"),
                    t("Do past hot spots improve the benchmark deforestation risk map of VCS tool VT0007, used with VM0048?",
                      "¿Mejoran los focos pasados el mapa de riesgo de referencia de la herramienta VT0007 de VCS, que usa VM0048?"),
                ]),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Hansen Global Forest Change v1.13 (tree cover 2000 of at least 30 %, loss year), aggregated to 90 m for three periods: 2001-2008, 2009-2016 and 2017-2025.",
                      "Hansen Global Forest Change v1.13 (cobertura arbórea de 2000 de al menos 30 %, año de pérdida), agregado a 90 m en tres periodos: 2001-2008, 2009-2016 y 2017-2025."),
                    t("5 km hexagons in a Lambert Azimuthal Equal Area projection centred on Colombia; pixel areas are geodesic. The README explains why not UTM or the national Origen-Nacional projection.",
                      "Hexágonos de 5 km en una proyección acimutal de Lambert de igual área centrada en Colombia; áreas de píxel geodésicas. El README explica por qué no UTM ni la proyección oficial Origen-Nacional."),
                    t("Moran's I, local Moran and Getis-Ord run by gis-mcp through an MCP client, then confirmed with esda using Gi*, 9,999 permutations and a False Discovery Rate correction.",
                      "Moran's I, Moran local y Getis-Ord ejecutados por gis-mcp mediante un cliente MCP y confirmados con esda usando Gi*, 9.999 permutaciones y corrección por tasa de falsos descubrimientos."),
                    t("A simplified VT0007-style benchmark from the distance to the forest edge, fitted on one period and scored on the next with the median absolute error (MedAE).",
                      "Un mapa de referencia simplificado al estilo VT0007 a partir de la distancia al borde del bosque, ajustado en un periodo y evaluado en el siguiente con el error absoluto mediano (MedAE)."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("ul", [
                    t("Global Moran's I stays around 0.80 in the Amazon arc in all three periods; in 2017-2025, 60 % of the loss happened in 12 % of the area.",
                      "El Moran's I global se mantiene en torno a 0,80 en el arco amazónico en los tres periodos; en 2017-2025, el 60 % de la pérdida ocurrió en el 12 % del área."),
                    t("Chocó is less clustered (0.60 to 0.66), but its hot spots, in the north of the department, held 48 % of the 2017-2025 loss in 5 % of the area.",
                      "El Chocó está menos agrupado (0,60 a 0,66), pero sus focos, en el norte del departamento, concentraron el 48 % de la pérdida de 2017-2025 en el 5 % del área."),
                ]),
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("table", [t("Check", "Control"), t("Reference", "Referencia"), t("Result", "Resultado")], [
                    [t("Global Moran's I, gis-mcp vs. esda", "Moran's I global, gis-mcp frente a esda"), t("6 runs", "6 ejecuciones"), t("Same value to four decimals", "Mismo valor con cuatro decimales")],
                    [t("Getis-Ord from gis-mcp", "Getis-Ord de gis-mcp"), t("Gi* with multiple-testing correction", "Gi* con corrección por pruebas múltiples"), t("Not available in the tool: the maps use esda", "No disponible en la herramienta: los mapas usan esda")],
                    [t("Hot spot alternative vs. benchmark (MedAE)", "Alternativa con focos frente a la referencia (MedAE)"), t("Must win both tests", "Debe ganar ambas pruebas"), t("4 of 4: -50 % and -46 % in the Amazon arc, -25 % and -23 % in Chocó", "4 de 4: -50 % y -46 % en el arco amazónico, -25 % y -23 % en el Chocó")],
                    [t("Timelapse cache vs. hexagon totals", "Caché del timelapse frente a totales de hexágonos"), t("Forest 2000 and loss per period", "Bosque 2000 y pérdida por periodo"), t("Within 0.3 % to 2.3 %", "Entre 0,3 % y 2,3 %")],
                ]),
                ("fig", "outputs/maps/vt0007_comparison.png", t("VT0007-style benchmark vs. the alternative split by past hot spots.", "Referencia al estilo VT0007 frente a la alternativa dividida por focos pasados.")),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("Tree cover loss is not deforestation: it includes natural disturbance, fire and plantation harvest. Official data for Colombia come from IDEAM (SMByC).",
                      "La pérdida de cobertura arbórea no es deforestación: incluye perturbaciones naturales, fuego y cosecha de plantaciones. Los datos oficiales de Colombia son los del IDEAM (SMByC)."),
                    t("This is not the official VT0007: 90 m cells, departments as administrative divisions and quantities scaled to the observed loss. Risk maps for VM0048 projects are produced by Verra's designated providers with the official tool.",
                      "No es la VT0007 oficial: celdas de 90 m, departamentos como divisiones administrativas y cantidades escaladas a la pérdida observada. Los mapas de riesgo de proyectos VM0048 los elaboran los proveedores designados por Verra con la herramienta oficial."),
                    t("Results depend on the 5 km hexagon size (modifiable areal unit problem).",
                      "Los resultados dependen del tamaño de hexágono de 5 km (problema de la unidad de área modificable)."),
                ]),
            ]),
        ],
    },
    {
        "repo": "ndvi-sentinel2-redd",
        "eyebrow": t("Forest monitoring from space", "Monitoreo forestal desde el espacio"),
        "title": t("NDVI and land cover change in Tinigua National Natural Park",
                   "Cambio de NDVI y de cobertura en el Parque Nacional Natural Tinigua"),
        "lead": t("Dry-season Sentinel-2 NDVI from 2019 to 2025 inside a protected area of the Colombian Amazon, crossed with ESA WorldCover and checked against Hansen Global Forest Change, read in place from public COGs.",
                  "NDVI de Sentinel-2 en estación seca de 2019 a 2025 dentro de un área protegida de la Amazonía colombiana, cruzado con ESA WorldCover y contrastado con Hansen Global Forest Change, leído directamente desde COG públicos."),
        "badge": ("done", t("Available", "Disponible")),
        "tags": ["Sentinel-2", "STAC", "NDVI", "terrio"],
        "colab": "notebooks/01_analysis.ipynb",
        "figures": [("outputs/maps/ndvi_seasons.gif", t("Normalised dry-season NDVI, one frame per season, 2019 to 2025.", "NDVI normalizado de estación seca, un fotograma por estación, de 2019 a 2025."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("How much did vegetation drop inside Tinigua National Natural Park between the dry seasons of 2019 and 2025, on which land cover, and how did it evolve year by year?",
                        "¿Cuánto bajó la vegetación dentro del Parque Nacional Natural Tinigua entre las estaciones secas de 2019 y 2025, sobre qué coberturas y cómo evolucionó año a año?")),
                ("p", t("Tinigua is a national park (IUCN category II, WDPCA site 19995) and one of the Colombian parks most affected by deforestation in recent years. It is not a carbon project.",
                        "Tinigua es un parque nacional (categoría II de la UICN, sitio 19995 de la WDPCA) y uno de los parques colombianos más afectados por la deforestación en los últimos años. No es un proyecto de carbono.")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Official RUNAP boundary, reprojected to UTM zone 18N for every measurement.",
                      "Límite oficial del RUNAP, reproyectado a la zona UTM 18N para todas las mediciones."),
                    t("Sentinel-2 L2A scenes from December to March of every season, found with the STAC API and listed one by one with their IDs.",
                      "Escenas Sentinel-2 L2A de diciembre a marzo de cada estación, buscadas con la API STAC y listadas una a una con su ID."),
                    t("Bands read with terrio, a Rust library without GDAL, after checking it against GDAL on a real band.",
                      "Bandas leídas con terrio, una librería en Rust sin GDAL, tras compararla con GDAL sobre una banda real."),
                    t("Clouds masked with the Scene Classification Layer, median NDVI per season, normalised with stable reference forest, then compared with WorldCover 2021 and Hansen GFC.",
                      "Nubes enmascaradas con la capa de clasificación de escena, NDVI mediano por estación, normalizado con bosque de referencia estable y comparado con WorldCover 2021 y Hansen GFC."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("ul", [
                    t("Boundary: 207,923 ha measured, 0.06 % more than the area recorded in RUNAP and the WDPCA. terrio and GDAL read 251,001 pixels identically.",
                      "Límite: 207.923 ha medidas, un 0,06 % más que el área registrada en el RUNAP y la WDPCA. terrio y GDAL leen 251.001 píxeles de forma idéntica."),
                    t("Potential vegetation loss between the dry seasons of 2019 and 2025: 7,629 ha, 3.7 % of the park.",
                      "Pérdida potencial de vegetación entre las estaciones secas de 2019 y 2025: 7.629 ha, el 3,7 % del parque."),
                    t("The area with NDVI below 0.5 peaked at 18,403 ha in 2022, an unusually dry or burnt season on land that was already open.",
                      "El área con NDVI por debajo de 0,5 llegó a 18.403 ha en 2022, una estación especialmente seca o quemada sobre terreno que ya estaba abierto."),
                ]),
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("table", [t("Detection", "Detección"), t("Confirmed by Hansen GFC", "Confirmada por Hansen GFC"), t("Hansen GFC loss detected", "Pérdida de Hansen GFC detectada")], [
                    [t("2019 vs 2025, 40 m", "2019 frente a 2025, 40 m"), t("81 % (89 % with one pixel of tolerance)", "81 % (89 % con un píxel de tolerancia)"), t("20 % (41 %)", "20 % (41 %)")],
                    [t("Drop persisting two seasons, 100 m", "Caída que persiste dos estaciones, 100 m"), t("82 % (93 %)", "82 % (93 %)"), t("22 % (52 %)", "22 % (52 %)")],
                ]),
                ("p", t("What dry-season NDVI flags is mostly real loss, but it misses much of the loss Hansen records, because cleared land turns green before the next dry season. In an audit it is a screening of where to look.",
                        "Lo que marca el NDVI de estación seca es sobre todo pérdida real, pero se le escapa buena parte de la que registra Hansen, porque el terreno desmontado reverdece antes de la siguiente estación seca. En una auditoría sirve para decidir dónde mirar.")),
                ("note", t("Data quality: between 66 % and 77 % of the observations inside the park are clear each season, with a median of 7 to 10 clear dates per pixel. The 720 scenes used are listed in the repository.",
                           "Calidad de datos: entre el 66 % y el 77 % de las observaciones dentro del parque son despejadas en cada estación, con una mediana de 7 a 10 fechas despejadas por píxel. Las 720 escenas usadas están listadas en el repositorio.")),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("NDVI loss is not deforestation: it also responds to phenology, drought, fire and residual clouds.",
                      "La pérdida de NDVI no es deforestación: también responde a la fenología, la sequía, el fuego y nubes residuales."),
                    t("The normalisation assumes the reference forest did not change; degradation inside it would be partly removed.",
                      "La normalización supone que el bosque de referencia no cambió; una degradación dentro de él quedaría en parte eliminada."),
                    t("WorldCover is a single date (2021), between the two seasons compared.",
                      "WorldCover es de una sola fecha (2021), entre las dos estaciones comparadas."),
                ]),
            ]),
        ],
    },
    {
        "repo": "geoqa-precheck",
        "eyebrow": t("Audit-grade spatial checks", "Controles espaciales de auditoría"),
        "title": t("Read-only pre-checks of the files delivered for a carbon project",
                   "Controles previos, de solo lectura, de los archivos entregados en un proyecto de carbono"),
        "lead": t("Reproducible pre-checks of GIS layers, Excel workbooks and PDF reports: it flags what deserves a closer look and refuses to compare what is not comparable. A spatial QA agent cross-checks the layers, applies only unambiguous fixes on copies and writes a PDF report.",
                  "Controles previos reproducibles de capas SIG, libros Excel e informes PDF: señala qué merece una revisión más detallada y se niega a comparar lo que no es comparable. Un agente de QA espacial cruza las capas, aplica en copias solo las correcciones inequívocas y genera un informe PDF."),
        "badge": ("done", t("Available", "Disponible")),
        "tags": ["Python", "QA/QC", "Excel", "PDF"],
        "colab": None,
        "figures": [("demo/demo.gif", t("GeoQA Precheck run on a synthetic project: command, console summary and diagnostics (the tool writes its reports in Spanish).",
                                        "GeoQA Precheck ejecutado sobre un proyecto sintético: comando, resumen de consola y diagnósticos (la herramienta escribe sus informes en español).")),
                    ("demo/informe_qa_preview.png", t("First two pages of the spatial QA report on the same project: findings coloured by severity, numbered location map and the key that separates automatic data [A], generic text [G] and what the reviewer completes [M].",
                                                      "Primeras dos páginas del informe de QA espacial sobre el mismo proyecto: hallazgos coloreados por gravedad, mapa de ubicación numerado y la clave que separa dato automático [A], texto genérico [G] y lo que completa el revisor [M]."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("Before reading a project document in detail, can the delivered files themselves show where to look: a layer in the wrong CRS, overlapping strata, duplicated plots, a declared area that does not match the map, a formula clipped to zero, a reported reduction that does not match the annex?",
                        "Antes de leer en detalle un documento de proyecto, ¿pueden los propios archivos entregados indicar dónde mirar: una capa en un CRS equivocado, estratos solapados, parcelas duplicadas, un área declarada que no cuadra con el mapa, una fórmula recortada a cero, una reducción reportada que no coincide con el anexo?")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Always: inventory of files, CRS, null, empty, invalid and duplicated geometries, polygon areas and table structure.",
                      "Siempre: inventario de archivos, CRS, geometrías nulas, vacías, inválidas y duplicadas, áreas de polígonos y estructura de tablas."),
                    t("Optional, from a manifest with declared values, tolerances and their source: overlaps, declared vs. calculated areas, Excel formulas, class areas against cells, parameters, monitoring periods, soil organic carbon, workbook comparisons and reported reductions read from PDF.",
                      "Opcionales, a partir de un manifiesto con valores declarados, tolerancias y su fuente: solapamientos, áreas declaradas frente a calculadas, fórmulas de Excel, áreas por clase frente a celdas, parámetros, periodos de monitoreo, carbono orgánico del suelo, comparación de libros y reducciones reportadas leídas del PDF."),
                    t("Inputs are never modified; results go to a new folder as report.json, report.md and issues.csv, with statistics only, no rows or coordinates.",
                      "Las entradas nunca se modifican; los resultados van a una carpeta nueva como report.json, report.md e issues.csv, solo con estadísticas, sin filas ni coordenadas."),
                    t("Spatial QA agent: checks between layers (boundary, strata, plots, exclusion layers), each with the same interface and vectorized over the whole layer. An agent layer reads every finding: swapped coordinates and make_valid repairs that keep type and area are fixed on a copy; overlaps, plots outside or on the boundary and stratum mismatches go to a human review queue with the reason.",
                      "Agente de QA espacial: comprobaciones entre capas (límite, estratos, parcelas, capas de exclusión), todas con la misma interfaz y vectorizadas sobre la capa entera. Una capa de agente lee cada hallazgo: las coordenadas intercambiadas y las reparaciones con make_valid que conservan tipo y área se corrigen en una copia; solapes, parcelas fuera o sobre el límite y estratos que no coinciden van a una cola de revisión humana con su motivo."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("p", t("On the synthetic project of carbon-geo-mcp, which has eight problems planted on purpose:",
                        "Sobre el proyecto sintético de carbon-geo-mcp, que tiene ocho problemas sembrados a propósito:")),
                ("table", [t("Planted problem", "Problema sembrado"), t("precheck.py", "precheck.py"), t("spatial_qa.py", "spatial_qa.py")], [
                    [t("Two strata overlap by 50 ha", "Dos estratos se solapan 50 ha"), t("Found", "Encontrado"), t("Found, 50.03 ha, to review", "Encontrado, 50,03 ha, a revisión")],
                    [t("Two plots share the same coordinates", "Dos parcelas comparten coordenadas"), t("Found", "Encontrado"), t("Found, to review", "Encontrado, a revisión")],
                    [t("Two plots outside the strata (300 m and 800 m)", "Dos parcelas fuera de los estratos (300 m y 800 m)"), t("Out of scope", "Fuera de alcance"), t("Both found, to review", "Ambas encontradas, a revisión")],
                    [t("A plot in a stratum other than the declared one", "Una parcela en un estrato distinto del declarado"), t("Out of scope", "Fuera de alcance"), t("Found, to review", "Encontrada, a revisión")],
                    [t("A plot 20 m from the boundary", "Una parcela a 20 m del límite"), t("Out of scope", "Fuera de alcance"), t("Noted, 20.0 m", "Anotada, 20,0 m")],
                    [t("150 ha inside a protected area", "150 ha dentro de un área protegida"), t("Out of scope", "Fuera de alcance"), t("Found, 150.08 ha, to review", "Encontrado, 150,08 ha, a revisión")],
                    [t("Declared area vs. map", "Área declarada frente al mapa"), t("Blocked on purpose until the overlap is resolved", "Bloqueada a propósito hasta resolver el solape"), t("Not compared", "No comparada")],
                    [t("Automated tests", "Tests automáticos"), t("61 tests, all passing, including deliberately broken data", "61 tests, todos superados, con datos rotos a propósito"), t("", "")],
                ]),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("An area comparison only makes sense when both sides describe the same thing: clipping, exclusions, years, classes, datum and units.",
                      "Una comparación de áreas solo tiene sentido si ambos lados describen lo mismo: recortes, exclusiones, años, clases, datum y unidades."),
                    t("A warning is a technical signal, not an audit finding or a statement of conformity with any standard.",
                      "Una advertencia es una señal técnica, no un hallazgo de auditoría ni una declaración de conformidad con ningún estándar."),
                    t("Excel formulas are not recalculated: cached values are read.",
                      "Las fórmulas de Excel no se recalculan: se leen los valores guardados."),
                    t("A plot outside the area can be right if the boundary is wrong, so the agent never moves a point except to undo a longitude and latitude swap.",
                      "Una parcela fuera del área puede estar bien si el límite está mal, por eso el agente nunca mueve un punto salvo para deshacer un intercambio de longitud y latitud."),
                ]),
            ]),
        ],
    },
    {
        "repo": "geoqa-qgis",
        "eyebrow": t("Audit-grade spatial checks", "Controles espaciales de auditoría"),
        "title": t("A QGIS plugin to check a map delivery the way an auditor reads it",
                   "Un complemento de QGIS para revisar una entrega cartográfica como lo haría un auditor"),
        "lead": t("Inventory of the delivered layers, declared vs. mapped areas with a map of gaps, overlaps and areas outside the boundary, raster areas by zone and a land cover transition matrix, inside QGIS 3.44 and 4.x.",
                  "Inventario de las capas entregadas, áreas declaradas frente a mapeadas con mapa de huecos, solapes y áreas fuera del límite, superficies ráster por zona y matriz de transiciones de cobertura, dentro de QGIS 3.44 y 4.x."),
        "badge": ("done", t("Available", "Disponible")),
        "tags": ["PyQGIS", "QGIS plugin", "QA/QC", "Raster"],
        "colab": None,
        "figures": [("docs/demo.gif", t("GeoQA run on the synthetic sample: inputs, gaps, overlaps and areas outside the boundary, declared vs. mapped areas and the transition panel (the plugin interface is in Spanish).",
                                        "GeoQA ejecutado sobre la muestra sintética: insumos, huecos, solapes y áreas fuera del límite, áreas declaradas frente a mapeadas y el panel de transiciones (la interfaz del complemento está en español)."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("When a forestry or carbon project hands over its layers, three questions come before any analysis. What is in the delivery, and is every layer in a usable CRS and on the same grid? Do the strata cover the project boundary without gaps, overlaps or pieces outside it, and do their areas match the declared ones? Between two land cover maps, how many hectares moved from each class to each other class, stratum by stratum?",
                        "Cuando un proyecto forestal o de carbono entrega sus capas, hay tres preguntas antes de cualquier análisis. ¿Qué hay en la entrega y está cada capa en un CRS utilizable y en la misma cuadrícula? ¿Cubren los estratos el límite del proyecto sin huecos, solapes ni partes fuera de él, y cuadran sus áreas con las declaradas? Entre dos mapas de cobertura, ¿cuántas hectáreas pasaron de cada clase a cada otra clase, estrato por estrato?")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Inventory: walks the delivery folder and lists CRS, extent, features, pixel type, NoData and transform of every layer, and compares each raster grid with the first georeferenced raster.",
                      "Inventario: recorre la carpeta entregada y lista CRS, extensión, entidades, tipo de píxel, NoData y transformación de cada capa, y compara la cuadrícula de cada ráster con el primer ráster georreferenciado."),
                    t("Area reconciliation: planar areas in a projected CRS in metres, by stratum or year, inside and outside the boundary, against a CSV of declared areas, with gaps, overlaps and areas outside saved as a GeoPackage.",
                      "Conciliación de superficies: áreas planas en un CRS proyectado en metros, por estrato o año, dentro y fuera del límite, frente a un CSV de áreas declaradas, con huecos, solapes y áreas fuera guardados en un GeoPackage."),
                    t("Raster areas by zone and transition matrix on the original grid (pixel centre rule), with a panel that highlights the selected transition on the map.",
                      "Superficies ráster por zona y matriz de transiciones sobre la cuadrícula original (regla del centro del píxel), con un panel que resalta en el mapa la transición seleccionada."),
                    t("Inputs are never modified; every run writes a manifest with the inputs, CRS, method and QGIS and GDAL versions.",
                      "Los insumos nunca se modifican; cada ejecución deja un manifiesto con los insumos, el CRS, el método y las versiones de QGIS y GDAL."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("p", t("On a synthetic 200 ha project with problems planted at exact areas:",
                        "Sobre un proyecto sintético de 200 ha con problemas sembrados con áreas exactas:")),
                ("table", [t("Planted problem", "Problema sembrado"), t("Planted", "Sembrado"), t("Reported", "Reportado")], [
                    [t("Gap with no stratum", "Hueco sin estrato"), t("10 ha", "10 ha"), t("10.00 ha", "10,00 ha")],
                    [t("Strata overlap", "Solape entre estratos"), t("10 ha", "10 ha"), t("10.00 ha", "10,00 ha")],
                    [t("Stratum drawn outside the boundary", "Estrato dibujado fuera del límite"), t("3 ha", "3 ha"), t("3.00 ha", "3,00 ha")],
                    [t("Declared area above the mapped one", "Área declarada mayor que la mapeada"), t("-2.5 ha", "-2,5 ha"), t("-2.50 ha, to review", "-2,50 ha, a revisar")],
                    [t("Raster on a different grid; shapefile without CRS", "Ráster en otra cuadrícula; shapefile sin CRS"), t("2 files", "2 archivos"), t("Both flagged", "Ambos señalados")],
                    [t("Forest to pasture in one stratum", "Bosque a pasto en un estrato"), t("9 ha", "9 ha"), t("9.00 ha", "9,00 ha")],
                    [t("Automated tests on QGIS 3.44 and 4.2", "Tests automáticos en QGIS 3.44 y 4.2"), t("10", "10"), t("All passing", "Todos superados")],
                ]),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("Areas are planar: the plugin refuses geographic CRS but does not judge whether a projected CRS suits the area.",
                      "Las áreas son planas: el complemento rechaza CRS geográficos pero no juzga si un CRS proyectado es adecuado para el área."),
                    t("Invalid geometries stop the run and are reported, not repaired, because an automatic fix can change the audited area.",
                      "Las geometrías inválidas detienen la ejecución y se reportan, no se reparan, porque una corrección automática puede cambiar el área auditada."),
                    t("Raster zones are measured independently, so overlapping zones count their shared pixels twice; class codes are shown as stored.",
                      "Las zonas ráster se miden de forma independiente, así que las zonas solapadas cuentan dos veces sus píxeles comunes; los códigos de clase se muestran tal como están almacenados."),
                ]),
            ]),
        ],
    },
    {
        "repo": "change-map-accuracy",
        "eyebrow": t("Audit-grade spatial checks", "Controles espaciales de auditoría"),
        "title": t("How good is a change map, and how much change is really there?",
                   "¿Qué tan bueno es un mapa de cambio y cuánto cambio hay en realidad?"),
        "lead": t("Design-based area and accuracy estimation (Olofsson et al. 2014, Stehman 2014), checked against the published examples and applied to the European Forest Disturbance Atlas in Slovenia with an open reference sample: the map counts 1,590 km² disturbed in 1985-2023, the sample estimates 1,052 ± 208 km².",
                  "Estimación de área y exactitud basada en el diseño muestral (Olofsson et al. 2014, Stehman 2014), comprobada con los ejemplos publicados y aplicada al European Forest Disturbance Atlas en Eslovenia con una muestra de referencia abierta: el mapa cuenta 1.590 km² perturbados en 1985-2023 y la muestra estima 1.052 ± 208 km²."),
        "badge": ("done", t("Available", "Disponible")),
        "tags": ["Python", "Accuracy assessment", "Stratified sampling", "EFDA"],
        "colab": None,
        "figures": [("docs/demo.gif", t("The map, the 978 interpreted sites, the error matrix and the disturbed area: map against sample-based estimate.",
                                        "El mapa, los 978 puntos interpretados, la matriz de error y el área perturbada: mapa frente a estimación a partir de la muestra."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("Counting the pixels of a change map does not give the area of change: every map has omission and commission errors, and they rarely cancel out. Good practice is to estimate the area from a probability sample of reference observations, with a confidence interval and the user's, producer's and overall accuracy of the map.",
                        "Contar los píxeles de un mapa de cambio no da el área de cambio: todo mapa tiene errores de omisión y de comisión, y rara vez se compensan. La buena práctica es estimar el área a partir de una muestra probabilística de observaciones de referencia, con su intervalo de confianza y la exactitud de usuario, de productor y global del mapa.")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Map: European Forest Disturbance Atlas 2.1.1 (Viana-Soto and Senf 2025), 30 m, 1985-2023, CC BY 4.0.",
                      "Mapa: European Forest Disturbance Atlas 2.1.1 (Viana-Soto y Senf 2025), 30 m, 1985-2023, CC BY 4.0."),
                    t("Reference: European forest disturbance database (Senf et al. 2026), 1,000 sites per country interpreted on Landsat time series, stratified 500 / 500 by the same map, CC BY 4.0.",
                      "Referencia: base europea de perturbaciones forestales (Senf et al. 2026), 1.000 puntos por país interpretados sobre series Landsat, estratificados 500 / 500 con el mismo mapa, CC BY 4.0."),
                    t("Estimator: Stehman (2014), because 22 sites have a map class different from their stratum; the Olofsson estimator with the wrong strata would move the area by 213 km².",
                      "Estimador: Stehman (2014), porque 22 puntos tienen una clase de mapa distinta de su estrato; el estimador de Olofsson con los estratos equivocados movería el área 213 km²."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("p", t("In Slovenia the map is 51 % above the sample-based estimate of forest disturbed in 1985-2023, with a user's accuracy of 0.36 and a producer's accuracy of 0.57 for the disturbed class, and it is above the upper confidence limit in every decade.",
                        "En Eslovenia el mapa está un 51 % por encima de la estimación del bosque perturbado en 1985-2023 a partir de la muestra, con una exactitud de usuario de 0,36 y de productor de 0,57 para la clase perturbada, y supera el límite superior del intervalo de confianza en todas las décadas.")),
                ("fig", "outputs/figures/slovenia_area.png", t("Map area and sample-based estimates, total and by decade, with 95 % confidence intervals.",
                                                                "Área del mapa y estimaciones a partir de la muestra, total y por década, con intervalos de confianza del 95 %.")),
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("table", [t("Check", "Comprobación"), t("Result", "Resultado")], [
                    [t("Worked examples of Olofsson et al. (2014) and Stehman (2014) against the R package mapaccuracy", "Ejemplos de Olofsson et al. (2014) y Stehman (2014) frente al paquete de R mapaccuracy"), t("Same values to 6 decimals", "Mismos valores al sexto decimal")],
                    [t("Sample size for SE 0.01 in overall accuracy (paper: 641)", "Tamaño de muestra para un error estándar de 0,01 en la exactitud global (artículo: 641)"), t("641", "641")],
                    [t("2,000 simulated samples with known true area", "2.000 muestras simuladas con área real conocida"), t("95 % interval covers it 94.2 % of the time, bias 0.03 %", "El intervalo del 95 % lo cubre el 94,2 % de las veces, sesgo 0,03 %")],
                    [t("Stratum sizes against Table 1 of the database paper", "Tamaño de los estratos frente a la tabla 1 del artículo de la base"), t("13,380 km² of forest, identical", "13.380 km² de bosque, idéntico")],
                ]),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("The reference counts a loss of more than 50 % of the canopy; EFDA also maps partial disturbances, so part of the commission is a difference in definitions.",
                      "La referencia solo cuenta pérdidas de más del 50 % del dosel; EFDA también cartografía perturbaciones parciales, así que parte de la comisión es una diferencia de definiciones."),
                    t("22 sites fall outside the map's forest mask and were left out; part of the reference sites overlap the map's training data.",
                      "22 puntos caen fuera de la máscara de bosque del mapa y se excluyeron; parte de los puntos de referencia coincide con los datos de entrenamiento del mapa."),
                    t("The reference database is described in a preprint under review.",
                      "La base de referencia se describe en un preprint en revisión."),
                ]),
            ]),
        ],
    },
    {
        "repo": "organic-soils-colombia",
        "eyebrow": t("Carbon accounting", "Contabilidad de carbono"),
        "title": t("Organic soil emissions in Colombia: IPCC Tier 1 recalculation and an open-data pilot in Meta",
                   "Emisiones de suelos orgánicos en Colombia: recálculo IPCC Tier 1 y piloto con datos abiertos en el Meta"),
        "lead": t("The IPCC rates rebuilt here match those of the published global model, but open land cover data explain only about one third of the drainage emissions of Meta. The rest is an open question.",
                  "Las tasas IPCC reconstruidas coinciden con las del modelo global publicado, pero los datos abiertos de cobertura solo explican cerca de un tercio de las emisiones por drenaje del Meta. El resto queda como pregunta abierta."),
        "badge": ("progress", t("In progress", "En curso")),
        "tags": ["IPCC", "Peatlands", "WorldCover", "MODIS"],
        "colab": None,
        "figures": [("outputs/figures/department_emissions_2021_2024.png", t("Organic soil emissions by department, 2021-2024 annual mean, from the published reference.",
                                                                              "Emisiones de suelos orgánicos por departamento, media anual 2021-2024, según la referencia publicada."))],
        "sections": [
            (t("Question", "Pregunta"), [
                ("p", t("How much greenhouse gas do drained and burned organic soils emit in Colombia, where are those emissions, and can the published global model outputs be reproduced with the IPCC method and open data?",
                        "¿Cuánto gas de efecto invernadero emiten los suelos orgánicos drenados y quemados en Colombia, dónde están esas emisiones y se pueden reproducir los resultados del modelo global publicado con el método IPCC y datos abiertos?")),
            ]),
            (t("Data and method", "Datos y método"), [
                ("ul", [
                    t("Reference: Glen et al. (WRI), organic soil emissions 2001-2024, Zenodo v1.0.1 (tables and 1 km rasters).",
                      "Referencia: Glen et al. (WRI), emisiones de suelos orgánicos 2001-2024, Zenodo v1.0.1 (tablas y rásteres de 1 km)."),
                    t("One emission rate per drained land class from the Tier 1 factors of the 2013 IPCC Wetlands Supplement; eight documented decisions for classes without a direct factor.",
                      "Una tasa de emisión por clase drenada a partir de los factores Tier 1 del Suplemento de Humedales del IPCC 2013; ocho decisiones documentadas para las clases sin factor directo."),
                    t("In Meta: drained area by class from ESA WorldCover, a global oil palm map, OpenStreetMap and MODIS burned area, with a visual check of the palm layer on Sentinel-2.",
                      "En el Meta: superficie drenada por clase a partir de ESA WorldCover, un mapa mundial de palma aceitera, OpenStreetMap y área quemada de MODIS, con una revisión visual de la capa de palma sobre Sentinel-2."),
                ]),
            ]),
            (t("Results", "Resultados"), [
                ("ul", [
                    t("Published reference, 2021-2024: 0.93 Mt CO2e/yr from organic soils in Colombia; Meta alone accounts for 53 %, Vichada for 19 % and Casanare for 13 %.",
                      "Referencia publicada, 2021-2024: 0,93 Mt CO2e/año de los suelos orgánicos de Colombia; el Meta aporta el 53 %, Vichada el 19 % y Casanare el 13 %."),
                    t("Meta, drainage: WorldCover land use alone gives 115,952 Mg CO2e/yr (-76 %), adding the oil palm map 300,850 (-37 %), and correcting the palm area with the visual sample about 164,000 (-66 %).",
                      "Meta, drenaje: el uso del suelo de WorldCover solo da 115.952 Mg CO2e/año (-76 %), añadiendo el mapa de palma 300.850 (-37 %) y corrigiendo el área de palma con la muestra visual unos 164.000 (-66 %)."),
                    t("Draining all open land on organic soil is ruled out with public data: it would add more than ten times the national total.",
                      "Drenar toda la superficie abierta sobre suelo orgánico queda descartado con datos públicos: sumaría más de diez veces el total nacional."),
                ]),
                ("fig", "outputs/figures/meta_pilot_gap.png", t("Meta: published drainage emissions vs. the open-data reconstruction.", "Meta: emisiones por drenaje publicadas frente a la reconstrucción con datos abiertos.")),
                ("h3", t("How well it works", "Qué tan bien funciona")),
                ("table", [t("Check", "Control"), t("Reference", "Referencia"), t("Result", "Resultado")], [
                    [t("Rates per drained class", "Tasas por clase drenada"), t("Implicit rates of the reference", "Tasas implícitas de la referencia"), t("4 of 5 match to two decimals", "4 de 5 coinciden con dos decimales")],
                    [t("Oil palm layer, cells with at least 50 % palm", "Capa de palma, celdas con al menos 50 % de palma"), t("Visual check of 62 cells", "Revisión visual de 62 celdas"), t("35.5 % are plantations (24.7 to 47.9 %)", "El 35,5 % son plantaciones (24,7 a 47,9 %)")],
                    [t("Fire on drained land, Meta", "Fuego en superficie drenada, Meta"), t("14,784 Mg CO2e/yr", "14.784 Mg CO2e/año"), t("18,710 (+27 %)", "18.710 (+27 %)")],
                    [t("Unit tests of the IPCC rates", "Tests de las tasas IPCC"), t("14 tests", "14 tests"), t("14 passing", "14 superados")],
                ]),
                ("note", t("Open question: the national class totals do not leave enough acacia to close the Meta gap, so it has to combine plantations, palm missed by the visual sample, and cropland or settlement that WorldCover does not map.",
                           "Pregunta abierta: los totales nacionales por clase no dejan suficiente acacia para cerrar la brecha del Meta, así que debe combinar plantaciones, palma que la muestra visual no detecta y cultivos o asentamientos que WorldCover no cartografía.")),
            ]),
            (t("Limitations", "Limitaciones"), [
                ("ul", [
                    t("The public reference outputs are at 1 km, while the model runs at 30 m; drainage is inferred from land use, not observed.",
                      "Los resultados públicos de la referencia son de 1 km, mientras que el modelo trabaja a 30 m; el drenaje se infiere del uso del suelo, no se observa."),
                    t("Tier 1 factors are long-term means with wide intervals.",
                      "Los factores Tier 1 son promedios de largo plazo con intervalos amplios."),
                    t("The palm check is a single-interpreter visual sample on true-colour imagery.",
                      "La revisión de la palma es una muestra visual de un solo intérprete sobre imágenes en color verdadero."),
                ]),
            ]),
        ],
    },
]


def both(pair: tuple[str, str], tag: str = "span") -> str:
    en, es = (html.escape(x) for x in pair)
    return f'<{tag} class="en">{en}</{tag}><{tag} class="es">{es}</{tag}>'


def block(b, repo: str) -> str:
    kind = b[0]
    if kind == "p":
        return f"<p>{both(b[1])}</p>"
    if kind == "h3":
        return f"<h3>{both(b[1])}</h3>"
    if kind == "note":
        return f'<div class="note">{both(b[1])}</div>'
    if kind == "ul":
        return "<ul>" + "".join(f"<li>{both(i)}</li>" for i in b[1]) + "</ul>"
    if kind == "table":
        head = "".join(f"<th>{both(h)}</th>" for h in b[1])
        rows = "".join("<tr>" + "".join(f"<td>{both(c)}</td>" for c in r) + "</tr>" for r in b[2])
        return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{rows}</tbody></table></div>'
    if kind == "fig":
        return figure(repo, b[1], b[2])
    raise ValueError(kind)


def figure(repo: str, path: str, caption: tuple[str, str]) -> str:
    alt = html.escape(caption[0])
    return (f'<figure><img src="{RAW}/{repo}/main/{path}" alt="{alt}" loading="lazy">'
            f"<figcaption>{both(caption)}</figcaption></figure>")


def page(p: dict) -> str:
    repo = p["repo"]
    badge_cls, badge = p["badge"]
    tags = "".join(f'<span class="tag">{html.escape(x)}</span>' for x in p["tags"])
    colab = (f'<a class="btn ghost" href="https://colab.research.google.com/github/albertolozada/{repo}/blob/main/{p["colab"]}">'
             f'{both(t("Open in Colab", "Abrir en Colab"))}</a>') if p["colab"] else ""
    figs = "".join(figure(repo, path, cap) for path, cap in p["figures"])
    sections = "".join(
        f'<section><h2>{both(title)}</h2>{"".join(block(b, repo) for b in blocks)}</section>'
        for title, blocks in p["sections"]
    )
    reproduce = (f'<section><h2>{both(t("Reproduce it", "Reproducirlo"))}</h2><p>'
                 f'{both(t("Code, data sources, the full method and step-by-step instructions are in the repository README.", "El código, las fuentes de datos, el método completo y las instrucciones paso a paso están en el README del repositorio."))}'
                 f' <a href="{GH}/{repo}#readme">{GH}/{repo}</a></p></section>')
    title_en = html.escape(p["title"][0])
    desc = html.escape(p["lead"][0])
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_en} | Alberto Lozada Silva</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Source+Serif+4:opsz,wght@8..60,600;8..60,700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="../../assets/project.css">
</head>
<body>
<header class="top">
  <div class="wrap">
    <a class="brand" href="../../">Alberto Lozada Silva</a>
    <a class="back" href="../../#projects">{both(t("All projects", "Todos los proyectos"))}</a>
    <div class="lang" role="group" aria-label="Language">
      <button type="button" data-set-lang="en" aria-pressed="true">EN</button>
      <button type="button" data-set-lang="es" aria-pressed="false">ES</button>
    </div>
  </div>
</header>
<main class="wrap">
  <div class="hero">
    <p class="eyebrow">{both(p["eyebrow"])}</p>
    <h1>{both(p["title"])}</h1>
    <p class="repo">{repo}</p>
    <p class="lead">{both(p["lead"])}</p>
    <div class="meta"><span class="badge {badge_cls}">{both(badge)}</span>{tags}</div>
    <div class="cta">
      <a class="btn primary" href="{GH}/{repo}">{both(t("View the code on GitHub", "Ver el código en GitHub"))}</a>
      {colab}
    </div>
  </div>
  {figs}
  {sections}
  {reproduce}
</main>
<footer>
  <div class="wrap">
    <span>© 2026 Alberto Lozada Silva</span>
    <span><a href="https://github.com/albertolozada">GitHub</a> · <a href="https://www.linkedin.com/in/alberto-lozada-silva/">LinkedIn</a></span>
  </div>
</footer>
<script src="../../assets/lang.js"></script>
</body>
</html>
"""


def main() -> None:
    for p in PROJECTS:
        out = ROOT / "projects" / p["repo"] / "index.html"
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(page(p), encoding="utf-8")
        print(out.relative_to(ROOT))


if __name__ == "__main__":
    main()
