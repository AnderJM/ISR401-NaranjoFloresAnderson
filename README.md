# Ingeniería de Requerimientos (ISR-401)

Repositorio personal de **Anderson Jeampiere Naranjo Flores**, estudiante de Ingeniería de Software de la Universidad Técnica Estatal de Quevedo.

**Docente:** PhD. Gleiston Cicerón Guerrero Ulloa  
**Nivel y paralelo:** Cuarto nivel, Software A

En este repositorio se publicarán las **tareas individuales de Ingeniería de Requerimientos**, incluidas las actividades formativas y evaluaciones. Cada actividad tendrá su propia carpeta con el informe en PDF, los archivos fuente y los recursos necesarios para compilarlo.

## Actividades

1. **[FORM-TL-01 — Identificación y clasificación de tipos de requisitos](./FRM-TL-01/)**  
   Actividad formativa sobre la plataforma de citas médicas del Policlínico Ribera del Quevedo. Incluye la clasificación y justificación de 20 enunciados, la reformulación de cinco requisitos y un contraste documental con el trabajo de un compañero.

2. **[TA-IND-01 — IEEE 29148 y tipos de requisitos de un sistema conocido](./TA-IND-01/)**  
   Trabajo individual sobre Instagram para Android. Incluye un resumen analítico de ISO/IEC/IEEE 29148:2018, un glosario de diez términos, 15 requisitos de cinco tipos, criterios de aceptación, una autoevaluación y tres capturas propias. Cinco requisitos de calidad se clasifican según ISO/IEC 25010:2023 e incluyen métricas y umbrales propuestos.

3. **[EV-PRAC-01 — Evaluación práctica de la Unidad I, caso FRÍOVAC](./EV-PRAC-01/)**  
   Digitalización de los apartados T1(a), T1(b) y T2(a) de la prueba escrita. El anexo incluye las dos fotografías de las hojas de respuesta. [Descargar el PDF](./EV-PRAC-01/main.pdf?raw=true).

4. **[EV-PRAC-02 — Evaluación parcial de las unidades I y II](./EV-PRAC-02/)**  
   Evaluación práctica sobre el sistema de recolección de leche de la Asociación de Ganaderos «El Progreso». Incluye la clasificación de requisitos, priorización mediante MoSCoW, votación ponderada y resolución de conflictos. Se adjuntan las tres fotografías de la prueba escrita y su transcripción en LaTeX. [Descargar el PDF](./EV-PRAC-02/main.pdf?raw=true).

5. **[TA-TAR-02 — Priorización de requisitos con MoSCoW, Kano y votación ponderada](./TA-TAR-02/)**  
   Dominio 20: tienda de abarrotes con fiado, proveedores y caja. Incluye un catálogo de 20 requisitos con priorización MoSCoW (Must = 43/79 puntos de esfuerzo, 54,43 %), los resultados de la encuesta Kano (cinco respuestas completas) y de la votación ponderada, y la comparación de prioridades mediante la correlación de Spearman (ρ ≈ −0,3363). La votación usa las tres votaciones válidas (P01, P07 y P08); los registros inválidos se conservan sin cambios y quedan excluidos del análisis. Incluye además el análisis comparativo, el alcance de la primera versión (17 requisitos incluidos y 3 aplazados; esfuerzo 68/79, 86,08 %) y las conclusiones. [Descargar el PDF](./TA-TAR-02/main.pdf?raw=true).

## Estructura del repositorio

```text
.
├── README.md
├── FRM-TL-01/
│   ├── main.tex
│   ├── referencias.bib
│   ├── main.pdf
│   ├── portada_sga.tex
│   └── portada_sga.pdf
├── TA-IND-01/
│   ├── README.md
│   ├── main.tex
│   ├── referencias.bib
│   ├── main.pdf
│   └── figuras/
│       ├── F01.png
│       ├── F02.png
│       └── F03.png
├── EV-PRAC-01/
│   ├── main.tex
│   ├── main.pdf
│   └── evidencias/
│       ├── hoja-01.jpg
│       └── hoja-02.jpg
├── EV-PRAC-02/
│   ├── README.md
│   ├── main.tex
│   ├── main.pdf
│   └── evidencias/
│       ├── hoja-01.jpg
│       ├── hoja-02.jpg
│       └── hoja-03.jpg
└── TA-TAR-02/
    ├── README.md
    ├── INSTRUMENTOS.md
    ├── main.tex
    ├── main.pdf
    ├── referencias.bib
    ├── scripts/
    │   └── calcular.py
    ├── datos/
    │   ├── requisitos.csv, requisitos.tex
    │   ├── kano_original.csv, respuestas_kano.csv, caracteristicas_kano.csv
    │   ├── votaciones_originales.csv, control_votaciones.csv
    │   ├── votaciones_originales_16dic.csv, control_votaciones_16dic.csv
    │   ├── votaciones.csv
    │   ├── resultados_kano.csv, resultados_votacion.csv, resultados_votacion.tex
    │   ├── coeficiente_spearman.csv, coeficiente_spearman.tex
    │   ├── alcance_v1.csv, alcance_v1.tex
    │   └── registro_participantes.csv
    └── evidencias/
        └── MANIFIESTO.md
```

