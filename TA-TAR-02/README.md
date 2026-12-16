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
| `evidencias/MANIFIESTO.md` | Procedencia y limitaciones de los datos. |

Los archivos originales no se modifican. Los registros inválidos (P03 y los dos envíos de P06) se conservan y quedan excluidos del análisis.

## Cálculos

Requiere **Python 3.10+** (solo biblioteca estándar). Desde esta carpeta:

```sh
python scripts/calcular.py
```

El script comprueba que `votaciones.csv` coincide con los registros válidos y que cada votación suma 100 puntos. Después regenera `resultados_kano.csv`, `resultados_votacion.csv`, `resultados_votacion.tex`, `coeficiente_spearman.csv` y `coeficiente_spearman.tex`. La salida esperada es:

```text
Must: 43/79 = 54.43%
Spearman (n=20): -0.336309
Votaciones válidas: P01, P07, P08 | puntos totales: 300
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
