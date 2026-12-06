# Fase 5 - Reabastecimiento de inventario

Solución del **problema 3** de la Fase 5 del curso **Fundamentos de Programación (213022)** de la Universidad Nacional Abierta y a Distancia (UNAD).

## Descripción

El programa utiliza una matriz con cinco computadores portátiles. Para cada artículo compara el stock actual con el stock mínimo requerido y calcula la cantidad exacta que se debe solicitar.

La regla aplicada es:

- Si el stock actual es menor que el stock mínimo, la cantidad por pedir es la diferencia entre ambos valores.
- Si el stock actual es igual o mayor que el stock mínimo, la cantidad por pedir es cero.

## Estructuras utilizadas

- Lista de listas para representar la matriz de inventario.
- Función para calcular la cantidad por pedir.
- Condicional `if/else`.
- Ciclo `for` para recorrer los artículos.

## Ejecución

1. Tener Python 3 instalado.
2. Descargar el archivo `Fase5_Problema3_EmirsonRacero.py`.
3. Ejecutar el archivo desde un editor de Python o mediante la terminal:

```bash
python Fase5_Problema3_EmirsonRacero.py
```

## Nota

Los valores de stock utilizados son datos simulados con fines académicos.
