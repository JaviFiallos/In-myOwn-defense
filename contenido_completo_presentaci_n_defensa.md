# Defensa del Trabajo de Titulación · Bellidental
**Universidad Técnica de Ambato**  
Facultad de Ingeniería en Sistemas, Electrónica e Industrial  
Carrera de Software  

---

## Diapositiva 1: Portada
**Universidad Técnica de Ambato**  
Facultad de Ingeniería en Sistemas, Electrónica e Industrial  
Defensa del trabajo de titulación · Carrera de Software  

**Sistema de información centralizado con agente conversacional para reducir el tiempo de gestión administrativa por paciente en el Centro Odontológico Bellidental**  

* Previo a la obtención del título de **Ingeniero de Software**
* **Autor:** Edison Javier Fiallos Barros
* **Tutor:** Ing. Klever Renato Urvina Barrionuevo, Mg.
* Ambato · Ecuador · Diciembre 2026

**Notas del presentador (0:20):**
> Buenos días, señores miembros del tribunal. Mi nombre es Edison Fiallos y presento mi trabajo de titulación: un sistema de información centralizado con un agente conversacional para reducir el tiempo de gestión administrativa por paciente en el Centro Odontológico Bellidental, desarrollado bajo la tutoría del ingeniero Klever Urvina.
> * Teclas: → / espacio avanza, ← retrocede, P vista del presentador, N notas, I índice, F pantalla completa, B pantalla en negro, número + Enter (o G) para ir a una diapositiva.

---

## Diapositiva 2: Contenido
**Contenido · Índice**
* **01 Introducción:** Problema y proceso inicial
* **02 Objetivos:** General y específicos
* **03 Metodología:** Diseño, población, muestra y variable
* **04 Desarrollo:** RAD, con Kanban en la construcción
* **05 Resultados:** El proceso y el tiempo por paciente
* **06 Conclusiones:** Y recomendaciones

**Notas del presentador (0:10):**
> La exposición sigue seis bloques: introducción, objetivos, metodología, el desarrollo según las fases de RAD, los resultados y las conclusiones.
> * Cada recuadro es un enlace; útil para volver a una sección durante las preguntas.

---

## Diapositiva 3: Planteamiento del problema
**01 · Introducción · planteamiento del problema**  
### Registros dispersos: más tiempo de gestión por paciente

* **Registros en papel:** Hallar antecedentes en un expediente físico tomaba **≈ 2 min**; registrar y reportar 100 pacientes, **más de 300 min** frente a 40 min con software. Además, se pasaron por alto **condiciones médicas críticas**. *(Scarano et al., 2025)*
* **Sistema no adaptado:** En clínicas dentales públicas, un registro electrónico sin adaptar a la odontología dejó **procesos excesivamente lentos** y una **carga de trabajo adicional** para los usuarios. *(Haji Sidek y Martins, 2017)*
* **Bellidental:** Baños de Agua Santa, Tungurahua · **más de mil expedientes** · modelo **manual y desconectado**: cada herramienta funciona aparte, sin un punto donde la información converja.
  * El personal interrumpe la atención para **buscar, transcribir y coordinar** cada gestión: tiempo que no va al paciente.

**Notas del presentador (0:45):**
> El problema es conocido en odontología. En un estudio comparativo, hallar los antecedentes en un expediente de papel tomaba unos dos minutos, y registrar y reportar cien pacientes, más de trescientos minutos frente a cuarenta con software; además, en papel se pasaron por alto condiciones médicas críticas.
> Pero digitalizar no basta: en clínicas dentales públicas, un registro electrónico que no se adaptó a la odontología dejó procesos lentos y más carga de trabajo.
> Bellidental, en Baños, refleja esa situación: más de mil expedientes y un modelo manual y desconectado, sin un punto donde la información converja. El personal interrumpe la atención para buscar, transcribir y coordinar, y ese tiempo no va al paciente.
> * El segundo estudio justifica construir el sistema con el personal (prototipos de RAD) y no adoptar uno genérico.
> * Ecuador, si preguntan: en una encuesta a más de 300 odontólogos, el principal temor ante lo digital fue la seguridad de los datos, seguido de la falta de tiempo para aprender (Cherrez-Ojeda et al., 2020).
> * Antecedentes, si preguntan: de 122 artículos se seleccionaron 11. Tudor Car et al. (2020): 47 reportes de agentes en salud, menos abandono en mensajería masiva. Alejandrino y Pajota (2023): sistema con chatbot en una clínica dental, −68,75 % de tiempo proyectado, no medido. Shaikh et al. (2026): citas con IA, sin medición antes y después. Aporte de este trabajo: medir en operación el tiempo administrativo antes y después.
> * Nivel macro: el BID analizó 26 países de la región, incluido Ecuador, y encontró silos de información por falta de sistemas interoperables (Bagolle et al., 2020).

---

## Diapositiva 4: Así fluía la información
**01 · Introducción · el proceso inicial**  
### El mismo dato se copiaba a mano de una herramienta a otra

**Secuencia de la animación interactiva (Antes):**
1. Un paciente termina su consulta…
2. El odontólogo anota la atención en una **ficha de papel**.
3. Después, la secretaria la **transcribe** al Formulario 033…
4. …y la **vuelve a copiar** en la hoja de cálculo.
5. La receta y el diagnóstico se **escriben a mano**.
6. El pago se anota en una **hoja firmada**.
7. La próxima cita se coordina por **WhatsApp**…
8. …y se **copia** al calendario.
9. Cada recordatorio se envía **uno por uno**.
10. Herramientas aisladas: **el mismo dato se copia a mano una y otra vez**.

**Fotos desplegables (botón «Ver»):**
* **Ficha rápida en papel:** foto de la ficha real, anonimizada.
* **Formulario 033:** primera cara del formato oficial del MSP (SNS-MSP/HCU-form.033/2008).

**Notas del presentador (0:55):**
> Así fluía la información. El odontólogo anotaba la atención en una ficha de papel. Después, la secretaria la pasaba al Formulario 033, que es la historia clínica odontológica oficial del Ministerio de Salud, y otra vez a una hoja de cálculo.
> La receta se escribía a mano, el pago se anotaba en una hoja firmada y la próxima cita se coordinaba por WhatsApp y se copiaba al calendario. Cada salto es una copia manual del mismo dato.
> Ese es el problema: un flujo sin centralizar, con el mismo dato copiado a mano, que eleva el tiempo de gestión administrativa por paciente, satura al personal y produce errores de transcripción.
> * La animación arranca sola; el botón «Repetir» la reinicia.
> * «Ver» en la ficha rápida y en el Formulario 033 abre la foto real (la ficha está anonimizada; el 033 es la primera cara del formato oficial). Clic en la foto o Esc para cerrar.
> * Árbol de problemas (Anexo A), si lo piden: causas — sin sistema que centralice, registros dispersos enlazados por transcripción, citas gestionadas una a una; efectos — saturación del personal, errores de transcripción, interrupción de la atención.

---

## Diapositiva 5: Objetivos
**02 · Objetivos**  
### Objetivos de la investigación

