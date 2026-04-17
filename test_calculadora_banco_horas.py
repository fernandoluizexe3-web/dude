import unittest

from calculadora_banco_horas import (
    calcular_dia,
    calcular_periodo,
    minutos_para_hhmm,
    parse_hhmm,
)


class TestCalculadoraBancoHoras(unittest.TestCase):
    def test_parse_hhmm(self):
        self.assertEqual(parse_hhmm("08:30"), 510)

    def test_parse_hhmm_invalido(self):
        with self.assertRaises(ValueError):
            parse_hhmm("8h30")

    def test_calcular_dia_saldo_positivo(self):
        res = calcular_dia("08:00", "18:00", "01:00", "08:00")
        self.assertEqual(res.trabalhado_min, 540)
        self.assertEqual(res.saldo_min, 60)

    def test_calcular_dia_saldo_negativo(self):
        res = calcular_dia("09:00", "17:00", "01:00", "08:00")
        self.assertEqual(res.saldo_min, -60)

    def test_calcular_periodo(self):
        self.assertEqual(calcular_periodo([60, -30, 15]), 45)

    def test_minutos_para_hhmm(self):
        self.assertEqual(minutos_para_hhmm(75), "01:15")
        self.assertEqual(minutos_para_hhmm(-75, com_sinal=True), "-01:15")


if __name__ == "__main__":
    unittest.main()
