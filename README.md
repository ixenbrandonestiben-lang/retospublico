# Calculadora nutricional

Programa de consola que estima las calorías de un alimento a partir de sus gramos de proteína, carbohidratos y grasa. Usa los factores generales de 4 kcal/g para proteína y carbohidratos y 9 kcal/g para grasa.

## Requisitos

- Python 3.8 o posterior.
- No requiere dependencias externas.

## Ejecución

```bash
python3 main.py
```

Ingresa el nombre del alimento y las cantidades en gramos. Se aceptan valores iguales o mayores que cero; las entradas inválidas se informan sin bloquear el programa.

## Pruebas

```bash
python3 -m unittest -v
```

El resultado es una estimación basada únicamente en esos tres macronutrientes y puede diferir del etiquetado nutricional del producto.
