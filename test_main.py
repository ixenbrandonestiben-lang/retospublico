import unittest

from main import calcular_calorias


class CalculadoraCaloriasTests(unittest.TestCase):
    def test_calculates_calories_using_four_four_nine_rule(self):
        self.assertEqual(calcular_calorias(10, 20, 5), 165)

    def test_zero_macronutrients_are_valid(self):
        self.assertEqual(calcular_calorias(0, 0, 0), 0)

    def test_rejects_negative_non_numeric_and_non_finite_values(self):
        for valores in [(-1, 2, 3), ("x", 2, 3), (1, float("inf"), 3)]:
            with self.subTest(valores=valores), self.assertRaises(ValueError):
                calcular_calorias(*valores)


if __name__ == "__main__":
    unittest.main()