* **Objetivo general:**
  Desarrollar un sistema de información centralizado, con un agente conversacional integrado a WhatsApp, para reducir el tiempo promedio de gestión administrativa por ciclo completo de atención en Bellidental (julio–diciembre 2026).
  * *Botón «Por paciente = por ciclo» (panel oculto):*
    * **1 paciente atendido = 1 ciclo completo de atención = Etapa 1 + Etapa 2**
    * **Qué es un ciclo:** toda la gestión administrativa que genera la atención de un paciente, desde su **llegada al centro** hasta el **registro en el Formulario 033 y en el historial digital**.
    * **Por qué equivalen:** cada ciclo corresponde a la atención de **un paciente**: medir por ciclo es medir por paciente atendido. Si el paciente vuelve otro día, esa nueva atención es otro ciclo.
    * **Por qué «ciclo» y «promedio»:** «ciclo» precisa qué se cuenta: las dos etapas de gestión, **sin el tiempo clínico**. «Promedio» porque el TGA es la media de los **78 ciclos** observados antes y después.
    * La tesis lo fija en el análisis del flujo: «las expresiones *por paciente* y *por ciclo completo de atención* se refieren a la misma unidad». El título usa la forma breve; el objetivo general, la forma precisa.

* **Objetivos específicos:**
  * **01 Analizar** el flujo clínico-administrativo, sus requerimientos funcionales y normativos y las necesidades de comunicación con el paciente.
  * **02 Diseñar** la arquitectura del agente: estructura lógica, componentes, integración con la mensajería y despliegue.
  * **03 Implementar** el sistema con el agente y **evaluar** la reducción del tiempo por paciente.

**Notas del presentador (0:40):**
> El objetivo general es desarrollar un sistema de información centralizado, con un agente conversacional integrado a WhatsApp, para reducir el tiempo promedio de gestión administrativa por ciclo completo de atención.
> Para lograrlo planteé tres objetivos específicos: analizar el flujo actual, diseñar la arquitectura del agente e implementar el sistema evaluando la reducción del tiempo.
> * Si preguntan por «por paciente» frente a «por ciclo»: botón «Por paciente = por ciclo». Un ciclo es toda la gestión que genera la atención de un paciente, de su llegada al registro en el Formulario 033 y el historial; por eso son la misma unidad. «Ciclo» precisa que se cuentan las dos etapas sin el tiempo clínico, y «promedio» porque el TGA es la media de los 78 ciclos observados antes y después.
> * Versión resumida de los objetivos de la tesis, con la aprobación del tutor. El texto completo está en la sección de objetivos del documento.

---

## Diapositiva 6: Metodología de investigación
**03 · Metodología de investigación**  
### Enfoque, diseño e instrumentos

* **Enfoque:** Cuantitativo, complementado con entrevistas cualitativas
* **Diseño:** Preexperimental de un solo grupo, pretest y postest
* **Modalidad:** Aplicada, de campo y documental; flujo modelado en BPMN 2.0
* **Instrumentos aplicados:**
  1. **Entrevista:** Director, odontóloga y secretaria
  2. **Instrumento operativo:** Fricción en recepción
  3. **Encuesta:** Pacientes, Likert
  4. **Observación:** Ficha cronometrada
* **Flujo:** Pretest · 78 ciclos $\rightarrow$ Implementación del sistema $\rightarrow$ Postest · 78 ciclos, misma ficha

**Notas del presentador (0:40):**
> La investigación tuvo un enfoque cuantitativo, complementado con entrevistas cualitativas, y una modalidad aplicada, de campo y documental. El diseño es preexperimental de un solo grupo, con medición antes y después, porque hay un solo centro y no existe grupo de control.
> Apliqué cuatro instrumentos: entrevista semiestructurada al personal, un instrumento de fricción operativa a la secretaria, una encuesta a pacientes y una ficha de observación cronometrada, que mide el tiempo de gestión administrativa. La misma ficha se aplicó antes y después del sistema.
> * Encuesta por Google Forms con código QR y en versión impresa.
> * La ficha mide dos etapas: gestión en la atención y gestión documental diferida, sin el tiempo clínico.

---

## Diapositiva 7: Población, muestra y variable
**03 · Metodología · población, muestra y variable**  
### Población, muestra y variable medida

* **3 Personal:** Censo: director, odontóloga y secretaria
* **105 Pacientes:** $N = 340$ al mes · $95\ \%$ de confianza · $e = 8\ \%$
* **78 Ciclos por fase:** 3 jornadas de alta afluencia, pretest y postest
* **0,91 Alfa de Cronbach:** $\alpha = 0,9065$ · excelente

* **Variable medida:**
  $$\text{TGA} = \text{Etapa 1} + \text{Etapa 2} \quad (\text{minutos por paciente})$$

* **Línea de tiempo:**
  * *Con el paciente presente:* Espera | Consulta clínica (no se cuenta) | **Etapa 1 · gestión en la atención** ($T_1$: Registro clínico y receta, $T_2$: Cobro, $T_3$: Próxima cita)
  * *Después, por lotes:* **Etapa 2 · gestión documental diferida** ($T_4$: Formulario 033, $T_5$: Digitalización)

* **Muestra de pacientes · población finita:**
  $$n = \frac{N \cdot Z^2 \cdot p \cdot q}{e^2(N - 1) + Z^2 \cdot p \cdot q} \approx 105$$
  con $N = 340$, $Z = 1,96$, $p = q = 0,5$, $e = 0,08$ *(en la diapositiva, como fracción)*
* **Observación:** Todos los ciclos de tres jornadas de alta afluencia en cada fase, con la misma ficha y en condiciones comparables.

**Notas del presentador (0:45):**
> Con el personal no hay muestreo: son tres personas y se trabajó con todas. Para los pacientes, con una media de 340 al mes, la fórmula de poblaciones finitas, con 95 % de confianza y 8 % de error, da 105 encuestas. El alfa de Cronbach fue 0,91, una consistencia excelente. Para la observación registré 78 ciclos completos por fase, en jornadas de alta afluencia.
> La variable que mide todo el trabajo es el TGA: la suma de la gestión durante la atención y de la gestión documental que se hacía después, sin contar el tiempo clínico.
> * n = N·Z²·p·q / [e²(N−1) + Z²·p·q] ≈ 105 · N = 340 · Z = 1,96 · p = q = 0,5 · e = 0,08.
> * ¿Por qué e = 8 %? Población pequeña y acceso limitado; se mantuvo el 95 % de confianza.
> * Alfa sobre las preguntas 1 a 7 (Likert); la 8 es nominal y se excluyó; la 1 se recodificó en sentido inverso. k = 7; suma de varianzas 7,4756; varianza total 33,5288.
> * Observación: muestreo por conveniencia, todos los ciclos de tres jornadas en condiciones comparables. La Etapa 2 se cronometró por lote diario y se asignó a cada ciclo de esa jornada.

---

## Diapositiva 8: Metodología de desarrollo: RAD con Kanban
**04 · Desarrollo de la propuesta**  
### Metodología RAD, con Kanban en la construcción

