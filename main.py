import math


def calcular_calorias(proteina_g, carbohidratos_g, grasa_g):
    gramos = [float(proteina_g), float(carbohidratos_g), float(grasa_g)]
    if any(not math.isfinite(valor) or valor < 0 for valor in gramos):
        raise ValueError("Los macronutrientes deben ser cantidades finitas no negativas.")
    proteina, carbohidratos, grasa = gramos
    return proteina * 4 + carbohidratos * 4 + grasa * 9


def main(input_fn=input, print_fn=print):
    print_fn("Calculadora de calorías por macronutrientes")
    nombre = input_fn("Nombre del alimento: ").strip()
    if not nombre:
        print_fn("El nombre del alimento no puede estar vacío.")
        return

    try:
        proteina = input_fn("Proteína (g): ")
        carbohidratos = input_fn("Carbohidratos (g): ")
        grasa = input_fn("Grasa (g): ")
        calorias = calcular_calorias(proteina, carbohidratos, grasa)
    except ValueError as error:
        print_fn(f"Error: {error}")
        return

    print_fn(f"{nombre}: {calorias:.2f} kcal")


if __name__ == "__main__":
    main()
