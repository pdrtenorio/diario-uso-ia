import os
import tempfile
import unittest

# banco temporário, definido antes de importar o app
_tmp = tempfile.NamedTemporaryFile(suffix=".db", delete=False)
_tmp.close()
os.environ["DIARIO_DB"] = _tmp.name

import app as diario  # noqa: E402

VALIDO = {
    "data": "2026-12-01",
    "ferramenta": "Claude",
    "finalidade": "Revisar um texto",
    "utilidade": "4",
    "aprendizado": "Pedir exemplos",
}


class TestCRUD(unittest.TestCase):
    def setUp(self):
        with diario.sqlite3.connect(diario.DB_PATH) as db:
            db.execute("DELETE FROM registros")
            db.execute("DELETE FROM sqlite_sequence WHERE name = 'registros'")
        self.c = diario.app.test_client()

    def texto(self, resp):
        return resp.get_data(as_text=True)

    def test_cadastrar_e_listar(self):
        r = self.c.post("/novo", data=VALIDO, follow_redirects=True)
        self.assertIn("Revisar um texto", self.texto(r))

    def test_editar(self):
        self.c.post("/novo", data=VALIDO)
        r = self.c.post("/editar/1", data={**VALIDO, "finalidade": "Estudar cálculo"}, follow_redirects=True)
        self.assertIn("Estudar cálculo", self.texto(r))

    def test_excluir(self):
        self.c.post("/novo", data=VALIDO)
        r = self.c.post("/excluir/1", follow_redirects=True)
        self.assertIn("Nenhum registro", self.texto(r))

    def test_validacoes(self):
        casos = {
            "ferramenta vazia": ({"ferramenta": " "}, "ferramenta"),
            "data futura": ({"data": "2999-01-01"}, "futuro"),
            "utilidade fora do intervalo": ({"utilidade": "9"}, "1 a 5"),
        }
        for nome, (alteracao, esperado) in casos.items():
            with self.subTest(nome):
                r = self.c.post("/novo", data={**VALIDO, **alteracao})
                self.assertIn(esperado, self.texto(r))

    def test_registro_inexistente(self):
        self.assertEqual(self.c.get("/editar/99").status_code, 404)


if __name__ == "__main__":
    unittest.main()
