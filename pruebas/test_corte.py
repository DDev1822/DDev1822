"""Comprobaciones de la demostración didáctica. Ejecutar desde la raíz del repositorio."""
import csv
import importlib.util
from decimal import Decimal as D
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SAMPLE = ROOT / "docs" / "ejemplo"
spec = importlib.util.spec_from_file_location("ley_corte", SAMPLE / "ley_corte.py")
ley = importlib.util.module_from_spec(spec)
spec.loader.exec_module(ley)


class GradeTests(unittest.TestCase):
    def test_equal_cutoff_included(self):
        self.assertEqual(ley.seleccion([D("0.49"), D("0.50"), D("0.80")], D("0.50")),
                         (2, D("0.65")))

    def test_empty_result_has_no_average(self):
        self.assertEqual(ley.seleccion([D("0.1")], D("1.5")), (0, None))

    def test_invalid(self):
        for value in ("nan", "-0.1", "Infinity", "100.01", "abc"):
            with self.subTest(value=value), self.assertRaises(ValueError):
                ley.porcentaje(value)
        self.assertEqual(ley.porcentaje("0,73"), D("0.73"))

    def test_fixture(self):
        with (SAMPLE / "bloques.csv").open(encoding="utf8") as f:
            rows = list(csv.DictReader(f))
        self.assertEqual(len(rows), 480)
        self.assertEqual({(int(r["x"]), int(r["y"])) for r in rows},
                         {(x, y) for y in range(20) for x in range(24)})
        original = ley.leer(SAMPLE / "bloques.csv")
        self.assertEqual(ley.seleccion(original, D("0"))[0], 480)
        self.assertEqual(ley.seleccion(original, D("1.50")), (0, None))
        n, grade = ley.seleccion(original, D("0"))
        for i in range(1, 151):
            m, new = ley.seleccion(original, D(i) / 100)
            self.assertLessEqual(m, n)
            if m:
                self.assertGreaterEqual(new, grade)
            n, grade = m, new


if __name__ == "__main__":
    unittest.main()
