import unittest

from marge import calculer_marge
from tva import calculer_tva, calculer_ttc
from interets import calculer_interets
from ventes import calculer_total_ventes


class TestCalculs(unittest.TestCase):

    def test_marge(self):
        self.assertEqual(calculer_marge(150, 100), 50)

    def test_tva(self):
        self.assertEqual(calculer_tva(100), 20)

    def test_ttc(self):
        self.assertEqual(calculer_ttc(100), 120)

    def test_interets(self):
        self.assertEqual(
            calculer_interets(1000, 0.05, 2),
            100
        )

    def test_ventes(self):
        self.assertEqual(
            calculer_total_ventes([100, 250, 150]),
            500
        )


if __name__ == "__main__":
    unittest.main()