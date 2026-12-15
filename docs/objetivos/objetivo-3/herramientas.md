# Elección del gestor de dependencias y de tareas

Si alguien se baja el repositorio tiene que instalarlo todo a mano y cada uno puede descargarse unas dependencias distintas por lo que es necesario encontrar una forma general de instalar las dependencias y ejecutar las tareas [#14](https://github.com/martarzgn/IndicadorAlmendras/issues/14).

Cada medida se hace con hyperfine, repitiendo porque el tiempo cambia de una vez a otra y hago 10 porque es el mínimo que hace hyperfine por defecto y no más para que no tarde demasiado. Todo se mide en mi ordenador con Ubuntu 24.04.4 LTS.

## Elección del gestor de dependencias

### Criterios

- Tiempo de instalación: Lo que tarda en instalarse la herramienta.
- Que use pyproject.toml: El fichero estándar de Python para describir el proyecto y sus dependencias, como describen en el [PEP 621](https://peps.python.org/pep-0621/).

### Tiempo de instalación

Tomo como tiempo de instalación lo que tarda en instalarse desde cero, por eso mido sin caché. Si una herramienta se instala con uv, le sumo lo que tarda en instalarse uv, porque para usarlo también hay que instalarlo. Es importante elegir bien porque se va a instalar y probar muchas veces y es decisivo que tarde poco.

- [poetry](https://python-poetry.org/): 23,688 s ± 1,265 s de instalación con su instalador oficial. [instalacion-poetry](../../../img/instalacion-poetry.png)

- [poetry con venv y pip](https://python-poetry.org/): 25,599 s ± 5,499 s de instalación a mano con venv y pip. [instalacion-poetry-pip](../../../img/instalacion-poetry-pip.png)

- [pdm uv](https://pdm-project.org/en/latest/): 3,394 s ± 0,945 s de instalación con uv tool install, más 5,277 s de instalar uv, 8,671 s en total. [instalacion-pdm](../../../img/instalacion-pdm.png)

- [pdm binario](https://pdm-project.org/en/latest/): 26,365 s ± 7,561 s de instalación con su binario de GitHub. [instalacion-pdm-binario](../../../img/instalacion-pdm-binario.png)

- [hatch binario](https://hatch.pypa.io/latest/): 11,321 s ± 1,472 s de instalación con su binario de GitHub. [instalacion-hatch](../../../img/instalacion-hatch.png)

- [hatch pip](https://hatch.pypa.io/latest/): 22,978 s ± 2,641 s de instalación con pip. [instalacion-hatch-pip](../../../img/instalacion-hatch-pip.png)

- [uv binario](https://docs.astral.sh/uv/): 5,277 s ± 2,140 s de instalación con su binario de GitHub. [instalacion-uv](../../../img/instalacion-uv.png)

- [uv sh](https://docs.astral.sh/uv/): 7,726 s ± 2,494 s de instalación con su instalador install.sh. [instalacion-uv-sh](../../../img/instalacion-uv-sh.png)

- [uv pip](https://docs.astral.sh/uv/): 8,757 s ± 1,800 s de instalación con pip. [instalacion-uv-pip](../../../img/instalacion-uv-pip.png)

- [pixi binario](https://pixi.prefix.dev/latest/): 15,176 s ± 6,400 s de instalación con su binario de GitHub. [instalacion-pixi](../../../img/instalacion-pixi.png)

### Elección

Como todas las herramientas analizadas trabajan con pyproject.toml, el criterio que marca la diferencia es el tiempo de instalación. Por eso me quedo con uv: tarda 5,277 s en instalarse con su binario oficial, frente a pdm (8,671 s), hatch (11,321 s), pixi (15,176 s) y poetry (23,688 s).

## Elección del gestor de tareas

Busqué las herramientas en [Awesome Python](https://github.com/vinta/awesome-python#build-tools), en el [tema task-runner de GitHub](https://github.com/topics/task-runner?l=python&o=desc&s=stars) y directamente en [PyPI](https://pypi.org/). 

### Criterios

- Que las tareas se definan en pyproject.toml: para que la configuración esté en el mismo fichero que el proyecto y sus dependencias, para centralizar el entorno y que tenga más coherencia en el proyecto.
- Tiempo de instalación: Lo que tarda en instalarse la herramienta.
- Tiempo de ejecución de check: lo que tarda en ejecutar la tarea check. Es importante porque se lanza muchas más veces de las que se instala la herramienta.

### Tiempo de instalación

- [poethepoet](https://poethepoet.natn.io/): 16,043 s ± 12,774 s de instalación con pip. [instalacion-poethepoet-pip](../../../img/instalacion-poethepoet-pip.png)

- [poethepoet](https://poethepoet.natn.io/): 4,953 s ± 2,381 s de instalación con uv tool install. [instalacion-poethepoet-uv-tool](../../../img/instalacion-poethepoet-uv-tool.png)

- [poethepoet](https://poethepoet.natn.io/): 4,827 s ± 1,790 s de instalación con uv add --dev. [instalacion-poethepoet-uv-add](../../../img/instalacion-poethepoet-uv-add.png)

- [taskipy](https://github.com/taskipy/taskipy): 11,856 s ± 5,721 s de instalación con pip. [instalacion-taskipy-pip](../../../img/instalacion-taskipy-pip.png)

- [Zetten](https://docs.zetten.in): 8,621 s ± 3,175 s de instalación con pip. [instalacion-zetten-pip](../../../img/instalacion-zetten-pip.png)

- [Zetten](https://docs.zetten.in): 7,158 s ± 2,911 s de instalación con uv add. [instalacion-zetten-uv-add](../../../img/instalacion-zetten-uv-add.png)

### Tiempo de ejecución de check

- poethepoet: 101,1 ms ± 1,8 ms de ejecución. [ejecucion-check-poethepoet](../../../img/ejecucion-check-poethepoet.png)

- taskipy: 73,3 ms ± 0,8 ms de ejecución. [ejecucion-check-taskipy](../../../img/ejecucion-check-taskipy.png)

- Zetten: 55,2 ms ± 0,3 ms de ejecución. [ejecucion-check-zetten](../../../img/ejecucion-check-zetten.png)

### Elección

Las tres herramientas cumplen el primer criterio de definir las tareas en pyproject.toml. Entre poethepoet, Zetten y taskipy, la más rápida en instalarse es poethepoet (4,827 s) y la más rápida ejecutando check es Zetten (55,2 ms).
Como check se lanza muchas más veces de las que se instala la herramienta, elijo Zetten. Tarda 2,331 s más en instalarse que poethepoet, pero ahorra 45,9 ms por cada check y recupera esa diferencia en unas 51 ejecuciones.