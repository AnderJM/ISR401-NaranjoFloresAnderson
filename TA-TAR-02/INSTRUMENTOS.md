# Instrumentos de campo — borrador para validar

No recoger nombres ni teléfonos en el repositorio. Solicitar consentimiento y confirmar experiencia real en tiendas. Registrar código P01, P02, etc., rol y fecha real.

## Kano
Opciones: 1 Me gusta; 2 Espero que sea así; 3 Me es indiferente; 4 Puedo tolerarlo; 5 No me gusta. Formular ambas preguntas por característica.

- RF-03: ¿Cómo se sentiría si el sistema permitiera registrar ventas fiadas asociadas al cliente y aumentar su saldo pendiente? ¿Y si no lo permitiera?
- RF-04: ¿Cómo se sentiría si el sistema permitiera consultar el saldo pendiente y movimientos de cada cliente? ¿Y si no lo permitiera?
- RF-05: ¿Cómo se sentiría si el sistema permitiera registrar abonos y descontarlos del saldo pendiente? ¿Y si no lo permitiera?
- RF-07: ¿Cómo se sentiría si el sistema permitiera registrar compras con proveedor, productos, cantidades, costo y modalidad de pago? ¿Y si no lo permitiera?
- RF-08: ¿Cómo se sentiría si el sistema permitiera consultar saldos pendientes por proveedor? ¿Y si no lo permitiera?
- RF-10: ¿Cómo se sentiría si el sistema permitiera actualizar existencias al confirmar compras y ventas? ¿Y si no lo permitiera?
- RF-11: ¿Cómo se sentiría si el sistema permitiera registrar apertura y cierre de caja con monto inicial, saldo esperado y monto contado? ¿Y si no lo permitiera?
- RF-12: ¿Cómo se sentiría si el sistema permitiera generar reporte diario de ingresos y egresos registrados? ¿Y si no lo permitiera?

## Votación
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
