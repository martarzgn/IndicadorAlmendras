from datetime import date
from decimal import Decimal

from indicador_almendras.campania import Campania
from indicador_almendras.decision import Decision
from indicador_almendras.lonja import leer_precios
from indicador_almendras.variedad import Variedad

UMBRAL_VENTA = Decimal("0.93")


class SinPreciosAnterioresError(Exception):
    def __init__(self, dia: date):
        super().__init__(f"Ninguna campaña anterior tiene precio publicado hasta el {dia:%d/%m}")
        self.dia = dia


class Cooperativa:
    def __init__(self, pagina_lonja: str):
        self.precios = leer_precios(pagina_lonja)

    def decidir(self, campania: Campania, dia: date) -> Decision:
        notas = []
        for anterior in self._campanias_anteriores(campania):
            nota = self._nota(anterior, anterior.dia_equivalente(dia, campania))
            if nota is not None:
                notas.append(nota)
        if not notas:
            raise SinPreciosAnterioresError(dia)
        media = sum(notas) / len(notas)
        if not self._hay_precio(campania.variedad, dia):
            return Decision.ESPERAR
        if media >= UMBRAL_VENTA and self._ha_dejado_de_subir(campania, dia):
            return Decision.VENDER
        return Decision.ESPERAR

    def _campanias_anteriores(self, campania: Campania) -> list[Campania]:
        primer_precio = min(self.precios[campania.variedad])
        anios_con_precios = campania.inicio.year - primer_precio.year
        return [campania.hace(anios) for anios in range(1, anios_con_precios + 1)]

    def _hay_precio(self, variedad: Variedad, dia: date) -> bool:
        publicados = self.precios.get(variedad, {})
        hasta_el_dia = [fecha for fecha in publicados if fecha <= dia]
        return bool(hasta_el_dia) and publicados[max(hasta_el_dia)] is not None

    def _ha_dejado_de_subir(self, campania: Campania, dia: date) -> bool:
        publicados = self._publicados(campania)
        ultimas = sorted(fecha for fecha in publicados if fecha <= dia)[-2:]
        if len(ultimas) < 2:
            return False
        anterior, ultima = ultimas
        return publicados[ultima] <= publicados[anterior]

    def _nota(self, campania: Campania, dia: date) -> Decimal | None:
        publicados = self._publicados(campania)
        hasta_el_dia = [fecha for fecha in publicados if fecha <= dia]
        if not hasta_el_dia:
            return None
        ultima = max(hasta_el_dia)
        mas_alto = max(precio for fecha, precio in publicados.items() if fecha >= ultima)
        return publicados[ultima] / mas_alto

    def _publicados(self, campania: Campania) -> dict[date, Decimal]:
        return {
            fecha: precio
            for fecha, precio in self.precios.get(campania.variedad, {}).items()
            if precio is not None and campania.inicio <= fecha <= campania.plazo
        }
