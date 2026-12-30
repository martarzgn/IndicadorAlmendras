from datetime import date, datetime
from decimal import Decimal
from html.parser import HTMLParser

from indicador_almendras.variedad import Variedad


class TablaLonja(HTMLParser):
    def __init__(self, pagina: str):
        super().__init__()
        self.filas = []
        self._en_celda = False
        self.feed(pagina)

    def handle_starttag(self, tag, attrs):
        if tag == "tr":
            self.filas.append([])
        elif tag in ("td", "th"):
            self.filas[-1].append("")
            self._en_celda = True

    def handle_endtag(self, tag):
        if tag in ("td", "th"):
            self._en_celda = False

    def handle_data(self, data):
        if self._en_celda:
            self.filas[-1][-1] += data.strip()


def leer_precios(pagina: str) -> dict[Variedad, dict[date, Decimal | None]]:
    filas = TablaLonja(pagina).filas
    cabecera = next(fila for fila in filas if "Fecha" in fila)
    precios = {}
    for variedad in Variedad:
        columna = cabecera.index(variedad.name.capitalize())
        precios[variedad] = {
            _fecha(fila[0]): _precio(fila[columna]) for fila in filas if fila != cabecera
        }
    return precios


def _fecha(texto: str) -> date:
    return datetime.strptime(texto, "%d/%m/%Y").date()


def _precio(texto: str) -> Decimal | None:
    return None if texto == "–" else Decimal(texto)
