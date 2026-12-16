from dataclasses import dataclass
from datetime import date

from indicador_almendras.variedad import Variedad


@dataclass(frozen=True)
class Campania:
    variedad: Variedad
    inicio: date
    plazo: date

    def es_anterior_a(self, otra: "Campania") -> bool:
        return self.variedad == otra.variedad and self.plazo < otra.inicio

    def dia_equivalente(self, dia: date, otra: "Campania") -> date:
        return self.inicio + (dia - otra.inicio)
