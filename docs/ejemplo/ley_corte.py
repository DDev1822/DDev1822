"""Ejemplo didáctico de selección por ley de cobre con bloques de igual masa.

Python 3.9+ · sin dependencias. Las leyes del CSV y la ley de corte están en % Cu.
La selección es descriptiva. No aplica restricciones de extracción ni económicas.
"""
from argparse import ArgumentParser
import csv
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from pathlib import Path


def porcentaje(texto):
    """Lee un porcentaje entre 0 y 100. Acepta coma o punto decimal."""
    try:
        valor = Decimal(texto.strip().replace(",", "."))
    except InvalidOperation as exc:
        raise ValueError("Se requiere una ley numérica.") from exc
    if not valor.is_finite() or not 0 <= valor <= 100:
        raise ValueError("Ley fuera del intervalo 0–100 %.")
    return valor


def leer(ruta):
    """Lee el esquema x,y,cu_pct. Cada coordenada debe identificar un bloque."""
    valores = {}
    with ruta.open(encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)
        if lector.fieldnames != ["x", "y", "cu_pct"]:
            raise ValueError("Se requieren las columnas x,y,cu_pct.")
        for fila in lector:
            if None in fila or None in fila.values():
                raise ValueError(f"Fila {lector.line_num} incompleta o con campos extra.")
            pos = int(fila["x"]), int(fila["y"])
            if pos in valores:
                raise ValueError(f"Coordenada repetida {pos}.")
            valores[pos] = porcentaje(fila["cu_pct"])
    if not valores:
        raise ValueError("Se necesita al menos un bloque.")
    return list(valores.values())


def seleccion(leyes, corte):
    """Devuelve la cantidad que alcanza el corte y la media sin redondear."""
    incluidos = [ley for ley in leyes if ley >= corte]
    if not incluidos:
        return 0, None
    return len(incluidos), sum(incluidos) / len(incluidos)


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--corte", default="0.55", help="Ley de corte en porcentaje de cobre")
    parser.add_argument("--datos", type=Path, default=Path(__file__).with_name("bloques.csv"))
    args = parser.parse_args()
    try:
        umbral = porcentaje(args.corte)
        leyes = leer(args.datos)
        n, media = seleccion(leyes, umbral)
    except (OSError, ValueError, csv.Error) as error:
        parser.error(str(error))
    texto = "sin bloques seleccionados" if media is None else (
        str(media.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)) + " % Cu"
    )
    print(f"Ley de corte {umbral} % Cu")
    print(f"Bloques seleccionados {n} de {len(leyes)}")
    print(f"Ley media {texto}")


if __name__ == "__main__":
    main()

