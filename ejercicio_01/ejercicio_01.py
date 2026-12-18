"""
Ejercicio 1. Potencia recursiva

Implementa una función que calcule una potencia mediante multiplicaciones y
llamadas recursivas. Recibe una base numérica y un exponente entero no
negativo.

    def potencia(base, exponente):
        pass

En este ejercicio, cualquier base elevada a cero devuelve 1, incluido
potencia(0, 0).

Ejemplos

    potencia(2, 4)    # 16
    potencia(5, 0)    # 1
    potencia(-2, 3)   # -8
    potencia(0, 5)    # 0

Restricciones

- No utilices ciclos.
- No utilices  ni pow().
- La solución debe ser recursiva.
"""


def potencia(base, exponente):
    if exponente == 0:
        return 1
    if base == 0:
        return 0
    if base == 1:
        return 1

    return base * potencia(base, exponente - 1)



# ---------------------------------------------------------------------
# Preguntas de análisis (responde debajo de cada pregunta)
# ---------------------------------------------------------------------
# 1. ¿Cuál es el caso base?
# El caso base es exponente == 0 -> retorna 1 (primero para cubrir potencia(0, 0)).
#
# 2. ¿Qué argumento cambia en cada llamada?
# Solo exponente (exponente - 1); base se mantiene igual.
#
# 3. ¿Qué operación queda pendiente mientras se resuelve la llamada recursiva?
# La multiplicación: base * potencia(base, exponente - 1).
#
# 4. Escribe las llamadas y los retornos de potencia(3, 3).
# Llamadas: p(3,3) -> p(3,2) -> p(3,1) -> p(3,0)
# Retornos: p(3,0)=1 -> p(3,1)=3*1=3 -> p(3,2)=3*3=9 -> p(3,3)=3*9=27
#

if __name__ == "__main__":
    print(potencia(2, 4))    # 16
    print(potencia(5, 0))    # 1
    print(potencia(-2, 3))   # -8
    print(potencia(0, 5))    # 0
