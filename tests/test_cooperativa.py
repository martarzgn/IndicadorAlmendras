import csv
import unittest
from datetime import date
from decimal import Decimal
from pathlib import Path

from indicador_almendras.campania import Campania
from indicador_almendras.cooperativa import Cooperativa, SinPreciosAnterioresError
from indicador_almendras.decision import Decision
from indicador_almendras.variedad import Variedad

PRECIOS_COMUNA = Path(__file__).parent / "datos" / "precios_comuna.csv"
CAMPANIA_2026 = Campania(Variedad.COMUNA, date(2026, 9, 1), date(2026, 11, 30))


def cooperativa_con_precios_de_la_lonja() -> Cooperativa:
    with PRECIOS_COMUNA.open() as fichero:
        precios = {
            date.fromisoformat(fila["fecha"]): Decimal(fila["precio"])
            for fila in csv.DictReader(fichero)
        }
    campanias = {
        Campania(Variedad.COMUNA, date(anio, 9, 1), date(anio, 11, 30))
        for anio in range(2021, 2027)
    }
    return Cooperativa(precios={Variedad.COMUNA: precios}, campanias=campanias)


class TestDecidir(unittest.TestCase):
    def setUp(self):
        self.cooperativa = cooperativa_con_precios_de_la_lonja()

    def test_vende_si_otros_anios_estaba_cerca_del_mas_alto(self):
        decision = self.cooperativa.decidir(CAMPANIA_2026, date(2026, 11, 5))
        self.assertEqual(decision, Decision.VENDER)

    def test_espera_si_otros_anios_subio_despues(self):
        decision = self.cooperativa.decidir(CAMPANIA_2026, date(2026, 9, 3))
        self.assertEqual(decision, Decision.ESPERAR)

    def test_falla_si_ninguna_campania_anterior_tiene_precio(self):
        with self.assertRaises(SinPreciosAnterioresError):
            self.cooperativa.decidir(CAMPANIA_2026, date(2026, 9, 1))

    def test_espera_si_el_precio_de_este_anio_sigue_subiendo(self):
        campania_2023 = Campania(Variedad.COMUNA, date(2023, 9, 1), date(2023, 11, 30))
        decision = self.cooperativa.decidir(campania_2023, date(2023, 9, 21))
        self.assertEqual(decision, Decision.ESPERAR)