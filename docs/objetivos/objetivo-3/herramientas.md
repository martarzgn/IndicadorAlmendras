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

### Criterios

- Tiempo de instalación: Lo que tarda en instalarse la herramienta.
- Tiempo de ejecución de check: lo que tarda en ejecutar la tarea check. Es importante porque se lanza muchas más veces de las que se instala la herramienta.

### Tiempo de instalación

- [poethepoet](https://poethepoet.natn.io/): 0,526 s ± 0,032 s de instalación con uv, más 1,108 s de instalar uv, 1,634 s en total.  [instalacion-poethepoet](../../../img/instalacion-poethepoet.png)

- [doit](https://pydoit.org/): 0,443 s ± 0,059 s de instalación con uv, más 1,108 s de instalar uv, 1,551 s en total. [instalacion-doit](../../../img/instalacion-doit.png)

- [nox](https://nox.thea.codes/en/stable/): 0,807 s ± 0,143 s de instalación con uv, más 1,108 s de instalar uv, 1,915 s en total. [instalacion-nox](../../../img/instalacion-nox.png)

- [make](https://www.gnu.org/software/make/): 0,391 s ± 0,068 s de instalación. [instalacion-make](../../../img/instalacion-make.png)

- [hatch](https://hatch.pypa.io/latest/): 2,088 s ± 0,169 s de instalación con uv, más 1,108 s de instalar uv, 3,196 s en total. [instalacion-hatch](../../../img/instalacion-hatch.png)

### Tiempo de ejecución de check

- make: 0,097 s ± 0,027 s de ejecución. [ejecucion-check-make](../../../img/ejecucion-check-make.png)

- poethepoet: 0,177 s ± 0,025 s de ejecución. [ejecucion-check-poethepoet](../../../img/ejecucion-check-poethepoet.png)

- doit: 0,203 s ± 0,021 s de ejecución. [ejecucion-check-doit](../../../img/ejecucion-check-doit.png)

- nox: 0,191 s ± 0,034 s de ejecución. [ejecucion-check-nox](../../../img/ejecucion-check-nox.png)

- hatch: 0,155 s ± 0,002 s de ejecución. [ejecucion-check-hatch](../../../img/ejecucion-check-hatch.png)


### Elección

doit es la que menos tarda en instalarse, pero make ejecuta check en 0,097 s frente a 0,203 s de doit. Como las tareas se lanzan muchas más veces de las que se instala la herramienta, con 2 ejecuciones de make ya ha recuperado los 0,143 s que tarda de más en instalarse. 
hatch no añade tiempo de instalación porque ya se usa para las dependencias. Mientras que make ejecuta check en 0,097 s, hatch lo hace en 0,155 s; make tarda 0,058 s menos en cada check, así que recuperaría sus 0,550 s de instalación en unas 10 ejecuciones. Elijo make.