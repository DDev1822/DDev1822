"""Crea una cuadrícula sintética. No usa datos de exploración ni de una operación."""
import csv
from math import exp, sin, cos
from pathlib import Path
from random import Random


def campo():
    azar = Random(1822)
    for y in range(20):
        for x in range(24):
            def lente(cx, cy, a, b):
                return exp(-0.5 * (((x-cx)/a)**2 + ((y-cy)/b)**2))
            veta = y - (12.6 - 0.41*x + 1.7*sin((x+2)/3.8))
            valor = (0.08 + 0.36 * lente(11, 9, 8.6, 6.1)
                     + 0.28 * exp(-0.5 * (veta/1.5)**2) * lente(11, 10, 11, 11)
                     + 0.66 * lente(13, 6.5, 2.6, 2.5)
                     + 0.49 * lente(5.2, 12.6, 2.5, 2.4)
                     + 0.39 * lente(18.2, 12.1, 2.0, 2.5)
                     + 0.055 * sin(x*0.82) * cos(y*1.23) + azar.uniform(-0.088, 0.088))
            yield x, y, f"{min(1.47, max(0.02, valor)):.2f}"


if __name__ == "__main__":
    ruta = Path(__file__).resolve().parent / "docs" / "ejemplo" / "bloques.csv"
    with ruta.open("w", encoding="utf-8", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([("x", "y", "cu_pct"), *campo()])

