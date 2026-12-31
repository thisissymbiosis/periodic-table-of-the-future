# Diccionario de datos

Todas las tablas y todas las columnas. Una celda vacía significa que no hay dato, no que valga cero.

## tecnologias

Las 90 tecnologías, con opciones, márgenes y fechas.

| Columna | Significado |
| --- | --- |
| `simbolo` | Identificador corto, el mismo en todas las tablas |
| `nombre` | Tecnología |
| `sector` | Uno de los diez sectores |
| `estado` | desplegada: ya en uso a gran escala, comprobada, no predicha. proyectada: las fechas salen del modelo histórico. especulativa: nunca demostrada, sin base histórica, las cifras son un juicio |
| `anio_origen` | Año de la primera demostración. Vacío si no la hay |
| `p_2035` | Opciones (%) de estar en uso a gran escala en 2035 |
| `p_2050` | Lo mismo, en 2050 |
| `p_2075` | Lo mismo, en 2075 |
| `p_2100` | Lo mismo, en 2100 |
| `anio_min_80` | Si llega: inicio del margen del 80 % |
| `anio_max_80` | Final del margen del 80 % |
| `anio_min_95` | Inicio del margen del 95 %. Solo proyectadas |
| `anio_max_95` | Final del margen del 95 %. Solo proyectadas |
| `madurez_tecnica` | De 1 a 9. Es un juicio basado en los artículos |
| `mercado_miles_millones_usd` | Tamaño del mercado, en miles de millones de dólares |
| `mercado_anio` | Año de esa cifra |
| `mercado_que_mide` | Qué abarca la cifra |
| `mercado_confianza` | alta, media o baja |
| `depende_de` | Símbolos de los que depende |
| `descripcion` | Qué es |
| `hoy` | Cómo está hoy |
| `freno` | Qué la frena |
| `senal` | Qué indicaría que se adelanta |

## articulos

Los artículos científicos de cada tecnología.

| Columna | Significado |
| --- | --- |
| `tecnologia` | Símbolo |
| `papel` | Para qué se usa el artículo |
| `titulo` | Título |
| `autores` | Autores |
| `anio` | Año |
| `revista` | Revista o repositorio |
| `doi` | DOI |
| `arxiv` | Identificador de arXiv |
| `url` | Enlace, si no hay DOI |
| `lectura` | Cuánto se leyó: entero, parte, solo resumen, solo ficha |
| `revision_por_pares` | 1 sí, 0 no |
| `hallazgo` | Qué tomamos de él, con nuestras palabras |
| `limitacion` | Su límite principal |
| `correccion_publicada` | Corrección de la revista, si la hay |

## otras_fuentes

Noticias, informes y páginas oficiales.

| Columna | Significado |
| --- | --- |
| `se_usa_en` | tecnología, factor o sector |
| `id` | Símbolo o nombre |
| `titulo` | Título |
| `url` | Enlace |
| `fecha` | Fecha |
| `solo_titular` | 1: solo se vio el titular |

## casos_del_pasado

149 tecnologías del pasado con las que se examinó el modelo.

| Columna | Significado |
| --- | --- |
| `id` | Número de caso |
| `nombre` | Tecnología del pasado |
| `sector` | Sector |
| `anio_origen` | Primera demostración documentada |
| `anio_llegada` | Uso rutinario y comercial, con el 20 % o más del máximo de su mercado principal. Vacío si no ha llegado |
| `resultado` | llegó, fracasó (sin venta ni desarrollo en 20 años) o pendiente |
| `min_95` | Intervalo del modelo para el año de llegada, si llega, hecho con lo que se sabía en el año de origen |
| `min_80` | Lo mismo, 80 % |
| `max_80` | Lo mismo, 80 % |
| `max_95` | Lo mismo, 95 % |
| `p_llegada_2026` | Opciones, según el modelo, de haber llegado en 2026 (de 0 a 1) |
| `dentro_95` | 1 si se cumple la predicción completa del 95 %. Incluye «después de 2026 o nunca» |
| `dentro_95_si_llego` | 1 si el año real cae dentro, solo para lo que llegó |
| `fechado` | Cómo se fijaron las fechas |

## fuentes_de_los_casos

De dónde sale cada fecha del pasado.

| Columna | Significado |
| --- | --- |
| `id_caso` | Número de caso |
| `titulo` | Título |
| `url` | Enlace |

## hipotesis

Las seis hipótesis, con umbral y resultado.

| Columna | Significado |
| --- | --- |
| `id` | Hipótesis |
| `afirmacion` | Qué se afirmaba |
| `regla` | Umbral, fijado antes de la prueba |
| `resultado` | Resultado |
| `aprobada` | 1 sí, 0 no |

## cuantas_por_anio

Cuántas de las 90 estarán en uso, de 2027 a 2100.

| Columna | Significado |
| --- | --- |
| `anio` | Año |
| `min_95` | Cuántas de las 90 están en uso: extremo inferior, 95 % |
| `min_80` | Extremo inferior, 80 % |
| `central` | Valor central |
| `max_80` | Extremo superior, 80 % |
| `max_95` | Extremo superior, 95 % |

