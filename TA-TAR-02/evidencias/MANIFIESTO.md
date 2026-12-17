# Registro de evidencias (15 y 16/12/2026)

Los archivos CSV derivan de las dos exportaciones XLSX que entregué. Se omiten datos personales. Los archivos del 15/12 omiten las marcas horarias; los del 16/12 las conservan. Los perfiles y consentimiento declarados se conservan en datos/registro_participantes.csv.

Kano: P02, P03, P04, P05, P06; cinco registros completos, todos declaran ser clientes habituales. Votación: P01, P03, P06; solo P01 válido. P03 declara dependiente en votación y cliente habitual en Kano: confirmar si es la misma persona y si corresponde a ambos roles (resuelto el 16/12/2026; ver «Aclaración de identificadores»). No se ha comprobado independientemente la identidad, experiencia ni unicidad de los participantes.

Confirmo que las encuestas se realizaron en línea mediante Google Forms y que las compartí con personas relacionadas con el dominio de las tiendas de abarrotes. Los perfiles corresponden a los declarados por los propios participantes; su identidad, experiencia y unicidad no se verificaron de forma independiente. Mantener las respuestas originales y registrar cualquier corrección como nueva respuesta, sin alterar las anteriores.

Análisis exploratorio: P03 y P06 se normalizan proporcionalmente a 100 en un CSV derivado. No constituyen nuevas respuestas ni correcciones autorizadas por los participantes. Se preserva el archivo original. (Histórico: el 16/12/2026 este análisis se sustituyó por el de las tres votaciones válidas. Sus archivos derivados y el coeficiente exploratorio ρ = 0,2503 se pueden consultar en el historial de Git, en el commit f735712).

## Actualización 16/12/2026

Votación ponderada: datos/votaciones_originales_16dic.csv conserva los seis registros recibidos con su fecha y hora; datos/control_votaciones_16dic.csv indica la suma y el estado de cada uno. Son válidos P01, P07 y P08 (100 puntos). Son inválidos P03 (1980 puntos), el primer registro de P06 (200 puntos) y su segundo envío (94 puntos). El análisis definitivo usa solo datos/votaciones.csv, con las tres votaciones válidas. Los registros inválidos y los archivos del 15/12 se conservan sin modificar y quedan excluidos del análisis.

## Aclaración de identificadores (16/12/2026)

Los participantes de Kano son personas diferentes de los participantes de la votación ponderada, aunque algunos códigos coincidan. Para distinguirlos se antepone el tipo de encuesta: Kano-P02 a Kano-P06 y Votación-P01, Votación-P03 y Votación-P06 a Votación-P08.

Confirmo que los participantes de Kano son personas diferentes de los de la votación ponderada; por lo tanto, Kano-P03 y Votación-P03, así como Kano-P06 y Votación-P06, son personas distintas. Los archivos de datos conservan los códigos originales sin modificar; la columna `instrumento` de datos/registro_participantes.csv indica a qué encuesta corresponde cada código.
