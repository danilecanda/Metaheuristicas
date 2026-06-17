"""Utilidades compartidas opcionales para los notebooks de metaheurísticas.

Los notebooks son autocontenidos, pero este archivo deja funciones pequeñas
reutilizables si quieren evitar repetir código al ampliar el repositorio.
"""

from __future__ import annotations

from typing import Iterable, Optional
import random
import numpy as np
import matplotlib.pyplot as plt


def set_seed(seed: int = 42) -> None:
    """Fija semillas básicas para hacer experimentos reproducibles."""
    random.seed(seed)
    np.random.seed(seed)


def plot_history(
    history: Iterable[float],
    title: str = "Convergencia",
    xlabel: str = "Iteración",
    ylabel: str = "Mejor valor",
    label: Optional[str] = None,
):
    """Grafica una curva simple de convergencia."""
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(list(history), label=label)
    ax.set_title(title)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    ax.grid(True, alpha=0.3)
    if label is not None:
        ax.legend()
    return fig, ax
