# Guion de la defensa

Generado desde las notas del orador (`python3 guion.py`). Lo que se dice va en párrafos; las viñetas son apoyo para preguntas y no se leen.
**Tiempo planificado: 16:30** · 1906 palabras habladas (≈ 116 palabras por minuto). Límite de la rúbrica: 20:00.


## 1. Portada · ⏱ 0:20 · acumulado 0:20

Buenos días, señores miembros del tribunal. Mi nombre es Edison Fiallos y presento mi trabajo de titulación: un sistema de información centralizado con un agente conversacional para reducir el tiempo de gestión administrativa por paciente en el Centro Odontológico Bellidental, desarrollado bajo la tutoría del ingeniero Klever Urvina.

> - Teclas: → / espacio avanza, ← retrocede, P vista del presentador, N notas, I índice, F pantalla completa, B pantalla en negro, número + Enter (o G) para ir a una diapositiva.

## 2. Contenido · ⏱ 0:10 · acumulado 0:30

La exposición sigue seis bloques: introducción, objetivos, metodología, el desarrollo según las fases de RAD, los resultados y las conclusiones.

> - Cada recuadro es un enlace; útil para volver a una sección durante las preguntas.

## 3. Planteamiento del problema · ⏱ 0:45 · acumulado 1:15

El problema es conocido en odontología. En un estudio comparativo, hallar los antecedentes en un expediente de papel tomaba unos dos minutos, y registrar y reportar cien pacientes, más de trescientos minutos frente a cuarenta con software; además, en papel se pasaron por alto condiciones médicas críticas.

Pero digitalizar no basta: en clínicas dentales públicas, un registro electrónico que no se adaptó a la odontología dejó procesos lentos y más carga de trabajo.

Bellidental, en Baños, refleja esa situación: más de mil expedientes y un modelo manual y desconectado, sin un punto donde la información converja. El personal interrumpe la atención para buscar, transcribir y coordinar, y ese tiempo no va al paciente.

> - El segundo estudio justifica construir el sistema con el personal (prototipos de RAD) y no adoptar uno genérico.
> - Ecuador, si preguntan: en una encuesta a más de 300 odontólogos, el principal temor ante lo digital fue la seguridad de los datos, seguido de la falta de tiempo para aprender (Cherrez-Ojeda et al., 2020).
> - Antecedentes, si preguntan: de 122 artículos se seleccionaron 11. Tudor Car et al. (2020): 47 reportes de agentes en salud, menos abandono en mensajería masiva. Alejandrino y Pajota (2023): sistema con chatbot en una clínica dental, −68,75 % de tiempo proyectado, no medido. Shaikh et al. (2026): citas con IA, sin medición antes y después. Aporte de este trabajo: medir en operación el tiempo administrativo antes y después.
> - Nivel macro: el BID analizó 26 países de la región, incluido Ecuador, y encontró silos de información por falta de sistemas interoperables (Bagolle et al., 2020).

## 4. Así fluía la información · ⏱ 0:55 · acumulado 2:10

Así fluía la información. El odontólogo anotaba la atención en una ficha de papel. Después, la secretaria la pasaba al Formulario 033, que es la historia clínica odontológica oficial del Ministerio de Salud, y otra vez a una hoja de cálculo.

La receta se escribía a mano, el pago se anotaba en una hoja firmada y la próxima cita se coordinaba por WhatsApp y se copiaba al calendario. Cada salto es una copia manual del mismo dato.

Ese es el problema: un flujo sin centralizar, con el mismo dato copiado a mano, que eleva el tiempo de gestión administrativa por paciente, satura al personal y produce errores de transcripción.

> - La animación arranca sola; el botón «Repetir» la reinicia.
> - «Ver» en la ficha rápida y en el Formulario 033 abre la foto real (la ficha está anonimizada; el 033 es la primera cara del formato oficial). Clic en la foto o Esc para cerrar.
> - Árbol de problemas (Anexo A), si lo piden: causas — sin sistema que centralice, registros dispersos enlazados por transcripción, citas gestionadas una a una; efectos — saturación del personal, errores de transcripción, interrupción de la atención.