## Compilación

### FRM-TL-01 y TA-IND-01

Se requiere **XeLaTeX**, **BibTeX** y la fuente **Latin Modern Roman**. Cada informe carga su propia bibliografía. La formativa usa `IEEEtran.bst` y el trabajo individual usa `ieeetr.bst`.

Desde la raíz del repositorio, entra a la carpeta de la actividad correspondiente y ejecuta:

```bash
cd TA-IND-01
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Para compilar la formativa, usa `cd FRM-TL-01` desde la raíz. En ambos casos, el resultado es `main.pdf` dentro de la carpeta de la actividad.

### EV-PRAC-01

El archivo principal es `EV-PRAC-01/main.tex`. Requiere **XeLaTeX**, la fuente **Latin Modern Roman**, los paquetes `babel`, `geometry`, `graphicx` y `longtable`, y las fotografías `hoja-01.jpg` y `hoja-02.jpg` dentro de `EV-PRAC-01/evidencias/`.

Desde la raíz del repositorio, ejecuta:

```bash
cd EV-PRAC-01
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

El resultado es `EV-PRAC-01/main.pdf`, con una fotografía por página al final del documento.

### EV-PRAC-02

El archivo principal es `EV-PRAC-02/main.tex`. Requiere **pdfLaTeX** y una distribución TeX Live o MiKTeX con los paquetes `fontenc`, `inputenc`, `babel`, `geometry`, `array`, `tabularx`, `booktabs`, `amsmath`, `lmodern`, `fancyhdr` y `microtype`.

Desde la raíz del repositorio, ejecuta:

```bash
cd EV-PRAC-02
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

El resultado es `EV-PRAC-02/main.pdf`. Las tres fotografías de la evaluación se encuentran en la carpeta `evidencias/`.

Las instrucciones adicionales se encuentran en el [README de la evaluación](./EV-PRAC-02/README.md).

### TA-TAR-02

Los resultados se calculan con **Python 3.10+** (solo biblioteca estándar). El script lee los CSV de `datos/`, valida las respuestas y regenera los archivos de resultados sin modificar los originales:

```bash
cd TA-TAR-02
python scripts/calcular.py
```

La salida esperada es `Must: 43/79 = 54.43%`, `Spearman (n=20): -0.336309`, `Votaciones válidas: P01, P07, P08 | puntos totales: 300` y `Alcance v1: incluido 17 requisitos, esfuerzo 68/79 = 86,08 %, aplazado 3 requisitos, esfuerzo 11/79 = 13,92 %`.

El informe requiere **XeLaTeX**, la fuente **Latin Modern Roman** y los paquetes `fontspec`, `babel`, `geometry`, `longtable`, `array`, `booktabs`, `amsmath`, `caption` y `hyperref`. La bibliografía se genera con **BibTeX** a partir de `referencias.bib`, con el estilo `IEEEtran`:

```bash
cd TA-TAR-02
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Las limitaciones de los datos se describen en el [README de la tarea](./TA-TAR-02/README.md) y en el [manifiesto de evidencias](./TA-TAR-02/evidencias/MANIFIESTO.md).

## Entrega en el SGA

El informe y sus fuentes se publican en este repositorio. Para cada actividad, al SGA se sube únicamente la **portada informativa de una página**, con la URL completa del repositorio en una sola línea.

## Evidencias y herramientas de apoyo

Las capturas de Instagram documentan las pantallas observadas. Los umbrales de calidad son propuestas de aceptación y las pruebas se registran cuando se ejecutan. El contraste de la formativa se basa en un fragmento del trabajo de un compañero.

Las fotografías de las evaluaciones prácticas se conservan en las carpetas de evidencias correspondientes.

En TA-TAR-02, los participantes se identifican con códigos (P01–P08) y no se publican datos personales ni las exportaciones XLSX. Las respuestas originales se conservan; cualquier transformación se guarda en archivos derivados.

En los informes se declara el uso de ChatGPT como herramienta de apoyo; en TA-TAR-02 también se declara el uso de Claude Code. El alcance de su utilización se documenta en cada actividad.
