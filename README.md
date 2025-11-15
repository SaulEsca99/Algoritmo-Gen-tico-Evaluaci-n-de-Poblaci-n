# Algoritmo Genético - Tarea 1: Generación y Evaluación de Población

**Autor:** Escamilla Lazcano Saúl
**Grupo:** 5BV1

[![Python](https://img.shields.io/badge/Python-3.x-blue.svg)](https://www.python.org/)
[![Libraries](https://img.shields.io/badge/Librerías-Stdlib%20(math,%20random)-green.svg)](https://docs.python.org/3/)

## 🎯 Descripción del Proyecto

Este script de Python implementa la **primera fase de un Algoritmo Genético (AG)**: la generación de una población inicial y su evaluación. Fue desarrollado como parte de la Tarea 1 y demuestra los siguientes pasos fundamentales:

1.  **Cálculo de Longitud de Bits:** Determina cuántos bits se necesitan para representar cada variable (cromosoma) según su rango y la precisión deseada.
2.  **Generación de Población:** Crea una población de individuos (`N`) con codificación binaria aleatoria.
3.  **Decodificación:** Convierte los individuos binarios (genotipo) a sus valores reales (fenotipo).
4.  **Evaluación:** Calcula la aptitud de cada individuo en la función objetivo.
5.  **Selección:** Identifica al mejor individuo de la población (en este caso, buscando la minimización).

## 📈 Función Objetivo

El objetivo del algoritmo es **minimizar** la siguiente función:

**`f(x,y) = x² + 2y - 3`**

### Restricciones
* **x** ∈ `[-4, 4]`
* **y** ∈ `[-4, 8]`
* **Precisión:** `4` decimales

## ⚙️ Conceptos Clave Implementados

Este programa aplica las fórmulas y métodos fundamentales de la codificación de AG vistas en clase:

### 1. Cálculo de Longitud de Bits (L)
Se utiliza la fórmula de clase para determinar el número de bits (`L`) requerido para cada variable:

`L = int[log2((ls - li) * 10^precisión) + 0.9]`

Donde:
* `ls`: Límite superior de la variable.
* `li`: Límite inferior de la variable.
* `precisión`: Número de decimales requeridos.

### 2. Decodificación Binario a Real
Para convertir el segmento binario de un individuo (`valor_entero`) a su valor real (`x_real`), se aplica la fórmula de mapeo lineal:

`x_real = li + [valor_entero × (ls - li)] / (2^L - 1)`

## 🚀 Cómo Ejecutar

Este script no requiere bibliotecas externas, solo Python 3.

1.  Abre una terminal en la carpeta del proyecto.
2.  Ejecuta el script:
    ```bash
    python tu_script.py
    ```
    *(Reemplaza `tu_script.py` con el nombre de tu archivo)*

3.  (Opcional) Puedes cambiar el tamaño de la población modificando la variable `tam_poblacion` dentro de la función `main()`:
    ```python
    # Programa principal
    def main():
        tam_poblacion = 10  # <--- Cambia este valor
    ```

## 📊 Ejemplo de Salida

Al ejecutar el script, se mostrará un resumen de la generación, la evaluación de cada individuo y el mejor resultado encontrado en esa población inicial.

```
=== ALGORITMO GENÉTICO -SAUL ESCAMILLA LAZCANO ===
Función objetivo: f(x,y) = x² + 2y - 3
Límites: x ∈ [-4, 4], y ∈ [-4, 8]
Precisión: 4 decimales
Tamaño de población: 10 individuos

=== 1. GENERACIÓN DE POBLACIÓN INICIAL BINARIA ===
Longitud en bits por variable: x = 17 bits, y = 17 bits
Longitud total del cromosoma: 34 bits

Población generada:
Individuo 1: 0101011010110101101101011010110101
Individuo 2: 1010110101101011010110101101011010
...

=== 2. DECODIFICACIÓN Y EVALUACIÓN ===
Resultados de la evaluación:
Ind | x (real)   | y (real)   | f(x,y)     | Individuo (binario)
---------------------------------------------------------------------------
  1 |    -1.1234 |     1.4567 |    -0.1234 | 0101011010110101101101011010110101
  2 |     1.2345 |     2.5678 |     3.6589 | 1010110101101011010110101101011010
...

=== 3. MEJOR INDIVIDUO DE LA POBLACIÓN ===
Mejor individuo encontrado:
• Nombre: Individuo 1
• Código binario: 0101011010110101101101011010110101
• Valores reales: x = -1.1234, y = 1.4567
• Valor de la función: f(x,y) = -0.1234
• Tipo de optimización: Minimización

=== RESUMEN ESTADÍSTICO ===
Mejor aptitud (mínimo): -0.1234
Peor aptitud (máximo): 15.6789
```

## 📋 Dependencias

* **Python 3.x**
* No se requieren bibliotecas externas. Solo se utilizan los módulos `random` y `math` de la biblioteca estándar.
