# Tabla periódica del futuro: datos del estudio

[English](README.md) · [Leer el estudio](https://thisissymbiosis.co/es/estudio) · [Diccionario de datos](DICCIONARIO.md) · [Límites conocidos](LIMITES.md)

¿Cuántas de 90 tecnologías estarán en uso a gran escala de aquí a 2100? En 2050, entre 20 y 57. Los datos permiten decir cuántas. No permiten decir cuáles.

Este repositorio contiene los datos de esa respuesta, para que puedas comprobarlos, usarlos o decirnos en qué fallan. **Ningún experto de fuera ha revisado todavía el estudio.** Por eso están aquí.

## Por dónde empezar

- **Para echar un vistazo:** abre [el Excel](excel/tabla-periodica-del-futuro.xlsx). Tiene todas las tablas.
- **Para trabajar con los datos:** usa los CSV de [`data/es`](data/es). Las mismas tablas están en inglés en [`data/en`](data/en).
- **Para comprobar nuestras cifras:** ejecuta `python3 check.py`. Vuelve a calcular los resultados a partir de las tablas y no hay que instalar nada.

## Qué contiene

| Tabla | Filas | Contenido |
| --- | --- | --- |
| [`tecnologias`](data/es/tecnologias.csv) | 90 | Opciones, márgenes y fechas |
| [`articulos`](data/es/articulos.csv) | 280 | Los artículos científicos, cuánto se leyó de cada uno, qué tomamos y cuál es su límite principal |
| [`casos_del_pasado`](data/es/casos_del_pasado.csv) | 149 | Tecnologías del pasado, también las que fracasaron, con la predicción de cada una y lo que pasó de verdad |
| [`hipotesis`](data/es/hipotesis.csv) | 6 | Umbrales fijados antes de la prueba, y resultados |
| [`cuantas_por_anio`](data/es/cuantas_por_anio.csv) | 74 | Cuántas estarán en uso, año a año |
| [`oficios`](data/es/oficios.csv), [`tareas`](data/es/tareas.csv) | 39 oficios | Qué parte de sus tareas podría hacer una máquina |

Hay diez más, explicadas en el [diccionario](DICCIONARIO.md).

## Qué salió en la prueba

Cuatro hipótesis aprobaron y dos suspendieron.

| Hipótesis | Resultado | |
| --- | --- | --- |
| Los intervalos son honestos | 147 de 149 | Aprobada |
| El modelo mejora una regla simple | La diferencia puede ser casualidad | **Suspendida** |
| Distingue lo que llega de lo que no | 0,57, cuando 0,50 es cara o cruz | **Suspendida** |
| Los plazos cambian por sector | Una mejora pequeña que puede ser casualidad | Aprobada |
| Reproduce el presente desde el pasado | 5 de 5 | Aprobada |
| El modelo de oficios mide algo real | 0,58 frente al índice de la OIT | Aprobada |

## Dinos en qué falla

[Abre un aviso](../../issues/new/choose). Los más útiles señalan una fila y dan una fuente: una fecha equivocada, un artículo mal leído, un caso del pasado que no debería estar. Contestaremos en público, corregiremos lo que haga falta y lo anotaremos en el [registro de cambios](CHANGELOG.md). Lee antes [cómo funcionan las aportaciones](CONTRIBUTING.md#español).

También puedes escribir a carmonpa@pm.me.

## Qué no contiene

- **Los artículos.** Son de sus autores y editoriales. Aquí tienes la referencia, el enlace y nuestras notas.
- **El protocolo de investigación y el programa que hace las predicciones.** Contamos los pasos [en la web](https://thisissymbiosis.co/es/metodo), pero no publicamos el protocolo completo. Por eso puedes comprobar los resultados, pero no repetir el estudio entero desde aquí.
- **Los 40 casos con los que se ajustó el modelo.** Solo se publican los 149 del examen.

## Cómo usarlo

**Gratis para uso no comercial.** Puedes copiar, cambiar y compartir los datos con la licencia [Creative Commons Atribución-NoComercial 4.0](LICENSE), si citas la fuente y dices qué has cambiado. Son bienvenidos la investigación, la enseñanza, el periodismo y los proyectos personales que no busquen ganar dinero.

**El uso comercial necesita una licencia nuestra.** Por ejemplo, vender los datos, incluirlos en un producto o servicio de pago o usarlos en un trabajo cobrado para un cliente. [Qué significa y cómo pedirla](COMMERCIAL.md#español).

© 2026 Symbiosis. Todos los demás derechos reservados, incluidos los de base de datos.

> Symbiosis (2026). *Tabla periódica del futuro: datos del estudio*. Versión 1.0.0. thisissymbiosis.co/es/estudio

Si citas una cifra, cita también su margen.

Las tareas de los oficios están adaptadas de [O\*NET](https://www.onetcenter.org/database.html), del Departamento de Trabajo de Estados Unidos (USDOL/ETA), con licencia CC BY 4.0. O\*NET® es una marca de USDOL/ETA. También usan la clasificación [ESCO](https://esco.ec.europa.eu/) de la Comisión Europea. Las hemos resumido, unido y traducido. Nuestras condiciones no limitan lo que puedes hacer con la base de datos O\*NET y la clasificación ESCO originales. Ni USDOL/ETA ni la Comisión Europea han aprobado, respaldado o probado estos cambios.

Hecho con una IA de Anthropic y dirigido por una persona. Es una investigación, no un consejo médico, legal ni de inversión.
