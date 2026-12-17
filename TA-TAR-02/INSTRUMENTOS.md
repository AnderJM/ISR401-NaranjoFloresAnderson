# Instrumentos de campo

Este archivo contiene el diseño inicial de los instrumentos, preparado con apoyo de IA (ver la declaración de uso de IA del informe), y, al final, las preguntas tal como aparecen en las exportaciones XLSX de las respuestas (15 y 16/12/2026).

## Diseño inicial

No recoger nombres ni teléfonos en el repositorio. Solicitar consentimiento y confirmar experiencia real en tiendas. Registrar código P01, P02, etc., rol y fecha real.

### Kano
Opciones: 1 Me gusta; 2 Espero que sea así; 3 Me es indiferente; 4 Puedo tolerarlo; 5 No me gusta. Formular ambas preguntas por característica.

- RF-03: ¿Cómo se sentiría si el sistema permitiera registrar ventas fiadas asociadas al cliente y aumentar su saldo pendiente? ¿Y si no lo permitiera?
- RF-04: ¿Cómo se sentiría si el sistema permitiera consultar el saldo pendiente y movimientos de cada cliente? ¿Y si no lo permitiera?
- RF-05: ¿Cómo se sentiría si el sistema permitiera registrar abonos y descontarlos del saldo pendiente? ¿Y si no lo permitiera?
- RF-07: ¿Cómo se sentiría si el sistema permitiera registrar compras con proveedor, productos, cantidades, costo y modalidad de pago? ¿Y si no lo permitiera?
- RF-08: ¿Cómo se sentiría si el sistema permitiera consultar saldos pendientes por proveedor? ¿Y si no lo permitiera?
- RF-10: ¿Cómo se sentiría si el sistema permitiera actualizar existencias al confirmar compras y ventas? ¿Y si no lo permitiera?
- RF-11: ¿Cómo se sentiría si el sistema permitiera registrar apertura y cierre de caja con monto inicial, saldo esperado y monto contado? ¿Y si no lo permitiera?
- RF-12: ¿Cómo se sentiría si el sistema permitiera generar reporte diario de ingresos y egresos registrados? ¿Y si no lo permitiera?

### Votación
Distribuya exactamente 100 puntos enteros no negativos entre los 20 requisitos; puede asignar cero. Explique los requisitos con palabras sencillas sin sugerir prioridades.

- RF-01: Registrar clientes con identificador único. ____ puntos
- RF-02: Registrar cada venta al contado con fecha, productos, cantidades y total. ____ puntos
- RF-03: Registrar ventas fiadas asociadas al cliente y aumentar su saldo pendiente. ____ puntos
- RF-04: Consultar el saldo pendiente y movimientos de cada cliente. ____ puntos
- RF-05: Registrar abonos y descontarlos del saldo pendiente. ____ puntos
- RF-06: Registrar proveedores con identificador y nombre comercial. ____ puntos
- RF-07: Registrar compras con proveedor, productos, cantidades, costo y modalidad de pago. ____ puntos
- RF-08: Consultar saldos pendientes por proveedor. ____ puntos
- RF-09: Registrar productos con código único, nombre y precio de venta. ____ puntos
- RF-10: Actualizar existencias al confirmar compras y ventas. ____ puntos
- RF-11: Registrar apertura y cierre de caja con monto inicial, saldo esperado y monto contado. ____ puntos
- RF-12: Generar reporte diario de ingresos y egresos registrados. ____ puntos
- RC-01: Responder consultas de saldo en máximo 2 segundos en el 95 % de 100 consultas, con 1000 clientes registrados. ____ puntos
- RC-02: Mantener disponibilidad de al menos 99 % durante el horario comercial acordado, medida mensualmente. ____ puntos
- RC-03: Bloquear el acceso durante 15 minutos tras 5 intentos fallidos consecutivos por cuenta. ____ puntos
- RC-04: Generar una copia de seguridad automática cada 24 horas. ____ puntos
- RC-05: Restaurar una copia de seguridad en un máximo de 60 minutos en una prueba de recuperación. ____ puntos
- RC-06: Permitir que al menos 4 de 5 usuarios nuevos registren una venta de 3 productos en menos de 2 minutos sin ayuda tras 10 minutos de inducción. ____ puntos
- RC-07: Revertir el 100 % de las escrituras parciales en 20 pruebas de interrupción de una venta. ____ puntos
- RC-08: Conservar al menos 100000 registros de venta sin pérdida de datos en una prueba de carga. ____ puntos

