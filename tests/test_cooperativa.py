from datetime import date
from decimal import Decimal
from pathlib import Path

import pytest
from pyassert import assert_that

from indicador_almendras.campania import Campania
from indicador_almendras.cooperativa import Cooperativa, SinPreciosAnterioresError
from indicador_almendras.decision import Decision
from indicador_almendras.variedad import Variedad

PAGINA_LONJA = Path(__file__).parent / "datos" / "lonja_albacete.html"

def campania_comuna(anio: int) -> Campania:
    return Campania(Variedad.COMUNA, date(anio, 9, 1), date(anio + 1, 8, 31))


def cooperativa_con_precios_de_la_lonja() -> Cooperativa:
    return Cooperativa(PAGINA_LONJA.read_text(encoding="utf-8"))


@pytest.mark.parametrize("variedad, precio", [
    (Variedad.COMUNA, Decimal("5.35")),
    (Variedad.GUARA, Decimal("5.45")),
])
def test_cada_variedad_tiene_su_precio(variedad, precio):
    precios = cooperativa_con_precios_de_la_lonja().precios[variedad]
    assert_that(precios[date(2026, 11, 5)]).is_equal_to(precio)


def test_vende_si_otros_anios_estaba_cerca_del_mas_alto():
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2023), date(2023, 11, 2))
    assert_that(decision).is_equal_to(Decision.VENDER)


def test_espera_si_otros_anios_subio_despues():
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2026), date(2026, 11, 5))
    assert_that(decision).is_equal_to(Decision.ESPERAR)


def test_falla_si_ninguna_campania_anterior_tiene_precio():
    with pytest.raises(SinPreciosAnterioresError):
        cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2026), date(2026, 9, 1))


def test_espera_si_el_precio_de_este_anio_sigue_subiendo():
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2023), date(2024, 2, 22))
    assert_that(decision).is_equal_to(Decision.ESPERAR)


def test_espera_si_la_lonja_no_ha_dado_precio():
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2023), date(2024, 8, 8))
    assert_that(decision).is_equal_to(Decision.ESPERAR)

def test_mi_tio_vende_segun_los_precios_de_la_guara():
    campania_guara = Campania(Variedad.GUARA, date(2023, 9, 1), date(2024, 8, 31))
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_guara, date(2023, 9, 21))
    assert_that(decision).is_equal_to(Decision.VENDER)

def test_espera_si_solo_hay_un_precio_de_este_anio():
    decision = cooperativa_con_precios_de_la_lonja().decidir(campania_comuna(2023), date(2023, 9, 7))
    assert_that(decision).is_equal_to(Decision.ESPERAR)