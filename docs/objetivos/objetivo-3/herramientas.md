# Elección del gestor de dependencias y de tareas

Si alguien se baja el repositorio tiene que instalarlo todo a mano y cada uno puede descargarse unas dependencias distintas por lo que es necesario encontrar una forma general de instalar las dependencias y ejecutar las tareas [#14](https://github.com/martarzgn/IndicadorAlmendras/issues/14).

Cada medida se hace con hyperfine, repitiendo porque el tiempo cambia de una vez a otra y hago 10 porque es el mínimo que hace hyperfine por defecto y no más para que no tarde demasiado. Todo se mide en mi ordenador con Ubuntu 24.04.4 LTS.

## Elección del gestor de dependencias

### Criterios

- Tiempo de instalación: Lo que tarda en instalarse la herramienta.
- Que use pyproject.toml: El fichero estándar de Python para describir el proyecto y sus dependencias, como describen en el [PEP 621](https://peps.python.org/pep-0621/).

### Tiempo de instalación

Tomo como tiempo de instalación lo que tarda en instalarse desde cero, por eso mido sin caché. Si una herramienta se instala con uv, le sumo lo que tarda en instalarse uv, porque para usarlo también hay que instalarlo. Es importante elegir bien porque se va a instalar y probar muchas veces y es decisivo que tarde poco.

- [poetry](https://python-poetry.org/): 1,982 s ± 0,366 s de instalación con uv, más 1,108 s de instalar uv, 3,090 s en total. [instalacion-poetry](../../../img/instalacion-poetry.png)

- [pdm](https://pdm-project.org/en/latest/): 1,020 s ± 0,161 s de instalación con uv, más 1,108 s de instalar uv, 2,128 s en total.  [instalacion-pdm](../../../img/instalacion-pdm.png)

- [hatch](https://hatch.pypa.io/latest/): 2,088 s ± 0,169 s de instalación con uv, más 1,108 s de instalar uv, 3,196 s en total. [instalacion-hatch](../../../img/instalacion-hatch.png)

- [uv](https://docs.astral.sh/uv/): 1,108 s ± 0,168 s de instalación. [instalacion-uv](../../../img/instalacion-uv.png)

- [pixi](https://pixi.prefix.dev/latest/): 1,718 s ± 0,096 s de instalación. [instalacion-pixi](../../../img/instalacion-pixi.png)

### Elección

Las cinco usan pyproject.toml, así que decide el tiempo de instalación. Elijo uv porque es la que menos tarda en instalarse, 1,108 s, frente a 1,718 s de pixi, 2,128 s de pdm, 3,090 s de poetry y 3,196 s de hatch.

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

Las cuatro herramientas definen las tareas en pyproject.toml, así que deciden los tiempos de instalación y de ejecución de check.
En los tiempos de instalación, la herramienta más rápida es taskipy con 0,668 s, seguida de poethepoet con 0,694 s, tox con 0,890 s y por último hatch con 2,429 s.
En los tiempos de ejecución de check, la herramienta más rápida también es taskipy con 0,157 s, en segundo lugar poethepoet con 0,163 s, hatch con 0,207 s y, la última es tox con 0,393 s.
Elijo taskipy ya que es la más rápida en ambos criterios de tiempo. Además cumple el primer criterio porque define las tareas en pyproject.toml.