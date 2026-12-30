# Herramientas de test

Todo se mide en mi ordenador con Ubuntu 24.04.4 LTS.


## Test framework

### Criterios
- Cuantas menos líneas de relleno haya que escribir para el mismo test, mejor. Cuento como relleno lo que pide la herramienta y no habla de la almendra (clases, self, setUp...). Al añadir el sexto test tuve que escribir otra vez def test_..., self. y assertEqual solo para cambiar un número de la fecha.

### Búsqueda de opciones

He buscado en la documentación de Python [`unittest`](https://docs.python.org/3/library/unittest.html), en PyPI: búsquedas por [`test framework`](https://pypi.org/search/?q=test+framework) y [`unit testing`](https://pypi.org/search/?q=unit+testing), y en  GitHub: temas [`testing-framework`](https://github.com/topics/testing-framework?l=python) y [`test-framework`](https://github.com/topics/test-framework?l=python) filtrados por Python.

### Opciones
He escrito el mismo test con cada uno, siempre con las aserciones de pyassert ([captura](../../../img/frameworks.png)). Las líneas que llevan las fechas no las cuento, porque hablan del problema.

- [`unittest`](https://docs.python.org/3/library/unittest.html): 4 líneas de relleno (`import unittest`, `class TestSinPrecio(unittest.TestCase):`, `def test_espera(self):` y `with self.subTest(dia=dia):`).
- [`pytest`](https://pypi.org/project/pytest/): 2 líneas de relleno (`import pytest` y `def test_espera_sin_precio(dia):`).
- [`slash`](https://pypi.org/project/slash/): 2 líneas de relleno (`import slash` y `def test_espera_sin_precio(dia):`).
- [`ward`](https://pypi.org/project/ward/): no funciona en Python 3.15.2 (`AttributeError: module 'textwrap' has no attribute '_leading_whitespace_re'`).
- [`mamba`](https://pypi.org/project/mamba/): no funciona en Python 3.15.2 (`AttributeError: 'Constant' object has no attribute 's'`).

[Captura de los errores de ward y mamba](../../../img/frameworks-error.png)

### Elección
`pytest` y `slash` empatan con dos líneas de relleno, así que mi criterio no decide entre los dos y elijo yo. Me quedo con `pytest`, porque `slash` deja al terminar un `ResourceWarning` de una conexión SQLite sin cerrar que no tiene que ver con mis tests, y con `pytest` no me sale ningún aviso. 
[Captura de slash y pytest](../../../img/slash-pytest.png).

## Biblioteca de aserciones

### Criterios
- Cuando falla un test, necesito que el mensaje diga qué respondió el programa y qué esperaba el test, porque al probarlo con el test de vender tuve que meterme en el código a comprobar qué era lo que fallaba.

### Búsqueda de opciones

Busqué en [PyPI](https://pypi.org/search/?q=assertions)
con la palabra assertions y en [GitHub](https://github.com/topics/assertion-library?l=python)
en el tema assertion-library filtrado por Python, y luego entré en las fichas de assertpy, asserts, pytruth, expects y pyassert para ver sus versiones.
También revisé la documentación de unittest.TestCase de la biblioteca estándar de Python (búsqueda del 28 de diciembre de 2026).

### Opciones
[Captura de los seis mensajes](../../../img/aserciones.png).
- [`unittest.TestCase`](https://docs.python.org/3/library/unittest.html#unittest.TestCase), no cumple el criterio, porque pone los dos valores separados por != sin decir cuál es el obtenido y cuál es el esperado.
- [`assertpy`](https://pypi.org/project/assertpy/), no cumple el criterio, porque pone Expected delante de VENDER, que es lo que respondió el programa, no lo que se esperaba.
- [`asserts`](https://pypi.org/project/asserts/), no cumple el criterio, porque igual que unittest, muestra != sin indicar cuál es el obtenido y cuál el esperado.
- [`pytruth`](https://pypi.org/project/pytruth/), no cumple el criterio, porque usa el módulo imp, que se quitó en Python 3.12, y por eso no arranca.
- [`expects`](https://pypi.org/project/expects/), no cumple el criterio, porque invierte los términos respecto a lo que se obtuvo y lo que se esperaba.
- [`pyassert`](https://pypi.org/project/pyassert/), sí cumple el criterio, porque etiqueta claramente cuál es el valor obtenido (Actual) y cuál el esperado (expected).

### Elección
Elijo `pyassert`, porque es la única que etiqueta cuál es el valor obtenido (Actual) y cuál el esperado (expected), así no tengo que ir al código a comprobarlo.

## Test runner

### Criterios
- Cuando fallan varios tests, necesito ver al final un resumen con el nombre de cada test que ha fallado y su error, porque al romper a propósito los dos días sin precio tuve que subir por la salida para encontrar los fallos.

### Búsqueda de opciones
He buscado en la documentación de Python [`unittest`](https://docs.python.org/3/library/unittest.html) (viene con la biblioteca estándar), en PyPI búsqueda por [`test runner`](https://pypi.org/search/?q=test+runner), y en GitHub tema [`test-runner`](https://github.com/topics/test-runner?l=python) filtrado por Python.

### Opciones
He ejecutado con cada uno los mismos dos tests rotos, escritos con `unittest` porque es lo que entienden los seis ([runners](../../../img/runners.png)).

- [`python -m unittest`](https://docs.python.org/3/library/unittest.html#command-line-interface), no cumple el criterio, porque al final solo dice cuántos han fallado (`failures=2`).
- [`python -m pytest`](https://pypi.org/project/pytest/), sí cumple el criterio, porque termina con una línea por cada test que ha fallado, con su nombre y su error.
- [`nose2`](https://pypi.org/project/nose2/), no cumple el criterio, porque al final solo dice cuántos han fallado (`failures=2`).
- [`green`](https://pypi.org/project/green/), no cumple el criterio, porque al final solo dice cuántos han fallado (`failures=2`).
- [`zope.testrunner`](https://pypi.org/project/zope.testrunner/), no cumple el criterio, porque al final solo dice cuántos han fallado (`2 failures`).
- [`stestr`](https://pypi.org/project/stestr/), no cumple el criterio, porque repite los fallos juntos pero con toda la traza, y tengo que subir para ver los nombres.

### Elección
Elijo pytest como test runner, porque es el único que muestra al final un resumen con una línea por cada test que ha fallado, con su nombre y su error, así no tengo que subir por la salida para encontrarlos.