## 5. Objetivos · ⏱ 0:40 · acumulado 2:50

El objetivo general es desarrollar un sistema de información centralizado, con un agente conversacional integrado a WhatsApp, para reducir el tiempo promedio de gestión administrativa por ciclo completo de atención.

Para lograrlo planteé tres objetivos específicos: analizar el flujo actual, diseñar la arquitectura del agente e implementar el sistema evaluando la reducción del tiempo.

> - Si preguntan por «por paciente» frente a «por ciclo»: botón «Por paciente = por ciclo». Un ciclo es toda la gestión que genera la atención de un paciente, de su llegada al registro en el Formulario 033 y el historial; por eso son la misma unidad. «Ciclo» precisa que se cuentan las dos etapas sin el tiempo clínico, y «promedio» porque el TGA es la media de los 78 ciclos observados antes y después.
> - Versión resumida de los objetivos de la tesis, con la aprobación del tutor. El texto completo está en la sección de objetivos del documento.

## 6. Metodología de investigación · ⏱ 0:40 · acumulado 3:30

La investigación tuvo un enfoque cuantitativo, complementado con entrevistas cualitativas, y una modalidad aplicada, de campo y documental. El diseño es preexperimental de un solo grupo, con medición antes y después, porque hay un solo centro y no existe grupo de control.

Apliqué cuatro instrumentos: entrevista semiestructurada al personal, un instrumento de fricción operativa a la secretaria, una encuesta a pacientes y una ficha de observación cronometrada, que mide el tiempo de gestión administrativa. La misma ficha se aplicó antes y después del sistema.

> - Encuesta por Google Forms con código QR y en versión impresa.
> - La ficha mide dos etapas: gestión en la atención y gestión documental diferida, sin el tiempo clínico.

## 7. Población, muestra y variable · ⏱ 0:45 · acumulado 4:15

Con el personal no hay muestreo: son tres personas y se trabajó con todas. Para los pacientes, con una media de 340 al mes, la fórmula de poblaciones finitas, con 95 % de confianza y 8 % de error, da 105 encuestas. El alfa de Cronbach fue 0,91, una consistencia excelente. Para la observación registré 78 ciclos completos por fase, en jornadas de alta afluencia.

La variable que mide todo el trabajo es el TGA: la suma de la gestión durante la atención y de la gestión documental que se hacía después, sin contar el tiempo clínico.

> - n = N·Z²·p·q / [e²(N−1) + Z²·p·q] ≈ 105 · N = 340 · Z = 1,96 · p = q = 0,5 · e = 0,08.
> - ¿Por qué e = 8 %? Población pequeña y acceso limitado; se mantuvo el 95 % de confianza.
> - Alfa sobre las preguntas 1 a 7 (Likert); la 8 es nominal y se excluyó; la 1 se recodificó en sentido inverso. k = 7; suma de varianzas 7,4756; varianza total 33,5288.
> - Observación: muestreo por conveniencia, todos los ciclos de tres jornadas en condiciones comparables. La Etapa 2 se cronometró por lote diario y se asignó a cada ciclo de esa jornada.

## 8. Metodología de desarrollo: RAD con Kanban · ⏱ 0:40 · acumulado 4:55

Como metodología de desarrollo usé RAD, desarrollo rápido de aplicaciones: estructura el proyecto en cuatro fases y valida la interfaz con prototipos antes de construir. Dentro de la construcción, el trabajo se organizó con Kanban, que se adapta a un único desarrollador con poco esfuerzo de gestión.

Así está organizado el resto del desarrollo: planificación de requerimientos, diseño con el usuario, construcción y transición. Entre diseño y construcción hay un ciclo: las pantallas se ajustan con el personal antes de construirlas.