## Preguntas aplicadas

Ambos formularios registraron, además de las respuestas, la marca temporal, el consentimiento informado, el código del participante y su relación con el negocio. Las preguntas tienen el mismo contenido que el diseño inicial, con una redacción más explicativa.

### Kano (cinco respuestas: Kano-P02 a Kano-P06)

Opciones: Me gusta; Espero que sea así; Me es indiferente; Puedo tolerarlo; No me gusta. Para cada característica se formuló la pregunta funcional («Si el sistema le permitiera…, ¿cómo se sentiría?») y la disfuncional («Si el sistema NO le permitiera…, ¿cómo se sentiría?»):

- RF-03: registrar las ventas fiadas a nombre de cada cliente y sumar ese valor a su saldo pendiente (lo que el cliente debe).
- RF-04: consultar el saldo pendiente de cada cliente (cuánto debe) y ver sus movimientos (fiados y abonos).
- RF-05: registrar los abonos que hace un cliente y descontarlos de su saldo pendiente.
- RF-07: registrar las compras a proveedores indicando el proveedor, los productos, las cantidades, el costo y la forma de pago (por ejemplo, de contado o a crédito).
- RF-08: consultar el saldo pendiente con cada proveedor (cuánto le debe la tienda a cada uno).
- RF-10: actualizar las existencias (el stock de productos) al confirmar cada compra y cada venta.
- RF-11: registrar la apertura y el cierre de caja con el monto inicial, el saldo esperado (lo que debería haber) y el monto contado.
- RF-12: generar un reporte diario de los ingresos y egresos registrados (entradas y salidas de dinero).

### Votación ponderada (seis registros; válidos: Votación-P01, P07 y P08)

Cada participante distribuyó 100 puntos entre los 20 requisitos y marcó la confirmación «He comprobado que la suma de mis puntos es exactamente 100»:

- RF-01: Registrar a los clientes, cada uno con un identificador único (un código que no se repite).
- RF-02: Registrar cada venta al contado con la fecha, los productos, las cantidades y el total.
- RF-03: Registrar las ventas fiadas a nombre del cliente y aumentar su saldo pendiente (lo que debe).
- RF-04: Consultar el saldo pendiente de cada cliente y sus movimientos (fiados y abonos).
- RF-05: Registrar los abonos de los clientes y descontarlos de su saldo pendiente.
- RF-06: Registrar a los proveedores con un identificador y su nombre comercial.
- RF-07: Registrar las compras a proveedores con el proveedor, los productos, las cantidades, el costo y la forma (modalidad) de pago.
- RF-08: Consultar los saldos pendientes con cada proveedor (cuánto se le debe a cada uno).
- RF-09: Registrar los productos con un código único, su nombre y su precio de venta.
- RF-10: Actualizar las existencias (stock) al confirmar compras y ventas.
- RF-11: Registrar la apertura y el cierre de caja con el monto inicial, el saldo esperado y el monto contado.
- RF-12: Generar un reporte diario de los ingresos y egresos registrados (entradas y salidas de dinero).
- RC-01: Al consultar el saldo de un cliente, el sistema responde en máximo 2 segundos en el 95 % de 100 consultas, con 1000 clientes registrados.
- RC-02: El sistema está disponible al menos el 99 % del horario comercial acordado, medido mensualmente.
- RC-03: Después de 5 intentos fallidos seguidos de ingreso a una cuenta, el acceso a esa cuenta se bloquea durante 15 minutos.
- RC-04: El sistema genera automáticamente una copia de seguridad cada 24 horas.
- RC-05: Una copia de seguridad se puede restaurar en un máximo de 60 minutos en una prueba de recuperación.
- RC-06: Tras 10 minutos de inducción, al menos 4 de 5 usuarios nuevos registran sin ayuda una venta de 3 productos en menos de 2 minutos.
- RC-07: Si una venta se interrumpe a medias, el sistema revierte el 100 % de los datos guardados parcialmente, comprobado en 20 pruebas de interrupción.
- RC-08: El sistema conserva al menos 100000 registros de venta sin pérdida de datos en una prueba de carga.