* **Fase 1:** Planificación de requerimientos *(Diagnóstico y requerimientos con MoSCoW)*
* **Fase 2:** Diseño con el usuario *(Prototipos, arquitectura y modelo de IA)*
* **Fase 3:** Construcción *(Tablero Kanban: 16 + 4 tareas, cada una con pruebas)*
* **Fase 4:** Transición *(Despliegue y puesta en marcha)*
* **Ciclo:** Diseño $\rightleftarrows$ construcción: los prototipos se ajustan con el personal antes de construir
* **Por qué RAD con Kanban · RAD da las fases y los prototipos, Kanban organiza la construcción:**
  * **RAD** · 3 / 3 en validación temprana con prototipos: las cuatro fases del proyecto
  * **Kanban** · 3 / 3 para un único desarrollador, con poco esfuerzo de gestión

**Matriz de selección (panel desplegable «Ver la matriz de selección»):**

| Criterio de ponderación | Peso | Scrum | XP | **Kanban** | **RAD** |
|---|---|---|---|---|---|
| Adaptable a un único desarrollador, sin roles de equipo | 25 % | 1 | 1 | 3 | 2 |
| Respuesta a cambios de prioridad (MoSCoW, retroalimentación de la clínica) | 20 % | 2 | 3 | 3 | 2 |
| Bajo esfuerzo de gestión del proceso | 20 % | 1 | 2 | 3 | 2 |
| Validación temprana de la interfaz con prototipos | 20 % | 2 | 2 | 1 | 3 |
| Visibilidad del avance para el tutor y la clínica | 15 % | 3 | 2 | 2 | 2 |
| **Total ponderado** | **100 %** | **1,70** | **1,95** | **2,45** | **2,20** |

*Las cuatro superan el primer filtro, de eliminación. Kanban y RAD se complementan: RAD valida la interfaz con prototipos y estructura el proyecto en cuatro fases; Kanban ordena y limita el trabajo en curso dentro de la construcción. Por eso **RAD es la metodología** del proyecto y **Kanban, el método** que organiza la construcción (en la tesis, enfoque híbrido).*

**Notas del presentador (0:40):**
> Como metodología de desarrollo usé RAD, desarrollo rápido de aplicaciones: estructura el proyecto en cuatro fases y valida la interfaz con prototipos antes de construir. Dentro de la construcción, el trabajo se organizó con Kanban, que se adapta a un único desarrollador con poco esfuerzo de gestión.
> Así está organizado el resto del desarrollo: planificación de requerimientos, diseño con el usuario, construcción y transición. Entre diseño y construcción hay un ciclo: las pantallas se ajustan con el personal antes de construirlas.
> * «Ver la matriz de selección» abre la evaluación (tabla de la tesis): Scrum 1,70; XP 1,95; RAD 2,20; Kanban 2,45. Scrum y XP suponen un equipo con roles, y el cliente en sitio de XP no era viable: la clínica está a una hora en bus.
> * «Si Kanban ganó, ¿por qué no lo usó?»: Sí lo usé, en lo que es fuerte: gestionar la construcción. Pero sacó 1 de 3 en validación con prototipos y no define fases, así que no podía estructurar el proyecto solo. Se complementan con RAD.
> * «¿Por qué compara Kanban si no es una metodología?»: La matriz no busca la mejor metodología en abstracto; evalúa qué enfoque cubre las necesidades de este proyecto: un único desarrollador, tiempo acotado y validar con el personal. Compararlo mostró que cubre justo lo que a RAD le falta, la gestión del trabajo.
> * Kanban es un método de gestión del flujo de trabajo (Anderson, 2010): no define fases, roles ni ciclo de vida. RAD sí (Martin, 1991). En la tesis la combinación se llama «enfoque híbrido»: es lo mismo.
> * Cada fase es un enlace a su diapositiva.

---

## Diapositiva 9: Fase 1 · Requerimientos normativos
**04 · Desarrollo · Fase 1 de RAD · Planificación de requerimientos**  
### Requerimientos normativos

