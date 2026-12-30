from dataclasses import dataclass
from datetime import date

from indicador_almendras.variedad import Variedad


@dataclass(frozen=True)
class Campania:
    variedad: Variedad
    inicio: date
    plazo: date

    def hace(self, anios: int) -> "Campania":
        return Campania(
            self.variedad,
            self.inicio.replace(year=self.inicio.year - anios),
            self.plazo.replace(year=self.plazo.year - anios),
        )

    def dia_equivalente(self, dia: date, otra: "Campania") -> date:
        return self.inicio + (dia - otra.inicio)
