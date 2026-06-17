# Metaheurísticas — notebooks de estudio
Este trabajo fue elaborado y estudiado en conjunto por los siguientes integrantes.

# Integrantes:
- Gianella Belén Catalán Canales
- Vicente Andrés Hernández Olea
- Daniella Rosa Catalina Lecanda Garnham
- Angella Javiera Sánchez Lopéz
## Contenido

| Nº | Notebook | Método | Tipo | Idea central |
|---:|---|---|---|---|
| 01 | [`01_branch_and_x.ipynb`](01_branch_and_x.ipynb) | Branch & X / Branch and Bound | Exacto | Divide el problema en ramas y poda las que no pueden mejorar la mejor solución conocida. |
| 02 | [`02_tabu_search.ipynb`](02_tabu_search.ipynb) | Búsqueda Tabú | Metaheurística de trayectoria | Usa memoria para evitar volver inmediatamente a soluciones/movimientos recientes. |
| 03 | [`03_ant_colony_optimization.ipynb`](03_ant_colony_optimization.ipynb) | Ant Colony Optimization | Metaheurística poblacional / colonia | Varias hormigas construyen soluciones y refuerzan caminos prometedores con feromonas. |
| 04 | [`04_genetic_algorithm.ipynb`](04_genetic_algorithm.ipynb) | Algoritmo Genético | Metaheurística poblacional | Evoluciona una población mediante selección, cruce y mutación. |
| 05 | [`05_simulated_annealing.ipynb`](05_simulated_annealing.ipynb) | Simulated Annealing | Metaheurística de trayectoria | Acepta empeoramientos al inicio para escapar de óptimos locales y se vuelve más estricto al enfriarse. |

## Instalación

Crear un entorno virtual:

```bash
python -m venv .venv
```

Activarlo en Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Activarlo en macOS/Linux:

```bash
source .venv/bin/activate
```

Instalar dependencias:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

Abrir Jupyter:

```bash
jupyter notebook
```

También puedes usar Jupyter Lab:

```bash
jupyter lab
```

## Orden sugerido de estudio

1. `05_simulated_annealing.ipynb`, porque es una de las ideas más intuitivas para partir.
2. `02_tabu_search.ipynb`, para comparar búsqueda local con memoria.
3. `04_genetic_algorithm.ipynb`, para pasar a métodos poblacionales.
4. `03_ant_colony_optimization.ipynb`, para ver otra estrategia poblacional basada en construcción de soluciones.
5. `01_branch_and_x.ipynb`, para contrastar metaheurísticas con un método exacto.


