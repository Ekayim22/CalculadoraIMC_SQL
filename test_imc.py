import tempfile
import unittest
from pathlib import Path
from main import calcular_imc
from banco import inicializar_banco, salvar_calculo, listar_calculos, excluir_calculo


class TesteIMC(unittest.TestCase):
    def test_formula(self):
        self.assertAlmostEqual(calcular_imc(80, 2), 20)

    def test_entradas_invalidas(self):
        for peso, altura in [(0, 2), (80, 0), (-1, 2), (80, -2), (float('nan'), 2), (80, float('inf'))]:
            with self.subTest(peso=peso, altura=altura):
                with self.assertRaises(ValueError):
                    calcular_imc(peso, altura)

    def test_persistencia_e_exclusao(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / 'teste.db'
            inicializar_banco(caminho)
            id_registro = salvar_calculo('P001', 80, 2, 20, caminho)
            inicializar_banco(caminho)
            registros = listar_calculos(caminho)
            self.assertEqual(len(registros), 1)
            self.assertEqual(registros[0][:5], (id_registro, 'P001', 80, 2, 20))
            self.assertTrue(excluir_calculo(id_registro, caminho))
            self.assertFalse(excluir_calculo(id_registro, caminho))
            self.assertEqual(listar_calculos(caminho), [])


if __name__ == '__main__':
    unittest.main()
