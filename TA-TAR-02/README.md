# TA-TAR-02 — Priorización de requisitos con MoSCoW, Kano y votación ponderada

Dominio 20: tienda de abarrotes con fiado, proveedores y caja. Los participantes se identifican con códigos (P01–P08); no se publican datos personales ni las exportaciones XLSX.

## Datos

| Archivo | Contenido |
|---|---|
| `datos/requisitos.csv`, `datos/requisitos.tex` | Catálogo de 20 requisitos con categoría MoSCoW y esfuerzo relativo (Must = 43/79, 54,43 %). |
| `datos/kano_original.csv`, `datos/respuestas_kano.csv`, `datos/caracteristicas_kano.csv` | Respuestas Kano originales y codificadas (cinco participantes, ocho características). |
| `datos/votaciones_originales.csv`, `datos/control_votaciones.csv` | Registros de votación exportados el 15/12 (sin marcas horarias). |
| `datos/votaciones_originales_16dic.csv`, `datos/control_votaciones_16dic.csv` | Los seis registros de votación con fecha y hora, y la suma y el estado de cada uno. |
| `datos/votaciones.csv` | Las tres votaciones válidas (P01, P07 y P08) que se usan en el análisis. |
| `datos/registro_participantes.csv` | Perfil declarado, consentimiento y fecha de cada registro. |
| `datos/alcance_v1.csv` | Decisión del estudiante para la primera versión (incluido o aplazado) de cada requisito. |
| `evidencias/MANIFIESTO.md` | Procedencia y limitaciones de los datos, y aclaración de los códigos de participante. |
| `INSTRUMENTOS.md` | Diseño inicial de las encuestas y preguntas tal como se aplicaron. |

Los archivos originales no se modifican. Los registros inválidos de la votación (P03 y los dos envíos de P06) se conservan y quedan excluidos del análisis. Los participantes de Kano son personas diferentes de los de la votación, aunque coincidan los códigos P03 y P06 (ver el manifiesto).

## Cálculos

Requiere **Python 3.10+** (solo biblioteca estándar). Desde esta carpeta:

```sh
python scripts/calcular.py
```

El script comprueba que `votaciones.csv` coincide con los registros válidos y que cada votación suma 100 puntos. Después regenera `resultados_kano.csv`, `resultados_votacion.csv`, `resultados_votacion.tex`, `coeficiente_spearman.csv`, `coeficiente_spearman.tex` y `alcance_v1.tex`; también comprueba que todos los requisitos Must estén incluidos en la primera versión. La salida esperada es:

```text
Must: 43/79 = 54.43%
Spearman (n=20): -0.336309
Votaciones válidas: P01, P07, P08 | puntos totales: 300
Alcance v1: incluido 17 requisitos, esfuerzo 68/79 = 86,08 %, aplazado 3 requisitos, esfuerzo 11/79 = 13,92 %
```

Spearman se calcula como la correlación de Pearson entre los rangos de MoSCoW (M > S > C > W) y de la votación, con rangos promedio en los empates.

## Compilación del informe

Requiere **XeLaTeX** y **BibTeX** (probado con MiKTeX), la fuente Latin Modern Roman y los paquetes `fontspec`, `babel` (español), `geometry`, `longtable`, `array`, `booktabs`, `amsmath` y `hyperref`. La bibliografía está en `referencias.bib` y usa el estilo `IEEEtran`. Desde esta carpeta:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
bibtex main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

Si se cambian los CSV, se debe ejecutar primero `python scripts/calcular.py` para actualizar las tablas que incluye `main.tex`.

## Estado de la actividad

Informe completo: contexto y alcance, fundamentación conceptual con referencias IEEE, catálogo MoSCoW, resultados de Kano y de la votación ponderada, correlación de Spearman, análisis comparativo, alcance de la primera versión, conclusiones y declaración de uso de IA.

## Resultados históricos

Hasta el 15/12/2026, el análisis de la votación usó una normalización proporcional exploratoria de los tres registros recibidos entonces (ρ = 0,2503). El 16/12/2026 se sustituyó por el análisis definitivo de las tres votaciones válidas. Los archivos de esa versión se pueden consultar en el historial de Git (commit `f735712`); los datos originales se conservan en `datos/`.

## Uso de inteligencia artificial

- **ChatGPT (GPT-6.2):** se utilizó para preparar la plantilla inicial del informe, las propuestas de requisitos con su categoría y esfuerzo iniciales, los instrumentos de las encuestas y la primera versión del código de cálculo.
- **Claude Code (Claude Opus 5.5):** se utilizó el 16/12/2026 para integrar los datos de la votación, adaptar el código de cálculo a las votaciones válidas y al alcance de la primera versión, comprobar los cálculos, verificar los metadatos de las referencias e incorporarlas con BibTeX, incorporar en LaTeX los textos del estudiante con revisión ortográfica, corregir la compilación y actualizar esta documentación.
- Los textos de contexto, fundamentación, interpretaciones, análisis comparativo, alcance y conclusiones, así como las decisiones de priorización, son del estudiante, que revisó y aprobó cada cambio antes de publicarlo.
