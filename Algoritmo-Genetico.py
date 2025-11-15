# Escamilla Lazcano Saúl - Grupo 5BV1 - Tarea 1 - Generación de población inicial
import random
import math


# 1. Cálculo de longitud de bits con la formula dada en clase
def calcular_longitud_bits(lim_inf, lim_sup, precision):
    """L = int[log2((ls - li) * 10^precisión) + 0.9]"""
    rango = lim_sup - lim_inf
    L = int(math.log2(rango * (10 ** precision)) + 0.9)
    return L


# 2. Generación de población inicial binaria
def generar_poblacion_inicial(tam_poblacion, limites, precision):
    """tam_poblacion: número de individuos en la población
        limites: lista de tuplas con límites para cada variable [(min_x, max_x), (min_y, max_y)]
        precision: número de decimales de precisión
        poblacion: lista de individuos o cadenas binarias
        longitudes_bits: lista con longitud en bits para cada variable"""
    longitudes_bits = []
    for lim_inf, lim_sup in limites:
        L = calcular_longitud_bits(lim_inf, lim_sup, precision)
        longitudes_bits.append(L)
    longitud_total = sum(longitudes_bits)
    poblacion = []
    for _ in range(tam_poblacion):
        individuo = ''.join(str(random.randint(0, 1)) for _ in range(longitud_total))
        poblacion.append(individuo)
    return poblacion, longitudes_bits


# 3. Decodificación de binario a valores reales con la fórmula de clase
def decodificar_individuo(individuo, longitudes_bits, limites):
    """:x_real = li + [x_entero × (ls - li)] / (2^L - 1) """
    valores_reales = []
    inicio = 0
    for i, (lim_inf, lim_sup) in enumerate(limites):
        fin = inicio + longitudes_bits[i]
        segmento_binario = individuo[inicio:fin]
        valor_entero = int(segmento_binario, 2)
        x_real = lim_inf + (valor_entero * (lim_sup - lim_inf)) / (2 ** longitudes_bits[i] - 1)
        valores_reales.append(x_real)
        inicio = fin
    return valores_reales


# 4. Función objetivo (para minimización)
def funcion_objetivo(x, y):
    """Función objetivo: f(x,y) = x^2 + 2y - 3"""
    return x ** 2 + 2 * y - 3


# 5. Evaluar toda la población
def evaluar_poblacion(poblacion, longitudes_bits, limites):
    """Evalúa todos los individuos de la población en la función objetivo"""
    resultados = []
    for individuo in poblacion:
        valores_reales = decodificar_individuo(individuo, longitudes_bits, limites)
        x, y = valores_reales
        aptitud = funcion_objetivo(x, y)
        resultados.append((individuo, valores_reales, aptitud))
    return resultados


# 6. Encontrar el mejor individuo (para minimización)
def encontrar_mejor_individuo(resultados):
    """Encuentra el individuo con mejor aptitud (menor valor para minimización)"""
    return min(resultados, key=lambda x: x[2])


# Programa principal
def main():
    tam_poblacion = 10  # cambie el valor de la poblacion si quiere
    limites = [(-4, 4), (-4, 8)]
    precision = 4

    print("=== ALGORITMO GENÉTICO -SAUL ESCAMILLA LAZCANO ===")
    print("Función objetivo: f(x,y) = x² + 2y - 3")
    print(f"Límites: x ∈ [{limites[0][0]}, {limites[0][1]}], y ∈ [{limites[1][0]}, {limites[1][1]}]")
    print(f"Precisión: {precision} decimales")
    print(f"Tamaño de población: {tam_poblacion} individuos\n")

    # 1. Generar población inicial binaria
    print("=== 1. GENERACIÓN DE POBLACIÓN INICIAL BINARIA ===")
    poblacion, longitudes_bits = generar_poblacion_inicial(tam_poblacion, limites, precision)
    print(f"Longitud en bits por variable: x = {longitudes_bits[0]} bits, y = {longitudes_bits[1]} bits")
    print(f"Longitud total del cromosoma: {sum(longitudes_bits)} bits")
    print("\nPoblación generada:")
    for i, individuo in enumerate(poblacion):
        print(f"Individuo {i + 1}: {individuo}")

    # 2. Decodificar y evaluar población
    print("\n=== 2. DECODIFICACIÓN Y EVALUACIÓN ===")
    resultados = evaluar_poblacion(poblacion, longitudes_bits, limites)
    print("Resultados de la evaluación:")
    print("Ind | x (real)   | y (real)   | f(x,y)     | Individuo (binario)")
    print("-" * 75)
    for i, (individuo, valores, aptitud) in enumerate(resultados):
        x, y = valores
        print(f"{i + 1:3} | {x:10.4f} | {y:10.4f} | {aptitud:10.4f} | {individuo}")

    # 3. Seleccionar mejor individuo
    print("\n=== 3. MEJOR INDIVIDUO DE LA POBLACIÓN ===")
    mejor_individuo, mejores_valores, mejor_aptitud = encontrar_mejor_individuo(resultados)
    x_mejor, y_mejor = mejores_valores

    # Encontrar el número del individuo en la población
    numero_mejor_individuo = poblacion.index(mejor_individuo) + 1

    print(f"Mejor individuo encontrado:")
    print(f"• Nombre: Individuo {numero_mejor_individuo}")
    print(f"• Código binario: {mejor_individuo}")
    print(f"• Valores reales: x = {x_mejor:.4f}, y = {y_mejor:.4f}")
    print(f"• Valor de la función: f(x,y) = {mejor_aptitud:.4f}")
    print(f"• Tipo de optimización: Minimización")

    # Resumen estadístico (solo mejor y peor aptitud)
    print("\n=== RESUMEN ESTADÍSTICO ===")
    aptitudes = [resultado[2] for resultado in resultados]
    print(f"Mejor aptitud (mínimo): {min(aptitudes):.4f}")
    print(f"Peor aptitud (máximo): {max(aptitudes):.4f}")


if __name__ == "__main__":
    main()