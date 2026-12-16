# TA-TAR-02 — Borrador de apoyo

No es una entrega final. Revisar y validar las propuestas; recopilar datos reales y completar el análisis propio. Kano contiene cinco respuestas completas; votación contiene un registro válido y dos inválidos conservados aparte. No publicar datos personales. Los esfuerzos iniciales son puntos relativos, no horas; Must = 43/79 (54,43 %).

## Compilación
Desde esta carpeta, con XeLaTeX, Latin Modern Roman y paquetes fontspec, babel (español), geometry, longtable, array, booktabs, amsmath, hyperref, ieeetr:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

## Datos
Kano: una fila por participante y característica; respuestas 1 a 5 según INSTRUMENTOS.md. Votación: una fila por participante, 100 puntos exactos. Ejecutar `python scripts/calcular.py` con Python 3.10+. Actualizar la tabla datos/requisitos.tex si cambia el catálogo CSV. Revisar la moda Kano, empates y casos R/Q, interpretar resultados sin imponer un orden universal. Completar el informe a 6–10 páginas de contenido. Añadir referencias realmente consultadas. Verificar declaración de IA, PDF y acceso público. La portada SGA se prepara aparte.

## Estado al 15/12/2026
Ejecutar el script calcula Kano aunque falten votos. Produce ranking y Spearman exploratorios mediante normalización proporcional, no resultados de tres votaciones válidas. Los originales no se modifican. La bibliografía provisional se incluye en el TeX; referencias.bib conserva los registros para migrar a BibTeX cuando esté disponible. Los CSV originales conservan las respuestas; el manifiesto explica las limitaciones. Las fórmulas de validación de los XLSX exportados tenían errores; se usaron las filas originales. No subir los XLSX sin revisar privacidad.
