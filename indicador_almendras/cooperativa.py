from dataclasses import dataclass, field
from datetime import date
from decimal import Decimal

from indicador_almendras.campania import Campania
from indicador_almendras.decision import Decision
from indicador_almendras.variedad import Variedad

UMBRAL_VENTA = Decimal("0.95")


class SinPreciosAnterioresError(Exception):
    def __init__(self, dia: date):
        super().__init__(f"Ninguna campaña anterior tiene precio publicado hasta el {dia:%d/%m}")
        self.dia = dia


@dataclass(eq=False)
class Cooperativa:
    precios: dict[Variedad, dict[date, Decimal | None]] = field(default_factory=dict)
    campanias: set[Campania] = field(default_factory=set)

    def decidir(self, campania: Campania, dia: date) -> Decision:
        notas = []
        for anterior in self.campanias:
            if anterior.es_anterior_a(campania):
                nota = self._nota(anterior, anterior.dia_equivalente(dia, campania))
                if nota is not None:
                    notas.append(nota)
        if not notas:
            raise SinPreciosAnterioresError(dia)
        media = sum(notas) / len(notas)
        return Decision.VENDER if media >= UMBRAL_VENTA else Decision.ESPERAR

    def _nota(self, campania: Campania, dia: date) -> Decimal | None:
        publicados = {
            fecha: precio
            for fecha, precio in self.precios.get(campania.variedad, {}).items()
            if precio is not None and campania.inicio <= fecha <= campania.plazo
        }
        hasta_el_dia = [fecha for fecha in publicados if fecha <= dia]
        if not hasta_el_dia:
            return None
        ultima = max(hasta_el_dia)
        mas_alto = max(precio for fecha, precio in publicados.items() if fecha >= ultima)
        return publicados[ultima] / mas_alto