> - «Ver la matriz de selección» abre la evaluación (tabla de la tesis): Scrum 1,70; XP 1,95; RAD 2,20; Kanban 2,45. Scrum y XP suponen un equipo con roles, y el cliente en sitio de XP no era viable: la clínica está a una hora en bus.
> - «Si Kanban ganó, ¿por qué no lo usó?»: Sí lo usé, en lo que es fuerte: gestionar la construcción. Pero sacó 1 de 3 en validación con prototipos y no define fases, así que no podía estructurar el proyecto solo. Se complementan con RAD.
> - «¿Por qué compara Kanban si no es una metodología?»: La matriz no busca la mejor metodología en abstracto; evalúa qué enfoque cubre las necesidades de este proyecto: un único desarrollador, tiempo acotado y validar con el personal. Compararlo mostró que cubre justo lo que a RAD le falta, la gestión del trabajo.
> - Kanban es un método de gestión del flujo de trabajo (Anderson, 2010): no define fases, roles ni ciclo de vida. RAD sí (Martin, 1991). En la tesis la combinación se llama «enfoque híbrido»: es lo mismo.
> - Cada fase es un enlace a su diapositiva.

## 9. Fase 1 · Requerimientos normativos · ⏱ 0:30 · acumulado 5:25

La primera fase de RAD es la planificación de requerimientos. Además del flujo que mostré al inicio, contrasté el proceso con tres normas: la de historia clínica única, la de información confidencial y la ley de protección de datos. La brecha principal: la secretaria registraba el odontograma bajo dictado, es decir, personal no clínico escribía datos clínicos, sin usuario propio ni registro de cambios.

Por eso el sistema debe dejar lo clínico solo al odontólogo, con credenciales y trazabilidad, y el agente debe pedir el aviso de privacidad.

> - «Ver las 7 brechas» abre la lista completa, solo si la piden. Detalle en Normativa_Brechas.md.
> - Cada norma es un enlace a su publicación oficial (requiere internet).
> - Registrar una sola vez, en consulta, resuelve a la vez el tiempo y la norma.

## 10. Fase 1 · Necesidades de comunicación · ⏱ 0:35 · acumulado 6:00

Para las necesidades de comunicación, el instrumento de fricción mostró la carga de la secretaria: entre 26 y 50 mensajes diarios y hasta una hora confirmando citas. La encuesta mostró la percepción de los pacientes.

Automaticé solo lo que más de la mitad aceptaba: información, agendamiento y recordatorios. Lo clínico y los saldos se derivan a recepción, y el agente usa la misma agenda que la recepción.

> - «Ver las 5 necesidades» abre la lista completa, solo si la piden.

## 11. Fase 1 · Planificación de requerimientos · ⏱ 0:45 · acumulado 6:45

Todo el diagnóstico dejó 8 puntos críticos del proceso, 7 brechas normativas y 5 necesidades de comunicación. Eso se tradujo en 14 requerimientos funcionales y 6 no funcionales, priorizados con MoSCoW.

Los principales, en azul: la historia clínica digital con el Formulario 033 en un único registro, la agenda centralizada sin cruces de citas, la información inmediata por WhatsApp, y en lo no funcional, los roles con credenciales y un agente que no maneja datos clínicos.

> - Los demás se leen pasando el cursor; solo si los piden.
> - MoSCoW: 17 «Debe» y 3 «Debería» (RF13 derivación, RF14 recordatorio, RNF05 disponibilidad).

## 12. Fase 2 · Diseño con el usuario · ⏱ 0:35 · acumulado 7:20

La segunda fase es el diseño con el usuario. Antes de construir, dibujé prototipos de cada pantalla y los revisé con la secretaria y los odontólogos. A la izquierda está el prototipo; a la derecha, la pantalla final.

[Cambiar de pestaña] En la atención del odontólogo, el prototipo ya definía el odontograma y los antecedentes en la misma pantalla, que es lo que permite registrar todo durante la consulta.

