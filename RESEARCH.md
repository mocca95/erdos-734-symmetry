# Investigación del problema 734 de Erdős

## Estado del 23 de diciembre de 2026

He elegido el [problema 734](https://www.erdosproblems.com/734) de Erdős [Er81, p. 35]. Para cada entero suficientemente grande n, se pide una familia de bloques propios sobre n puntos que cubra cada par exactamente una vez, con a lo sumo C√n bloques de cada tamaño para una misma constante absoluta C. Se pueden descartar los bloques de tamaño inferior a dos. Escribo F(n) para el mínimo de la mayor multiplicidad entre tales diseños sin imponer la cota. Una sucesión de ejemplos finitos, por sí sola, no demuestra el enunciado.

## Fuentes y selección

- [Tablero](https://erdosproblemaday.com/board?lean=0&state=open) y [base de teorth](https://github.com/teorth/erdosproblems/blob/main/data/problems.yaml), consultados el 23 de diciembre. El registro 734 indica open, sin solución Lean. Se contrastó el [enunciado del tablero](https://erdosproblemaday.com/problem/734) con el de Bloom.
- Descartados el 848 por [Li](https://github.com/crabsatellite/erdos-848-squarefree-product), el 617 por el [manuscrito general](https://hexagonmath.org/pdf/2612.03219v1) y el 272 por las soluciones anunciadas que recoge [su ficha](https://erdosproblemaday.com/problem/272). No se certifica aquí la corrección de esos trabajos.
- [Informe de julio](https://erdosproblemaday.com/report/734), [Davis y Codex, síntesis y bibliografía](https://itsdavis.com/solved-conjectures/results/erdos-block-size-multiplicity/proof/), [Kawane](https://doi.org/10.5281/zenodo.25365165), [DavidDiazMerino](https://erdosproblemaday.com/submission/the4cp). Cotas localizadas de orden √n por abajo y n^(3/4) por arriba. La constante inferior asintótica conocida llega al menos a 3. La tabla exacta localizada llega hasta n = 19.
- La búsqueda incluyó los términos Erdős 734, pairwise balanced designs, multiplicity, block sizes y Erdős–Purdy. No se encontró una solución general convincente.

## Vías

1. Recortar planos proyectivos densos falla por la identidad de varianza de las intersecciones, que fuerza una multiplicidad de orden al menos n^(3/4).
2. Explorar un diseño por traslaciones en una coordenada. Sobre m columnas y un grupo G de orden q comparable a m, dar palabras parciales cuyos valores en cada par de columnas produzcan cada diferencia exactamente una vez. Trasladar las palabras y añadir las columnas. La distribución de los tamaños de los soportes debe evitar concentraciones.
3. En paralelo con el análisis matemático, contrastar restricciones de incidencia en órdenes pequeños y en el extremo de la cota inferior.

Primer paso propuesto. Estudiar las colisiones de una familia cuadrática en característica dos y los perfiles que permiten los recuentos de pares.

## Comprobación de precedentes y cambio de estrategia

La [versión 2 de Koch](https://doi.org/10.5281/zenodo.25134586) contiene la cota 3√n − 2√6 n^(1/4) + 16/3 − O(n^(−1/4)) y un argumento de intersecciones ponderadas que ya cubre la idea de optimizar el extremo superior de la lista de tamaños. Su suplemento, sección 8, da |Aut| ≤ n^(1/2+o(1)) y O(√n) para C < √14.

Para el ansatz binario con bloques trasladados de la forma y = (x+a)^3 + b en característica dos, una matriz densa de soportes seleccionados (a,x) contiene, por Hales–Jewett de densidad con alfabeto de cuatro letras, un cuadrado (a,x), (a+d,x), (a,x+d), (a+d,x+d) con d no nulo. Las dos diferencias coinciden y se repite un par al trasladar. Esto obstruye esa parametrización con bloques distintos, sin excluir otros diseños.

Segunda línea de investigación. Para una órbita de puntos de longitud s y una de bloques de longitud m, el número de incidencias es sr = mj. La estimación de la varianza para la traza j, combinada con la naturaleza entera de r, puede restringir los órdenes de los estabilizadores de bloques. Investigar si se puede retirar la pérdida subpolinómica del teorema de Koch.

## Experimentos reproducibles

En el modelo binario se identifica el grupo aditivo de un cuerpo de orden Q = 2^m con los vectores de m bits. Para un par de columnas x, y distintas, el valor de (x+a)^3 + (y+a)^3 se repite exactamente en las filas a y a+x+y. En efecto, cambiar a por a+z altera el valor en (x+y)z(x+y+z). Se intentó elegir un soporte por fila para tomar exactamente una copia de cada diferencia disponible. Es una condición sobre una capa, insuficiente por sí sola para el problema. En la observación anterior se usa [Hales–Jewett de densidad](https://arxiv.org/abs/0910.3926), codificando cada par de bits como una letra y tomando d como el indicador de las posiciones variables.

Para un solo soporte hay una prueba elemental más fuerte. Si una columna x falta en dos filas a y b, la pareja x, x+a+b falla en esas dos filas. Por tanto cada columna puede faltar a lo sumo una vez. Dos columnas aparecen juntas en al menos Q−2 filas, aunque deberían hacerlo en Q/2, imposible para Q>4. El programa enumera los soportes para Q = 2, 4 y 8, exigiendo que la fila inicial tenga tamaño mínimo, lo que se puede conseguir trasladando los índices. Encuentra 3, 8 y 0 matrices respectivamente. No se afirma que estas matrices den diseños.

Con Python 3.10 o posterior, ejecutar `python3 check.py` y comparar con [checks.txt](checks.txt). Se recorren todas las colecciones de bloques mayores que dos sin repetir ningún par y se completan los pares restantes. Se identifican diseños por todas las permutaciones de puntos. Hay 8.778 diseños etiquetados y 39 clases entre n = 3 y 7. Los mínimos de la multiplicidad son 3, 3, 4, 4 y 6. Se probaron también tres recortes de planos afines con subgrupos de traslaciones y dos controles negativos. Se comprueban identidades e inecuaciones finitas con enteros y fracciones, sin extrapolarlas.

## Resultado parcial y revisión

El [manuscrito](output/pdf/symmetry.pdf) obtiene |Aut| = O_C(√n) para toda constante fija C, si cada tamaño aparece a lo sumo C√n veces. La mejora sobre Koch afecta al rango C ≥ √14. La aportación propuesta es acotar la suma truncada de estabilizadores de puntos, redondear las medias por órbitas y extraer un factor simple imposible si |Aut|/√n crece sin cota. Se usan resultados clásicos de grupos finitos y la clasificación de los grupos simples. Los lemas y las referencias precisas están en [el original LaTeX](symmetry.tex). No se localizó esta extensión en la búsqueda por autor, problema, automorphisms y block-size multiplicity. Esto no establece prioridad.

Un segundo agente de Codex (GPT-6) recibió el manuscrito para buscar contraejemplos y fallos sin conocer el dictamen del primer agente. Revisó las identidades de incidencia, el redondeo, la divisibilidad en la serie de composición y la uniformidad de los argumentos en grupos de Lie. No encontró una objeción matemática invalidante. Se corrigieron los títulos de Gyárfás y de Niemeyer–Praeger, se hizo explícito el dominio positivo del lema 7 y se detallaron el cociente de subgrupos y la estimación uniforme del lema 6. No quedan objeciones internas pendientes. Falta revisión matemática externa.

## Límite del resultado y siguiente paso

El argumento necesita que h = |Aut|/√n tienda a infinito. Si h permanece acotado, el redondeo no exige un número creciente de órdenes distintos y se pierde la contradicción. La prueba no da un límite para diseños sin simetrías ni decide la existencia para todo n suficientemente grande. Se remite como resultado parcial.

Siguiente paso matemático concreto. En un arreglo de q columnas con q puntos por columna y traslaciones verticales, buscar familias de palabras parciales con exactamente una copia de cada diferencia para cada par de columnas, permitiendo varios soportes por parámetro fuera del modelo cúbico. Una obstrucción en ese modelo tampoco decidiría por sí sola el caso de grupos triviales.

## Publicación y envío

El [repositorio público](https://github.com/mocca95/erdos-734-symmetry) contiene la [versión sometida a revisión interna y corregida](https://github.com/mocca95/erdos-734-symmetry/tree/ccfe613bf995f5fe2a33f796b9ed96ca2a1749da). Se comprobó la identidad binaria del PDF público y el PDF local. El 23 de diciembre de 2026 se intentó el envío por [el formulario](https://erdosproblemaday.com/submit) en la categoría de resultado parcial. El sitio indicó que había agotado su cupo diario. No se recibió confirmación de admisión ni veredicto. Queda pendiente el envío cuando vuelva a haber cupo.
