# Normativa y brechas: guía de estudio para la defensa

En la diapositiva 11 solo aparecen las cuatro normas y la brecha principal. El botón «Ver las 7 brechas» abre la lista completa, por si el tribunal la pide. Este documento reúne lo necesario para responder. Fuente: tesis, apartado «Análisis normativo» del objetivo 1 (`results-ob1.tex`).

## 1. Las normas, en una línea cada una

| Norma | Qué regula | Por qué afecta a Bellidental |
|---|---|---|
| **AM 00115-2021**: Reglamento para el Manejo de la Historia Clínica Única | La historia clínica en papel y en formato electrónico, con igual valor. El formulario de odontología es el **033**. | El 033 se llenaba después, transcribiendo la ficha rápida (PC1). Eso expone la historia a errores (PC2). |
| **LOS, art. 7, lit. f**: Ley Orgánica de Salud | Derecho del paciente a una historia clínica precisa y completa. | La transcripción compromete ese derecho. |
| **AM 0009-2017**: Reglamento de la Historia Clínica Electrónica | Firma electrónica del profesional (art. 3). Principios de integridad, confidencialidad, exactitud, no repudio y disponibilidad (art. 7). | Rige de forma complementaria porque no fue derogado. Mientras no haya firma electrónica, admite **credenciales únicas por usuario** (Disposición Transitoria 2.ª). El Excel no tenía ni firma ni credenciales. La clínica se amparaba en la Transitoria 1.ª, el registro manual para quien no tiene sistema. |
| **AM 5216-A**: Reglamento de Información Confidencial en el Sistema Nacional de Salud | Qué documentos son confidenciales y quién puede manejarlos. | La ficha rápida, el 033 y el Excel son confidenciales (art. 7). |
| **LOPDP**: Ley Orgánica de Protección de Datos Personales | Los datos de salud son categoría especial. «Tratamiento» incluye recolectar, registrar, consultar y comunicar. | Agendar o recordar una cita por WhatsApp ya es tratar datos personales (nombre, teléfono, fecha). |

## 2. Las siete brechas (BN)

| N.º | Implicación para el sistema | Base legal | Punto crítico relacionado |
|---|---|---|---|
| BN1 | Registro único del Formulario 033 **durante la atención** | AM 00115-2021; LOS art. 7 lit. f | PC1, PC2 |
| BN2 | Eliminar la **transcripción entre soportes** | AM 5216-A art. 3 (preservar la información al migrar de soporte) | PC1 |
| **BN3** | **Datos clínicos editables solo por el odontólogo** *(brecha principal)* | AM 5216-A arts. 14 y 27 | PC3 |
| BN4 | **Credenciales únicas y trazabilidad** de quién crea o modifica cada registro | AM 0009-2017 art. 7 y Trans. 2.ª; AM 5216-A arts. 8 y 15 | — |
| BN5 | Antecedentes registrados **en el consultorio**, no en recepción | AM 5216-A arts. 24 y 25 (entorno privado) | PC5 |
| BN6 | **Aviso de privacidad** con aceptación explícita en el agente | LOPDP art. 31; derecho a la información | — |
| BN7 | Agente limitado a **identificación y datos de la cita**, sin información clínica y con cifrado en tránsito | LOPDP art. 10 lit. j; AM 5216-A art. 27 | — |

### Detalle del AM 5216-A, el que más preguntan

- **Art. 3, integridad entre soportes.** El triple registro suponía dos migraciones manuales de papel a 033 y a Excel. Allí aparecían los errores del odontograma.
- **Arts. 14 y 27, personal autorizado.** Solo la cadena sanitaria maneja la historia clínica. Recepción solo accede a datos de identificación. En la clínica, la secretaria registraba el odontograma bajo dictado y transcribía la historia completa.
- **Art. 38, separar datos.** Los datos clínicos deben ir separados de los de identificación, y el Excel los mezclaba.
- **Arts. 8 y 15, acceso y trazabilidad.** Exigen claves personales y saber quién usó la historia. El Excel no lo permitía.
- **Arts. 24 y 25, privacidad.** La información de salud se trata en un entorno privado. Los antecedentes se pedían en recepción, en voz alta.

## 3. La frase para responder

> La brecha principal es que la información clínica se registraba en un soporte provisional y luego la pasaba a los registros oficiales personal no clínico, sin control de acceso. Esa brecha coincide con el mayor consumo de tiempo (PC1). Por eso registrar una sola vez, durante la atención y a cargo del odontólogo, resuelve a la vez el tiempo y la norma.

## 4. Cómo responde el sistema a cada brecha

| Brecha | Requerimiento | Dónde se ve en la presentación |
|---|---|---|
| BN1, BN2, BN5 | RF01, historia clínica digital con el 033 en un único registro | Interfaces: «Atención y odontograma» y «Formulario 033» |
| BN3 | RF02, odontograma editable solo por el odontólogo; RNF01, roles | Interfaces; arquitectura (acceso por rol) |
| BN4 | RNF01, credenciales; RNF02, trazabilidad | Interfaces: «Auditoría» |
| BN6 | RF09, aviso de privacidad | Simulación: componente «Aviso de privacidad» |
| BN7 | RNF03, minimización de datos; RF13, derivación | Selección del modelo («solo recibe el texto»); simulación, caso «Consulta clínica» |

## 5. Preguntas probables

- **¿Por qué el agente no pide consentimiento expreso para datos de salud?** El art. 31 de la LOPDP exceptúa el tratamiento necesario para prestar servicios de salud bajo secreto profesional. Pero el agente opera sobre una plataforma de un tercero (Meta), así que muestra un **aviso de privacidad** y pide aceptarlo (BN6).
- **¿El modelo de lenguaje ve datos clínicos?** No. Recibe solo el texto del mensaje, nunca nombre, cédula ni historial. Las secuencias largas de dígitos se enmascaran antes de enviarlas. Lo clínico se deriva a recepción (BN7).
- **¿Por qué no se automatizan las consultas clínicas o de saldos?** Exceden los datos permitidos al agente (AM 5216-A art. 27). Además, la LOPDP limita las decisiones basadas solo en valoraciones automatizadas.
- **¿Hay firma electrónica?** No. Se aplica la Disposición Transitoria 2.ª del AM 0009-2017: credenciales únicas por usuario mientras no exista firma electrónica. La firma queda como mejora futura.
- **¿Por qué cuatro normas si la tesis habla de tres marcos?** Los tres marcos son: historia clínica (AM 00115-2021 y AM 0009-2017), información confidencial (AM 5216-A) y protección de datos (LOPDP). En la diapositiva, las dos normas de historia clínica aparecen por separado.

## 6. Referencias rápidas a puntos críticos (PC) y necesidades (N)

- **PC1** Triple registro (7,33 min por atención; 190 min por jornada) · **PC2** Odontograma manuscrito mal interpretado · **PC3** Odontograma registrado por la secretaria · **PC4** Receta y CIE-10 a mano · **PC5** Antecedentes tomados en recepción · **PC6** Historial no disponible de inmediato · **PC7** Agenda con canales paralelos (2 cruces en el último mes) · **PC8** Secretaria polifuncional (26 a 50 mensajes diarios).
- **N1** Información inmediata (60,0 % percibe demora) · **N2** Agendar sobre una sola disponibilidad (50,5 % no halló horario con facilidad) · **N3** Recordatorio (3 a 5 inasistencias semanales; 46,7 % olvidó su cita; 53,3 % cree que un recordatorio le habría ayudado) · **N4** Convivir con la recepción (43,8 % agendó allí) · **N5** Atención humana para lo clínico y los saldos (límite de BN7 y de la LOPDP).