## presente_desde_el_pasado

El modelo situado en cinco años del pasado.

| Columna | Significado |
| --- | --- |
| `desde` | El modelo solo sabe lo que se sabía entonces |
| `demostradas` | Tecnologías ya demostradas |
| `en_uso_2026` | En uso de verdad en 2026 |
| `min_95` | Predicción, extremo inferior |
| `central` | Predicción, valor central |
| `max_95` | Predicción, extremo superior |

## escenario_ia_general_2032

Qué pasaría si la IA general llegara en 2032.

| Columna | Significado |
| --- | --- |
| `simbolo` | Símbolo |
| `anio` | Año |
| `p` | Opciones (%) de uso a gran escala si la IA general llegara en 2032. Es un supuesto, no una previsión |

## sectores

Los diez sectores.

| Columna | Significado |
| --- | --- |
| `sector` | Sector |
| `hoy` | Cómo está |
| `tendencia` | Hacia dónde va |
| `riesgo` | Qué puede salir mal |

## factores

28 factores que aceleran o frenan.

| Columna | Significado |
| --- | --- |
| `simbolo` | Símbolo |
| `nombre` | Factor |
| `efecto` | acelera o frena |
| `fuerza` | De 1 a 10, juicio |
| `efecto_ia` | Inteligencia artificial, de 0 a 5, juicio |
| `efecto_co` | Computación, de 0 a 5, juicio |
| `efecto_sa` | Medicina y longevidad, de 0 a 5, juicio |
| `efecto_bi` | Biotecnología y neuro, de 0 a 5, juicio |
| `efecto_es` | Espacio, de 0 a 5, juicio |
| `efecto_ma` | Materiales y fabricación, de 0 a 5, juicio |
| `efecto_en` | Energía, de 0 a 5, juicio |
| `efecto_ro` | Robótica y movilidad, de 0 a 5, juicio |
| `efecto_cl` | Clima, agua y alimentos, de 0 a 5, juicio |
| `efecto_di` | Sociedad digital, de 0 a 5, juicio |
| `cuando` | Cuándo pesa más |
| `descripcion` | Qué es |
| `hoy` | Cómo está hoy |
| `senal` | Qué vigilar |

## combinaciones

29 hipótesis sobre varias tecnologías a la vez.

| Columna | Significado |
| --- | --- |
| `id` | Identificador |
| `nombre` | Combinación |
| `tecnologias` | Símbolos que deben llegar todos |
| `p_antes_2100` | Opciones (%) antes de 2100 |
| `anio_min` | Si ocurre: inicio del margen |
| `anio_max` | Final del margen |
| `ultima` | La que marca la fecha |
| `hipotesis` | Qué pasaría. No tiene fuente propia |
| `implicacion` | Qué implicaría |

## oficios

39 oficios, de 2027 a 2100.

| Columna | Significado |
| --- | --- |
| `id` | Identificador |
| `nombre` | Oficio |
| `anio` | Año |
| `parte_automatizable` | Parte media (%) de sus tareas que podría hacer una máquina. Mide lo posible, no despidos |
| `min_80` | Extremo inferior, 80 % |
| `max_80` | Extremo superior, 80 % |

## oficios_y_oit

Nuestras cifras de oficios junto al índice de la OIT.

| Columna | Significado |
| --- | --- |
| `oficio` | Oficio |
| `parte_automatizable_2035` | Nuestra parte media (%) en 2035 |
| `exposicion_oit` | Exposición a la IA generativa, documento de trabajo 140 de la OIT (2025), de 0 a 1 |

## tareas

Las tareas de cada oficio.

| Columna | Significado |
| --- | --- |
| `id_oficio` | Identificador del oficio |
| `tarea` | Tarea, adaptada de O*NET y ESCO |
| `peso` | Parte (%) del oficio |
| `podria_hacer_maquina` | Cuánto de la tarea (%) podría hacer una máquina si llegan sus tecnologías. Juicio |
| `tecnologias` | Símbolos que necesita |

## oficios_posibles

49 oficios que podrían nacer.

| Columna | Significado |
| --- | --- |
| `id` | Identificador |
| `nombre` | Oficio hipotético |
| `tecnologias` | Símbolos de los que depende |
| `p_2035` | Opciones (%) de que la tecnología esté en 2035. No son las del oficio |
| `p_2050` | Lo mismo, 2050 |
| `p_2100` | Lo mismo, 2100 |
| `descripcion` | Qué haría |
| `por_que` | Por qué podría nacer |

## lecturas_de_apoyo

Otros estudios e informes leídos.

| Columna | Significado |
| --- | --- |
| `tema` | Tema |
| `referencia` | Referencia |
| `url` | Enlace |
| `lectura` | Cuánto se leyó |
| `hallazgo` | Qué tomamos |
| `limitacion` | Su límite principal |