* **Normas contrastadas con el flujo (cada una enlaza a su publicación oficial):**
  * **[AM 00115-2021](https://derechoecuador.com/registro-oficial-no378-martes-26-de-enero-de-2021/#gsc.tab=0):** Reglamento para el Manejo de la Historia Clínica Única · Formulario 033 *(Registro Oficial n.º 378, 2021)*
  * **[AM 5216-A](https://www.salud.gob.ec/wp-content/uploads/2016/09/AM-5216-A-Confidencialidad.pdf):** Reglamento para el manejo de información confidencial en el Sistema Nacional de Salud *(Suplemento del Registro Oficial n.º 427, 2015)*
  * **[LOPDP](https://www.registroficial.gob.ec/quinto-suplemento-al-registro-oficial-no-459/):** Ley Orgánica de Protección de Datos Personales *(Quinto Suplemento del Registro Oficial n.º 459, 2021)*
* **Brecha principal · AM 5216-A:** Personal no clínico registraba datos clínicos bajo dictado, sin credenciales ni trazabilidad.
* **El sistema debe:**
  * Dejar que **solo el odontólogo** registre lo clínico, durante la atención
  * **Credenciales únicas** y registro de cada cambio
  * Pedir **aviso de privacidad** en el agente, sin datos clínicos

**Las 7 brechas normativas identificadas (detalle desplegable):**
1. Formulario 033 registrado durante la atención *(AM 00115-2021)*
2. Sin transcripción entre soportes *(AM 5216-A)*
3. **Solo el odontólogo edita los datos clínicos** *(AM 5216-A · principal)*
4. Credenciales únicas y registro de cada cambio *(AM 5216-A)*
5. Antecedentes registrados en el consultorio *(AM 5216-A)*
6. Aviso de privacidad aceptado en el agente *(LOPDP)*
7. Agente limitado a identificación y citas, sin datos clínicos y con cifrado *(LOPDP · AM 5216-A)*

**Notas del presentador (0:30):**
> La primera fase de RAD es la planificación de requerimientos. Además del flujo que mostré al inicio, contrasté el proceso con tres normas: la de historia clínica única, la de información confidencial y la ley de protección de datos. La brecha principal: la secretaria registraba el odontograma bajo dictado, es decir, personal no clínico escribía datos clínicos, sin usuario propio ni registro de cambios.
> Por eso el sistema debe dejar lo clínico solo al odontólogo, con credenciales y trazabilidad, y el agente debe pedir el aviso de privacidad.
> * «Ver las 7 brechas» abre la lista completa, solo si la piden. Detalle en Normativa_Brechas.md.
> * Cada norma es un enlace a su publicación oficial (requiere internet).
> * Registrar una sola vez, en consulta, resuelve a la vez el tiempo y la norma.

---

## Diapositiva 10: Fase 1 · Necesidades de comunicación
**04 · Desarrollo · Fase 1 de RAD · Comunicación con el paciente**  
### Necesidades de comunicación con el paciente

* **Lo que se automatiza** *(Instrumento de fricción · Encuesta)*:
  * **Información inmediata: horarios y precios** *(26 a 50 mensajes diarios; 60,0 % percibe demora)*
  * **Agendar sobre una sola disponibilidad** *(2 cruces de citas al mes)*
  * **Recordatorio para confirmar o cambiar** *(3 a 5 inasistencias semanales; 46,7 % olvidó su cita)*
  * *Lo clínico y los saldos se derivan a recepción*
* **¿Usaría un asistente por WhatsApp para…?** *(Encuesta, $n = 105$ · de acuerdo o totalmente de acuerdo)*:
  * Precios y pagos: **62,9 %**
  * Horarios: **61,9 %**
  * Agendar o reprogramar: **58,1 %**
  * *(Línea de referencia: 50 %)* — Se automatizó lo que superó la mitad. El agente **complementa** a la recepción, no la reemplaza.

**Las 5 necesidades de comunicación identificadas (detalle desplegable):**
1. Información inmediata: horarios y precios *(Automatizar)*
2. Agendar sobre una sola disponibilidad *(Automatizar)*
3. Recordatorio para confirmar o cambiar *(Automatizar)*
4. Convivir con la recepción presencial *(43,8 % agendó su última cita en recepción · misma agenda)*
5. Atención humana para lo clínico y los saldos *(Límite de la LOPDP · derivar)*

**Notas del presentador (0:35):**
> Para las necesidades de comunicación, el instrumento de fricción mostró la carga de la secretaria: entre 26 y 50 mensajes diarios y hasta una hora confirmando citas. La encuesta mostró la percepción de los pacientes.
> Automaticé solo lo que más de la mitad aceptaba: información, agendamiento y recordatorios. Lo clínico y los saldos se derivan a recepción, y el agente usa la misma agenda que la recepción.
> * «Ver las 5 necesidades» abre la lista completa, solo si la piden.

---

## Diapositiva 11: Fase 1 · Planificación de requerimientos
**04 · Desarrollo · Fase 1 de RAD · Planificación de requerimientos**  
### Del diagnóstico a los requerimientos

* **Diagnóstico:** BPMN, entrevistas, encuesta y observación $\rightarrow$ **8** puntos críticos | **7** brechas normativas | **5** necesidades $\rightarrow$ **14 + 6** requerimientos funcionales y no funcionales · MoSCoW: 17 «Debe», 3 «Debería».

* **Requerimientos del Sistema:**
  * **RF01:** Historia clínica digital con todos los campos del Formulario 033, en un único registro durante la atención. *(Debe · principal)*
  * **RF02:** Odontograma digital por pieza y cara; rojo pendiente, azul realizado; solo lo edita el odontólogo. *(Debe)*
  * **RF03:** Catálogo CIE-10 con búsqueda predictiva. *(Debe)*
  * **RF04:** Catálogos de tratamientos y fármacos con posología predefinida. *(Debe)*
  * **RF05:** Receta generada desde los catálogos, con el código CIE-10, imprimible. *(Debe)*
  * **RF06:** Consulta inmediata del historial, incluso de pacientes sin cita. *(Debe)*
  * **RF07:** Agenda centralizada por profesional que impida cruces de citas y sea la única fuente de disponibilidad para recepción, profesionales y agente. *(Debe · principal)*
  * **RF08:** Cobros con abono y saldo por sesión, y comprobante. *(Debe)*

* **Requerimientos del Agente conversacional:**
  * **RF09:** Aviso de privacidad y aceptación explícita en la primera interacción. *(Debe)*
  * **RF10:** Respuesta automática sobre horarios, precios referenciales y formas de pago. *(Debe · principal)*
  * **RF11:** Agendamiento por WhatsApp sobre la agenda centralizada. *(Debe)*
  * **RF12:** Reprogramación por WhatsApp sobre la agenda centralizada. *(Debe)*
  * **RF13:** Derivación a recepción de consultas clínicas, de saldo o no reconocidas. *(Debería)*
  * **RF14:** Recordatorio el día anterior con Confirmar, Cancelar o Reprogramar, sin información clínica. *(Debería)*

* **Requerimientos No funcionales:**
  * **RNF01:** Credenciales únicas y roles: el odontólogo registra lo clínico. *(Debe · principal)*
  * **RNF02:** Trazabilidad: usuario, fecha y hora de cada cambio. *(Debe)*
  * **RNF03:** Minimización de datos en el agente, sin información clínica y cifrado en tránsito. *(Debe · principal)*
  * **RNF04:** Datos bajo control de la clínica, con respaldos automáticos. *(Debe)*
  * **RNF05:** Disponibilidad del sistema en horario y del agente fuera de él. *(Debería)*
  * **RNF06:** Usabilidad: registrar la atención durante la consulta, sin transcripción posterior. *(Debe)*

**Notas del presentador (0:45):**
> Todo el diagnóstico dejó 8 puntos críticos del proceso, 7 brechas normativas y 5 necesidades de comunicación. Eso se tradujo en 14 requerimientos funcionales y 6 no funcionales, priorizados con MoSCoW.
> Los principales, en azul: la historia clínica digital con el Formulario 033 en un único registro, la agenda centralizada sin cruces de citas, la información inmediata por WhatsApp, y en lo no funcional, los roles con credenciales y un agente que no maneja datos clínicos.
> * Los demás se leen pasando el cursor; solo si los piden.
> * MoSCoW: 17 «Debe» y 3 «Debería» (RF13 derivación, RF14 recordatorio, RNF05 disponibilidad).

---

## Diapositiva 12: Fase 2 · Diseño con el usuario
**04 · Desarrollo · Fase 2 de RAD**  
### Diseño con el usuario: del prototipo al sistema

* **Pestaña 1 · Agenda de la secretaria:** citas del día por profesional, en una sola agenda compartida con el agente. *(Prototipo validado con el personal $\rightarrow$ Pantalla implementada)*
* **Pestaña 2 · Atención del odontólogo:** antecedentes, diagnóstico CIE-10 y odontograma durante la consulta. *(Prototipo validado con el personal $\rightarrow$ Pantalla implementada)*
* **Validación:**
  * Mockups revisados con el personal antes de construir
  * Paleta y perfiles por rol aprobados
  * Interfaz web sin instalación

**Notas del presentador (0:35):**
> La segunda fase es el diseño con el usuario. Antes de construir, dibujé prototipos de cada pantalla y los revisé con la secretaria y los odontólogos. A la izquierda está el prototipo; a la derecha, la pantalla final.
> [Cambiar de pestaña] En la atención del odontólogo, el prototipo ya definía el odontograma y los antecedentes en la misma pantalla, que es lo que permite registrar todo durante la consulta.
> * Las imágenes se amplían con un clic.

---

## Diapositiva 13: Fase 2 · Arquitectura
**04 · Desarrollo · Fase 2 de RAD**  
### Arquitectura del sistema y del agente

* **Flujo del Personal:**
  * **Personal** *(secretaria y odontólogos)* $\rightarrow$ **Aplicación web** *(Angular)* $\rightarrow$ **API del sistema** *(Spring Boot · monolito modular)* $\rightarrow$ **PostgreSQL 16** *(regla anticruce de citas)*
* **Flujo del Paciente:**
  * **Paciente** *(desde su teléfono)* $\rightarrow$ **WhatsApp Cloud API** *(webhook verificado)* $\rightarrow$ **Servicio del agente** *(Python · máquina de estados)* $\rightarrow$ **Claude Haiku 5.5** *(servicio externo · solo interpreta el texto libre)*
  * *Conexión:* **API interna: única vía de escritura** (del Servicio del agente hacia la API del sistema).
* **Garantías arquitectónicas:**
  * **Monolito modular:** proporcional a 1 desarrollador y 1 servidor
  * **Agente aislado:** no accede a la base de datos ni a datos clínicos
  * **Una sola agenda:** recepción y agente con las mismas reglas

**Notas del presentador (1:00):**
> En la misma fase se diseñó la arquitectura, que es el segundo objetivo. [CLIC] El personal usa una aplicación web en Angular sobre una API en Spring Boot. La API es un monolito modular: una sola aplicación dividida en módulos, porque es una clínica pequeña con un solo desarrollador y un solo servidor. La regla que impide cruces de citas está en PostgreSQL.
> [CLIC] El paciente escribe por WhatsApp Cloud API a un servicio aparte en Python. Ese servicio no toca la base de datos: todo lo hace por una interfaz interna de la API, que es la única vía de escritura. El modelo de lenguaje solo interpreta el texto.
> [CLIC] Esto da tres garantías: una arquitectura proporcional a la clínica, un agente aislado de los datos clínicos y una sola agenda con las mismas reglas.
> * ¿Dónde está el LLM? Fuera del servidor: Claude Haiku es un servicio externo que el servicio del agente consulta solo cuando llega texto libre. La diapositiva del modelo del agente muestra ese mismo flujo por dentro.
> * El agente sigue el estilo de puertos y adaptadores: se puede cambiar el canal o el modelo sin tocar el núcleo.
> * WhatsApp Cloud API (2,80) frente a un intermediario como Twilio (2,15); librerías no oficiales descartadas por no estar autorizadas por Meta.
> * Webhook expuesto con Caddy y HTTPS (Let's Encrypt).

---

## Diapositiva 14: Fase 2 · Selección del modelo de IA
**04 · Desarrollo · Fase 2 de RAD · Evaluación de modelos de IA**  
### Selección del modelo de lenguaje

* **Total ponderado (1–3):**
  * **Claude Haiku 5.5:** **2,90**
  * GPT-6 Luna: 2,80
  * GPT-OSS 120B (Groq): 2,20
  * Qwen 3.8 Flash: 1,80
* *Filtro 1: salida JSON y pago por uso | ≈ 15 USD al mes*
* **Criterios del segundo filtro:**
  * Comprensión del español informal: **30 %**
  * Validación contra un esquema JSON: **20 %**
  * Datos fuera de jurisdicciones sin garantías: **20 %**
  * Costo mensual: **10 %**
  * Latencia: **10 %**
  * Experiencia del desarrollador: **10 %**
* **Privacidad:** Solo recibe el texto de los últimos mensajes, sin números largos: **nunca** nombre, cédula ni historial clínico.

**Matriz de selección (panel desplegable «Ver la matriz de selección»):**

| Criterio de ponderación | Peso | **Claude Haiku 5.5** | GPT-6 Luna | GPT-OSS 120B | Qwen 3.8 Flash |
|---|---|---|---|---|---|
| Comprensión del español informal: especialidad, día y hora | 30 % | 3 | 3 | 2 | 2 |
| Validación nativa contra un esquema de respuesta | 20 % | 3 | 3 | 2 | 2 |
| Datos fuera de jurisdicciones sin garantías equivalentes | 20 % | 3 | 3 | 3 | 1 |
| Costo mensual estimado | 10 % | 3 | 3 | 2 | 3 |
| Latencia de respuesta | 10 % | 2 | 2 | 3 | 2 |
| Experiencia previa del desarrollador | 10 % | 3 | 2 | 1 | 1 |
| **Total ponderado** | **100 %** | **2,90** | **2,80** | **2,20** | **1,80** |

*Los cuatro superan el primer filtro: respuesta en formato estructurado y pago por uso. Costo estimado: ≈ 15 USD al mes Claude Haiku y GPT-6 Luna, 16 Qwen y 22 GPT-OSS. Con calidad y datos empatados, decidió la experiencia del desarrollador.*

**Notas del presentador (0:45):**
> Para entender el texto libre del paciente evalué cuatro modelos de lenguaje de bajo costo con el mismo método de dos filtros. El primer filtro exige respuesta en formato JSON y pago por uso; los cuatro cumplen.
> En el segundo filtro el mayor peso lo tiene la comprensión del español informal. Claude Haiku 5.5 obtuvo 2,90 y fue el seleccionado. Cuesta unos 15 dólares al mes y solo recibe el texto de los mensajes, nunca datos que identifiquen al paciente.
> * «Ver la matriz de selección» abre la tabla completa de la tesis, criterio por criterio.
> * Empate con GPT-6 Luna en calidad y tratamiento de datos; lo decidió la experiencia del desarrollador.
> * GPT-OSS gana en latencia; Qwen procesa los mensajes en servidores en China.
> * ¿Por qué no un modelo local? Uno de ~7 000 millones de parámetros ocupa ~4 GB de memoria, la mayor parte del servidor.
> * ¿Por qué no Rasa? Requiere entrenar con frases etiquetadas; el LLM reconoce intenciones a partir de instrucciones.

---

## Diapositiva 15: Fase 2 · Modelo del agente
**04 · Desarrollo · Fase 2 de RAD · Modelo propuesto**  
### Agente híbrido: el modelo interpreta, el código decide

* **Dentro del servicio del agente (Python):**
  * **Mensaje** *(webhook de WhatsApp)* $\rightarrow$ **Filtros fijos** *(aviso de privacidad, derivación)*
  * Botón o lista: **directo** $\rightarrow$ **Máquina de estados** *(decide el paso y responde)* $\rightarrow$ **API del sistema** *(agenda, horarios, precios)*
  * Texto libre $\rightarrow$ **Intérprete** *(valida lo que devuelve el modelo)* $\rightarrow$ **Máquina de estados**
* **Fuera del servicio:** **Claude Haiku 5.5** *(servicio externo de IA)*
  * Intérprete $\rightarrow$ modelo: texto, sin números largos
  * Modelo $\rightarrow$ intérprete: intención en formato fijo
* **Ejemplo de interpretación:**
  * *El paciente escribe:* «quisiera una limpieza el jueves en la tarde»
  * *El modelo entiende:* **Agendar** | **Odontología general** | **Jueves** | **Tarde**
  * *El código responde:* busca las horas libres en la API y las ofrece. Si el modelo falla o tarda, muestra el **menú**.

**Notas del presentador (0:55):**
> Este es el modelo del agente. Es híbrido. [CLIC] Cada mensaje llega por el webhook de WhatsApp y pasa por filtros fijos, como el aviso de privacidad. Si el paciente pulsa un botón o elige de una lista, va directo a la máquina de estados, que decide el siguiente paso y consulta la API del sistema.
> [CLIC] Solo cuando escribe texto libre interviene el modelo de lenguaje. El intérprete le envía el texto, el modelo devuelve la intención en un formato fijo, el intérprete la valida y la máquina de estados decide. Por ejemplo, «quisiera una limpieza el jueves en la tarde» se convierte en agendar, odontología general, jueves, tarde.
> * ¿Dónde está el LLM? Fuera del sistema: es un servicio externo (API de Anthropic) que solo consulta el intérprete. No está en el camino de los botones, no accede a la base de datos ni a la API del sistema.
> * Recibe el mensaje actual, los dos anteriores y el paso de la conversación; las secuencias de 7 o más dígitos (cédula, teléfono) se ocultan antes de enviarlas.
> * A mitad de un flujo también se consulta, pero solo para detectar urgencias, consultas clínicas, de saldo o pedido de recepción; lo demás sigue el paso actual. En el paso de la cédula no se consulta.
> * Precios, horarios y fechas los escribe el código, nunca el modelo.

---

## Diapositiva 16: Fase 3 · Construcción
**04 · Desarrollo · Fase 3 de RAD**  
### Construcción

* **16 tareas planificadas + 4 añadidas (clic en cada una para ver qué se hizo):**
  * **0** Base del proyecto: estructura de la API y de la web, base de datos versionada y entorno de pruebas.
  * **1** Identidad: inicio de sesión con token firmado, permisos por rol y contraseñas cifradas.
  * **2** Profesionales y pacientes: registro con validación de cédula y teléfono.
  * **3** Historia clínica y antecedentes, registrados por el odontólogo en el consultorio.
  * **4** Agenda y horarios: horas libres en bloques de 15 min; la base de datos rechaza los cruces.
  * **5** Atención clínica y CIE-10: solo el odontólogo abre la atención; el CIE-10 se busca por código o por texto.
  * **6** Odontograma por pieza y cara, pendiente o realizado, marcado en dos clics.
  * **7** Tratamientos desde el catálogo, con precio base editable; al realizarse marcan el hallazgo.
  * **8** Recetas desde catálogos de fármacos; al emitirse se generan en PDF y ya no se modifican, solo se anulan.
  * **9** Cobros: saldo por sesión y comprobante numerado en PDF; un pago solo se anula con motivo.
  * **10** Auditoría: cada cambio guarda usuario, fecha y hora, consultable por registro.
  * **11** Agente: núcleo, aviso de privacidad, menú y derivación a recepción.
  * **12** Agente: agendar y reprogramar sobre la agenda única.
  * **13** Agente: interpretación del texto libre con el modelo de lenguaje, y urgencias.
  * **14** Agente: recordatorio del día anterior con plantilla aprobada por Meta.
  * **15** Respaldo diario cifrado y exportación abierta de los datos.
  * *Añadidas:* **Formulario 033** (se compone de lo registrado y se imprime en el formato del MSP) | **Director** (usuarios, profesionales, catálogos, estadísticas e historial de cambios) | **Ajustes de pantallas** (pedidos por el personal durante el uso) | **CI/CD** (pruebas, imagen y despliegue en cada cambio)
* **Lo que se hizo en las tareas clave:**
  * **4 · Agenda sin cruces:** horas libres en bloques de 15 min; la base de datos rechaza el cruce
  * **5–6 · Atención y odontograma:** solo el odontólogo registra; CIE-10 y odontograma en una pantalla
  * **+ · Formulario 033:** se compone de lo registrado: ya no se transcribe
  * **11–14 · Agente:** aviso, menú, agendar, texto libre y recordatorios
* **Regla del tablero:** una tarea en curso a la vez; pasa a «Hecho» solo si **supera sus pruebas**
* **Pruebas automatizadas por repositorio:**
  * **52 · API (clases de prueba):** integración con PostgreSQL real y reglas del negocio
  * **18 · Interfaz web (una por pantalla):** cada pantalla del personal
  * **6 · Agente (módulos):** conversaciones completas, sin WhatsApp ni modelo reales
* *Botón «Ver pruebas realizadas» (panel oculto, detalle por repositorio):*
  * **52 · API** (clases de prueba, PostgreSQL real en un contenedor): **Agenda** (rechazo de cruces, horas libres, horarios por profesional, pacientes sin cita y estados de la cita) · **Atención clínica** (solo el odontólogo la abre, búsqueda CIE-10, historia y antecedentes) · **Odontograma** (estado por pieza y cara, hallazgo realizado e índices dentales) · **Recetas y cobros** (catálogo de fármacos, PDF inmodificable, saldo y anulación con motivo) · **Seguridad** (inicio de sesión, permisos por rol, contraseñas y auditoría de cambios) · **Pacientes** (cédula ecuatoriana, teléfono y ficha) · **Servicio para el agente** (disponibilidad, citas, límites y recordatorios) · **Base de datos** (migraciones y exportación de los datos)
  * **18 · Interfaz web** (una por pantalla, 86 casos): **Acceso** (inicio de sesión y cambio de contraseña) · **Recepción** (agenda, horarios, listado, registro y llegada del paciente) · **Consultorio** (tablero del odontólogo, atención, mis atenciones y Formulario 033) · **Catálogos** (fármacos, tratamientos y profesionales) · **Director** (usuarios, estadísticas e historial de cambios) · **Menú** (opciones visibles según el rol)
  * **6 · Agente** (módulos, WhatsApp y modelo simulados): **Mensajes de Meta** (se aceptan solo los que llegan firmados) · **Menú** (aviso de privacidad, aceptación y derivación a recepción) · **Agendar** (conversación completa sobre la agenda única) · **Mis citas** (consultar, reprogramar y cancelar) · **Recordatorios** (confirmar, cancelar o reprogramar desde el mensaje) · **Texto libre** (intención interpretada y urgencias derivadas)
  * Todas se ejecutan en la integración continua antes de cada despliegue.

**Notas del presentador (0:50):**
> La tercera fase es la construcción. Los requerimientos se convirtieron en 16 tareas ordenadas por dependencia, más cuatro añadidas. Las clave: la agenda, donde la base de datos rechaza los cruces; la atención con el odontograma, que solo registra el odontólogo; el Formulario 033, que ahora se compone de lo registrado; y el agente.
> El tablero tenía una regla: una sola tarea en curso, y solo pasa a «Hecho» si supera sus pruebas. Hay 52 clases de prueba en la API, la mayoría de integración contra PostgreSQL; 18 en la interfaz web, una por pantalla; y 6 módulos en el agente, que recorren conversaciones completas.
> * Clic en cualquier tarea muestra qué se hizo. «Ver pruebas realizadas» abre el detalle por repositorio.
> * API: JUnit 5 y Testcontainers (PostgreSQL en contenedor). Ejemplos: AppointmentOverlapIT (anticruce), EncounterFlowIT, OdontogramFlowIT, PrescriptionPdfIT, PaymentFlowIT, AuditLogIT, BotApiIT, BotReminderIT; unitarias: SlotCalculatorTest, AppointmentTransitionsTest, AccountBalanceTest, EcuadorianIdValidatorTest.
> * Web (Angular): un archivo .spec.ts por pantalla, 86 casos.
> * Agente (pytest): test_webhook (firma de Meta), test_menu, test_booking, test_appointments, test_reminders, test_nlu.

---

## Diapositiva 17: Fase 3 · Interfaces principales
**04 · Desarrollo · Fase 3 de RAD · Aplicación web**  
### Interfaces principales

* **Agenda (RF07):** Una sola agenda por profesional; no admite citas superpuestas.
* **Atención y odontograma (RF01–02):** El odontólogo registra antecedentes, diagnóstico y odontograma durante la consulta.
* **Formulario 033 (RF01):** El Formulario 033 se genera desde lo registrado: ya no se transcribe.
* **Receta (RF03–05):** Receta desde catálogos de fármacos, con el código CIE-10, lista para imprimir.
* **Cobros (RF08):** Abono, saldo automático y comprobante en PDF.
* **Auditoría (RNF02):** Cada cambio queda registrado con usuario, fecha y hora.

**Notas del presentador (0:45):**
> Estas son las pantallas principales. La agenda es única para recepción, profesionales y agente, y no admite citas superpuestas. En la atención, el odontólogo registra los antecedentes, el diagnóstico CIE-10 y el odontograma durante la consulta.
> Con eso, el Formulario 033 se genera solo: ya no se transcribe. La receta se arma desde catálogos, el cobro calcula el saldo y emite el comprobante, y el director puede ver quién cambió cada registro y cuándo.
> * Recorra las pestañas con clic; cada imagen se amplía con un clic.
> * Si hay tiempo, tenga la demostración en vivo como respaldo.

---

## Diapositiva 18: Fase 3 · El agente en acción
**04 · Desarrollo · Fase 3 de RAD · Agente conversacional**  
### El agente conversacional en acción

* **Componentes funcionales del agente:**
  1. Aviso de privacidad · 2. Intérprete · 3. Menú · 4. Identificación · 5. Información · 6. Agendamiento · 7. Reprogramación · 8. Recordatorios · 9. Derivación

* **Casos de prueba simulados:**
  * **Caso 1 · Consultar y agendar:**
    * *Paciente:* «Hola, ¿dónde quedan y a qué hora atienden?» $\rightarrow$ *Asistente:* Ofrece lista de horarios $\rightarrow$ *Paciente:* «Horario de atención» $\rightarrow$ *Asistente:* «Dirección: Edificio Cruz Roja, tercer piso, Baños de Agua Santa. Horario de atención: Lunes a sábado 08:00–12:00 y 14:00–20:00» $\rightarrow$ *Paciente:* «y cuánto cuesta una limpieza?» $\rightarrow$ *Asistente:* «Profilaxis (limpieza dental): $25.00...» $\rightarrow$ *Paciente:* «Quisiera agendar una limpieza el jueves en la tarde» $\rightarrow$ *Asistente:* Ofrece horarios libres $\rightarrow$ *Paciente:* «15:00 · Alexandra Alban» $\rightarrow$ *Asistente:* Pide confirmar resumen $\rightarrow$ *Paciente:* «Confirmar» $\rightarrow$ *Asistente:* «Listo, su cita quedó agendada para el jueves 12 de noviembre, 15:00...»
  * **Caso 2 · Consultar horarios:**
    * *Paciente:* «Que horario atiende el doctor daniel?» $\rightarrow$ *Asistente:* «Daniel Tenesaca · del jue 5 al mié 11 de nov. jue 5: 08:00–12:00 · 14:00–20:00...»
  * **Caso 3 · Recordatorio:**
    * *Sistema (tarea programada):* Envía plantilla aprobada por Meta el día anterior $\rightarrow$ *Asistente:* «Hola Edison, le recordamos su cita en Bellidental el lunes 9 de noviembre a las 09:00 con Alexandra Alban...» $\rightarrow$ *Paciente:* «Confirmar» $\rightarrow$ *Asistente:* «¡Gracias! Su cita queda confirmada.»
  * **Caso 4 · Consulta clínica:**
    * *Paciente:* «Me sangra la encía desde la limpieza, ¿es normal?» $\rightarrow$ *Asistente:* «Le atenderá recepción en el horario de atención... Escriba a recepción por su enlace de WhatsApp.»

**Notas del presentador (1:20):**
> Así funciona el agente. [Reproducir] El paciente escribe como lo haría normalmente: pregunta dónde quedan y a qué hora atienden. El intérprete reconoce que pide horarios, y el agente responde con la dirección y el horario, escritos por el código con datos del sistema. Luego pregunta cuánto cuesta una limpieza, y recibe el precio referencial.
> Después escribe «quisiera agendar una limpieza el jueves en la tarde». El agente ya sabe la especialidad, el día y la franja, y ofrece las horas libres. El paciente elige con un botón, que no pasa por el modelo, confirma, y la cita queda en la misma agenda que usa recepción.
> A la derecha se encienden los componentes que actúan en cada mensaje. [Cambiar de caso] Lo mismo ocurre con el recordatorio del día anterior y con las consultas clínicas, que se derivan a recepción.
> * Validado en el servidor con pacientes ficticios y un número dedicado; aún no está habilitado para pacientes reales (falta la cuenta empresarial de WhatsApp y acordar el aviso de privacidad).
> * Si dos pacientes eligen la misma hora, la base de datos rechaza la segunda y el agente ofrece otras.
> * Las flechas del teclado siguen cambiando de diapositiva; use los botones para la simulación.

---

## Diapositiva 19: Fase 4 · Transición
**04 · Desarrollo · Fase 4 de RAD**  
### Transición: despliegue y puesta en marcha

* **Servidor virtual · Docker Compose:**
  * **Caddy · HTTPS** | **Aplicación web** | **API** | **Agente** | **PostgreSQL** | **Respaldo cifrado**
  * *Solo Caddy recibe tráfico de internet; la base de datos, la API y el agente no publican puertos.*
* **Integración y entrega continuas (CI/CD):**
  * Cambio en la rama principal $\rightarrow$ Pruebas $\rightarrow$ Imagen $\rightarrow$ Despliegue por SSH $\rightarrow$ Contenedor sano
  * *Si una prueba falla, no se despliega. Respaldo diario a las 20:30, copia cifrada en Google Drive.*
* **Puesta en marcha:** foto con el personal de la clínica y enlace al diagrama de despliegue (UML).

**Notas del presentador (0:35):**
> La cuarta fase es la transición. El sistema se desplegó en un servidor virtual con Docker Compose: un proxy Caddy con HTTPS, la aplicación web, la API, el agente, PostgreSQL y el respaldo. Solo el proxy recibe tráfico de internet.
> Cada cambio pasa por integración y entrega continuas: si una prueba falla, no se despliega. Luego el sistema se puso en marcha con el personal de la clínica.
> * Antes de actualizar la API se respalda la base; para volver atrás se despliega la etiqueta anterior.
> * El director descarga una exportación abierta (ZIP con un CSV por tabla).

---

## Diapositiva 20: Así fluye ahora
**05 · Resultados · el proceso implementado**  
### Ahora el dato se registra una vez, en la consulta

**Secuencia de la animación interactiva (Después):**
1. Un paciente llega a su consulta…
2. El odontólogo registra **una sola vez**, durante la consulta.
3. El Formulario 033, la receta y el cobro **salen de ese registro**.
4. La hoja de cálculo y la transcripción **ya no hacen falta**.
5. La agenda es única, y el **agente** trabaja sobre ella.
6. **Un solo registro**, con acceso por rol y el historial de cada cambio.

* **Nodos del flujo centralizado:**
  * **Sistema Bellidental:** un registro · acceso por rol · historial
  * **Paciente:** en consulta o por WhatsApp
  * **Atención digital:** el odontólogo registra en consulta
  * **Formulario 033:** se compone de la atención
  * **Hoja de cálculo:** ya no se usa
  * **Receta:** desde catálogos, con CIE-10
  * **Cobro y comprobante:** abono y saldo por sesión
  * **Agente en WhatsApp:** informa, agenda y recuerda
  * **Agenda única:** recepción, odontólogos y agente

**Notas del presentador (0:30):**
> Vuelvo al dibujo del inicio. Ahora el odontólogo registra una sola vez, durante la consulta. De ese registro salen el Formulario 033, la receta y el cobro; la hoja de cálculo ya no hace falta. Y el agente trabaja sobre la misma agenda que la recepción.

---

## Diapositiva 21: Resultado del objetivo 3
**05 · Resultados · Objetivo específico 3 · evaluación**  
### Tiempo de gestión administrativa (TGA) por paciente

* **Pretest:** **13,63** min por ciclo de atención *(Papel, Excel y Google Calendar)*
* **Postest:** **9,75** min por ciclo de atención *(Con el sistema centralizado)*
* **Variación:** **−28,5 %** | **−3,88 min por paciente** *($n = 78$ ciclos por fase)*

**Notas del presentador (0:45):**
> El tercer objetivo era implementar y evaluar. Antes del sistema, la gestión administrativa tomaba 13,63 minutos por paciente. Con el sistema, 9,75. Es una reducción de 3,88 minutos, un 28,5 %.
> La reducción viene de eliminar la gestión documental diferida: la Etapa 2 pasó de 7,33 minutos a cero. El registro en consulta toma algo más, porque ahora se hace completo y una sola vez.
> * 78 ciclos por fase, pacientes distintos, en jornadas de alta afluencia (postest: 27, 29 y 31 de octubre de 2026).
> * El análisis es descriptivo: comparación de promedios con variables de control.

---

## Diapositiva 22: Carga diaria y variables de control
**05 · Resultados · Objetivo específico 3 · evaluación**  
### Carga diaria y condiciones comparables

* **Minutos por jornada de 26 atenciones:**
  * **Pretest:** 164 min *(Etapa 1 · en la atención)* + 190 min *(Etapa 2 · diferida)* = **354 min**
  * **Postest:** 253 min *(Etapa 1 · en la atención)* + 0 min *(Etapa 2 · diferida)* = **253 min**
  * **354 $\rightarrow$ 253** min de gestión al día
  * **190** min diarios de transcripción eliminados

* **Variables de control · mediana en minutos:**

| Variable | Pretest | Postest |
| :--- | :---: | :---: |
| Espera previa | 6 | 6 |
| Retraso de la cita | 8 | 7 |
| Duración clínica | 40 | 36,5 |

* *Valores similares en ambas fases: las mediciones se hicieron en condiciones comparables, y registrar durante la consulta no alargó la atención clínica.*

**Notas del presentador (0:35):**
> Llevado a una jornada de 26 atenciones, la gestión administrativa pasa de unos 354 a 253 minutos diarios, y desaparecen los 190 minutos que la secretaria dedicaba a transcribir.
> A la derecha, las variables de control: la espera previa, el retraso y la duración clínica fueron similares en ambas fases. Eso indica que las dos mediciones se hicieron en condiciones comparables y que registrar durante la consulta no alargó la atención.
> * Aun si la Etapa 2 fuera la mitad de lo medido, el pretest (9,97 min) seguiría siendo mayor que el postest.
> * Rangos intercuartílicos, pre y post: espera [5–7,75] y [5–7]; retraso [6–9] y [6–9]; duración clínica [24,25–54] y [30,25–42,5].

---

## Diapositiva 23: Conclusiones
**06 · Conclusiones**  
### Conclusiones

* **01** El problema era el **registro**, no la velocidad: cada atención se escribía tres veces.
* **02** El agente **híbrido** y la regla anticruce dieron **una sola agenda**, sin exponer datos clínicos al modelo.
* **03** Centralizar el flujo redujo el tiempo por paciente de 13,63 a 9,75 min: **−28,5 %**.

**Notas del presentador (0:45):**
> Cierro con tres conclusiones, una por objetivo. [CLIC] Primera: el problema era el registro, no la velocidad. [CLIC] Segunda: la arquitectura híbrida permitió una sola agenda para recepción y agente sin exponer datos clínicos al modelo. [CLIC] Tercera: centralizar el flujo redujo el tiempo de gestión administrativa por paciente en un 28,5 %, con las variables de control estables.
> * Responde la pregunta de investigación: la centralización redujo el TGA, al eliminar el registro duplicado, y aportó trazabilidad (usuario, fecha y hora de cada cambio).

---

## Diapositiva 24: Recomendaciones y trabajo futuro
**06 · Conclusiones**  
### Recomendaciones y trabajo futuro

* **Habilitar:** El agente para pacientes, con la cuenta empresarial de WhatsApp y el aviso de privacidad acordado con la clínica.
* **Mantener:** El registro único en consulta; verificar los respaldos y revisar el historial de cambios.
* **Investigar:** El efecto del agente en el tiempo de respuesta y las inasistencias; centros con varias sedes.

**Notas del presentador (0:25):**
> Recomiendo a la clínica habilitar el agente para los pacientes una vez configurada la cuenta empresarial y acordado el aviso de privacidad, y mantener el registro único en consulta. Como trabajo futuro, medir el efecto del agente en el tiempo de respuesta y las inasistencias, y adaptar el sistema a centros con varias sedes.
> * Para proyectos similares con un solo desarrollador: RAD con prototipos y mantener el diseño híbrido del agente.

---

## Diapositiva 25: Gracias
### Gracias
**Preguntas del tribunal**  
Edison Javier Fiallos Barros · Carrera de Software  
*Accesos rápidos:* Resultados | Requerimientos | Agente en acción | Arquitectura | Muestra

**Notas del presentador:**
> Muchas gracias. Quedo atento a sus preguntas.
> * Los botones llevan a las diapositivas más consultadas en las preguntas.
> * Agradezca al tribunal, al tutor y al Centro Odontológico Bellidental.
