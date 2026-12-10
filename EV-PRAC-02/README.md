# EV-PRAC-02 — SUM

Evaluación parcial de las unidades I y II de Ingeniería de Requerimientos (ISR-401). Paralelo A, 9 de diciembre de 2026.

## Archivos

- `main.tex`: transcripción de las tres hojas manuscritas, con declaración de uso de IA separada.
- `main.pdf`: resultado de compilar `main.tex`.
- `evidencias/hoja-01.jpg`, `hoja-02.jpg`, `hoja-03.jpg`: fotografías facilitadas por el estudiante, convertidas de WebP a JPEG sin recortes ni retoques.

## Compilación

Compilador: pdfLaTeX. Se requiere una distribución TeX Live o MiKTeX con los paquetes `fontenc`, `inputenc`, `babel` (español), `geometry`, `array`, `tabularx`, `booktabs`, `amsmath`, `lmodern`, `fancyhdr` y `microtype`.

Desde la raíz del repositorio:

```sh
cd EV-PRAC-02
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
```

El archivo generado es `main.pdf`. No se requieren imágenes externas para compilar la transcripción.

## Digitalización

Se conservó el orden de las filas de T1 (R01, R02, R04, R03, R05–R13), la lista abreviada de no priorizados de T2 y el contenido de las fotografías. El formato de tablas, encabezados y paginación es digital. Los trazos tachados no se reproducen, pero están presentes en las evidencias. La declaración de IA es una nota posterior a las respuestas, no parte de las hojas originales. No se incorporaron referencias bibliográficas no consultadas.

## Registro de uso de IA

ChatGPT proporcionó previamente un PDF con respuestas orientativas para la evaluación, utilizado como guía por el estudiante. Posteriormente, ChatGPT (GPT-6.2) asistió en la transcripción y el formato LaTeX. La versión del modelo de la primera interacción no está verificada. La transcripción se cotejó con las fotografías y se verificó la compilación del PDF.