> - Las imágenes se amplían con un clic.

## 13. Fase 2 · Arquitectura · ⏱ 1:00 · acumulado 8:20

En la misma fase se diseñó la arquitectura, que es el segundo objetivo. [CLIC] El personal usa una aplicación web en Angular sobre una API en Spring Boot. La API es un monolito modular: una sola aplicación dividida en módulos, porque es una clínica pequeña con un solo desarrollador y un solo servidor. La regla que impide cruces de citas está en PostgreSQL.

[CLIC] El paciente escribe por WhatsApp Cloud API a un servicio aparte en Python. Ese servicio no toca la base de datos: todo lo hace por una interfaz interna de la API, que es la única vía de escritura. El modelo de lenguaje solo interpreta el texto.

[CLIC] Esto da tres garantías: una arquitectura proporcional a la clínica, un agente aislado de los datos clínicos y una sola agenda con las mismas reglas.

> - ¿Dónde está el LLM? Fuera del servidor: Claude Haiku es un servicio externo que el servicio del agente consulta solo cuando llega texto libre. La diapositiva del modelo del agente muestra ese mismo flujo por dentro.
> - El agente sigue el estilo de puertos y adaptadores: se puede cambiar el canal o el modelo sin tocar el núcleo.
> - WhatsApp Cloud API (2,80) frente a un intermediario como Twilio (2,15); librerías no oficiales descartadas por no estar autorizadas por Meta.
> - Webhook expuesto con Caddy y HTTPS (Let's Encrypt).

## 14. Fase 2 · Selección del modelo de IA · ⏱ 0:45 · acumulado 9:05

Para entender el texto libre del paciente evalué cuatro modelos de lenguaje de bajo costo con el mismo método de dos filtros. El primer filtro exige respuesta en formato JSON y pago por uso; los cuatro cumplen.

En el segundo filtro el mayor peso lo tiene la comprensión del español informal. Claude Haiku 5.5 obtuvo 2,90 y fue el seleccionado. Cuesta unos 15 dólares al mes y solo recibe el texto de los mensajes, nunca datos que identifiquen al paciente.

> - «Ver la matriz de selección» abre la tabla completa de la tesis, criterio por criterio.
> - Empate con GPT-6 Luna en calidad y tratamiento de datos; lo decidió la experiencia del desarrollador.
> - GPT-OSS gana en latencia; Qwen procesa los mensajes en servidores en China.
> - ¿Por qué no un modelo local? Uno de ~7 000 millones de parámetros ocupa ~4 GB de memoria, la mayor parte del servidor.
> - ¿Por qué no Rasa? Requiere entrenar con frases etiquetadas; el LLM reconoce intenciones a partir de instrucciones.

## 15. Fase 2 · Modelo del agente · ⏱ 0:55 · acumulado 10:00

Este es el modelo del agente. Es híbrido. [CLIC] Cada mensaje llega por el webhook de WhatsApp y pasa por filtros fijos, como el aviso de privacidad. Si el paciente pulsa un botón o elige de una lista, va directo a la máquina de estados, que decide el siguiente paso y consulta la API del sistema.

[CLIC] Solo cuando escribe texto libre interviene el modelo de lenguaje. El intérprete le envía el texto, el modelo devuelve la intención en un formato fijo, el intérprete la valida y la máquina de estados decide. Por ejemplo, «quisiera una limpieza el jueves en la tarde» se convierte en agendar, odontología general, jueves, tarde.

> - ¿Dónde está el LLM? Fuera del sistema: es un servicio externo (API de Anthropic) que solo consulta el intérprete. No está en el camino de los botones, no accede a la base de datos ni a la API del sistema.
> - Recibe el mensaje actual, los dos anteriores y el paso de la conversación; las secuencias de 7 o más dígitos (cédula, teléfono) se ocultan antes de enviarlas.
> - A mitad de un flujo también se consulta, pero solo para detectar urgencias, consultas clínicas, de saldo o pedido de recepción; lo demás sigue el paso actual. En el paso de la cédula no se consulta.
> - Precios, horarios y fechas los escribe el código, nunca el modelo.

## 16. Fase 3 · Construcción · ⏱ 0:50 · acumulado 10:50

La tercera fase es la construcción. Los requerimientos se convirtieron en 16 tareas ordenadas por dependencia, más cuatro añadidas. Las clave: la agenda, donde la base de datos rechaza los cruces; la atención con el odontograma, que solo registra el odontólogo; el Formulario 033, que ahora se compone de lo registrado; y el agente.

El tablero tenía una regla: una sola tarea en curso, y solo pasa a «Hecho» si supera sus pruebas. Hay 52 clases de prueba en la API, la mayoría de integración contra PostgreSQL; 18 en la interfaz web, una por pantalla; y 6 módulos en el agente, que recorren conversaciones completas.

> - Clic en cualquier tarea muestra qué se hizo. «Ver pruebas realizadas» abre el detalle por repositorio.
> - API: JUnit 5 y Testcontainers (PostgreSQL en contenedor). Ejemplos: AppointmentOverlapIT (anticruce), EncounterFlowIT, OdontogramFlowIT, PrescriptionPdfIT, PaymentFlowIT, AuditLogIT, BotApiIT, BotReminderIT; unitarias: SlotCalculatorTest, AppointmentTransitionsTest, AccountBalanceTest, EcuadorianIdValidatorTest.
> - Web (Angular): un archivo .spec.ts por pantalla, 86 casos.
> - Agente (pytest): test_webhook (firma de Meta), test_menu, test_booking, test_appointments, test_reminders, test_nlu.

## 17. Fase 3 · Interfaces principales · ⏱ 0:45 · acumulado 11:35

Estas son las pantallas principales. La agenda es única para recepción, profesionales y agente, y no admite citas superpuestas. En la atención, el odontólogo registra los antecedentes, el diagnóstico CIE-10 y el odontograma durante la consulta.

Con eso, el Formulario 033 se genera solo: ya no se transcribe. La receta se arma desde catálogos, el cobro calcula el saldo y emite el comprobante, y el director puede ver quién cambió cada registro y cuándo.

> - Recorra las pestañas con clic; cada imagen se amplía con un clic.
> - Si hay tiempo, tenga la demostración en vivo como respaldo.

## 18. Fase 3 · El agente en acción · ⏱ 1:20 · acumulado 12:55

Así funciona el agente. [Reproducir] El paciente escribe como lo haría normalmente: pregunta dónde quedan y a qué hora atienden. El intérprete reconoce que pide horarios, y el agente responde con la dirección y el horario, escritos por el código con datos del sistema. Luego pregunta cuánto cuesta una limpieza, y recibe el precio referencial.

Después escribe «quisiera agendar una limpieza el jueves en la tarde». El agente ya sabe la especialidad, el día y la franja, y ofrece las horas libres. El paciente elige con un botón, que no pasa por el modelo, confirma, y la cita queda en la misma agenda que usa recepción.

A la derecha se encienden los componentes que actúan en cada mensaje. [Cambiar de caso] Lo mismo ocurre con el recordatorio del día anterior y con las consultas clínicas, que se derivan a recepción.

> - Validado en el servidor con pacientes ficticios y un número dedicado; aún no está habilitado para pacientes reales (falta la cuenta empresarial de WhatsApp y acordar el aviso de privacidad).
> - Si dos pacientes eligen la misma hora, la base de datos rechaza la segunda y el agente ofrece otras.
> - Las flechas del teclado siguen cambiando de diapositiva; use los botones para la simulación.

## 19. Fase 4 · Transición · ⏱ 0:35 · acumulado 13:30

La cuarta fase es la transición. El sistema se desplegó en un servidor virtual con Docker Compose: un proxy Caddy con HTTPS, la aplicación web, la API, el agente, PostgreSQL y el respaldo. Solo el proxy recibe tráfico de internet.

Cada cambio pasa por integración y entrega continuas: si una prueba falla, no se despliega. Luego el sistema se puso en marcha con el personal de la clínica.

> - Antes de actualizar la API se respalda la base; para volver atrás se despliega la etiqueta anterior.
> - El director descarga una exportación abierta (ZIP con un CSV por tabla).

## 20. Así fluye ahora · ⏱ 0:30 · acumulado 14:00

Vuelvo al dibujo del inicio. Ahora el odontólogo registra una sola vez, durante la consulta. De ese registro salen el Formulario 033, la receta y el cobro; la hoja de cálculo ya no hace falta. Y el agente trabaja sobre la misma agenda que la recepción.

## 21. Resultado del objetivo 3 · ⏱ 0:45 · acumulado 14:45

El tercer objetivo era implementar y evaluar. Antes del sistema, la gestión administrativa tomaba 13,63 minutos por paciente. Con el sistema, 9,75. Es una reducción de 3,88 minutos, un 28,5 %.

La reducción viene de eliminar la gestión documental diferida: la Etapa 2 pasó de 7,33 minutos a cero. El registro en consulta toma algo más, porque ahora se hace completo y una sola vez.

> - 78 ciclos por fase, pacientes distintos, en jornadas de alta afluencia (postest: 27, 29 y 31 de octubre de 2026).
> - El análisis es descriptivo: comparación de promedios con variables de control.

## 22. Carga diaria y variables de control · ⏱ 0:35 · acumulado 15:20

Llevado a una jornada de 26 atenciones, la gestión administrativa pasa de unos 354 a 253 minutos diarios, y desaparecen los 190 minutos que la secretaria dedicaba a transcribir.

A la derecha, las variables de control: la espera previa, el retraso y la duración clínica fueron similares en ambas fases. Eso indica que las dos mediciones se hicieron en condiciones comparables y que registrar durante la consulta no alargó la atención.

> - Aun si la Etapa 2 fuera la mitad de lo medido, el pretest (9,97 min) seguiría siendo mayor que el postest.
> - Rangos intercuartílicos, pre y post: espera [5–7,75] y [5–7]; retraso [6–9] y [6–9]; duración clínica [24,25–54] y [30,25–42,5].

## 23. Conclusiones · ⏱ 0:45 · acumulado 16:05

Cierro con tres conclusiones, una por objetivo. [CLIC] Primera: el problema era el registro, no la velocidad. [CLIC] Segunda: la arquitectura híbrida permitió una sola agenda para recepción y agente sin exponer datos clínicos al modelo. [CLIC] Tercera: centralizar el flujo redujo el tiempo de gestión administrativa por paciente en un 28,5 %, con las variables de control estables.

> - Responde la pregunta de investigación: la centralización redujo el TGA, al eliminar el registro duplicado, y aportó trazabilidad (usuario, fecha y hora de cada cambio).

## 24. Recomendaciones y trabajo futuro · ⏱ 0:25 · acumulado 16:30

Recomiendo a la clínica habilitar el agente para los pacientes una vez configurada la cuenta empresarial y acordado el aviso de privacidad, y mantener el registro único en consulta. Como trabajo futuro, medir el efecto del agente en el tiempo de respuesta y las inasistencias, y adaptar el sistema a centros con varias sedes.

> - Para proyectos similares con un solo desarrollador: RAD con prototipos y mantener el diseño híbrido del agente.

## 25. Gracias · ⏱ — · acumulado 16:30

Muchas gracias. Quedo atento a sus preguntas.

> - Los botones llevan a las diapositivas más consultadas en las preguntas.
> - Agradezca al tribunal, al tutor y al Centro Odontológico Bellidental.
