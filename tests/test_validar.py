# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Juan Rodríguez Loredo. Ver LICENSE en la raíz del repo.
"""Tests de tablero/validar.py: qué acepta y qué rechaza del modelo de datos de CLAUDE.md.

Correr desde la raíz del repo: python -m unittest discover -s tests
Solo usa la biblioteca estándar.
"""
import contextlib
import copy
import io
import json
import os
import sys
import tempfile
import unittest

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tablero"))
import validar  # noqa: E402

BUENO = {
    "version": 1,
    "persona": "Persona de prueba",
    "actualizado": "2026-11-20T10:00",
    "postulaciones": [
        {"id": "acme-qa", "empresa": "Acme", "rol": "QA", "columna": "esperando", "resultado": None,
         "encaje": 70, "creada": "2026-11-01", "enviada": "2026-11-02", "ultimaNovedad": "2026-11-02",
         "historial": [{"fecha": "2026-11-02", "texto": "Enviada"}]},
        {"id": "beta-dev", "empresa": "Beta", "rol": "Dev", "columna": "cerrada", "resultado": "descartada",
         "encaje": None, "creada": "2026-11-01", "enviada": "2026-11-01", "ultimaNovedad": "2026-11-10",
         "historial": [{"fecha": "2026-11-10", "texto": "Rechazo", "fuente": "gmail"}]},
    ],
    "acciones": [
        {"id": "a-20261102-1", "texto": "Follow-up", "postulacion": "acme-qa", "fecha": "2026-11-09",
         "prioridad": "alta", "hecha": False, "hechaEl": None, "pedido": ""},
        {"id": "a-20261102-2", "texto": "Repaso", "postulacion": None, "fecha": None,
         "prioridad": "baja", "hecha": True, "hechaEl": "2026-11-05", "pedido": ""},
    ],
    "sync": {"ultima": None, "ultimoIntento": None, "programada": False, "error": None,
             "procesados": [], "porRevisar": []},
}


def validar_datos(datos=None, texto=None):
    """Escribe el JSON en un archivo temporal, corre validar.main y devuelve (código, stderr)."""
    with tempfile.TemporaryDirectory() as d:
        ruta = os.path.join(d, "postulaciones.json")
        with open(ruta, "w", encoding="utf-8") as f:
            f.write(texto if texto is not None else json.dumps(datos, ensure_ascii=False))
        err = io.StringIO()
        with contextlib.redirect_stderr(err):
            codigo = validar.main(ruta)
        return codigo, err.getvalue()


class TestValidar(unittest.TestCase):
    def test_un_archivo_bien_formado_pasa(self):
        self.assertEqual(validar_datos(BUENO), (0, ""))

    def test_la_persona_ficticia_de_los_evals_pasa(self):
        ruta = os.path.join(RAIZ, "evals", "persona", "postulaciones", "postulaciones.json")
        with open(ruta, encoding="utf-8") as f:
            self.assertEqual(validar_datos(json.load(f))[0], 0)

    def test_json_roto_devuelve_1(self):
        codigo, err = validar_datos(texto='{"postulaciones": [')
        self.assertEqual(codigo, 1)
        self.assertIn("no es JSON válido", err)

    def rompe(self, cambio, esperado):
        datos = copy.deepcopy(BUENO)
        cambio(datos)
        codigo, err = validar_datos(datos)
        self.assertEqual(codigo, 2, err)
        self.assertIn(esperado, err)

    def test_columna_desconocida(self):
        self.rompe(lambda d: d["postulaciones"][0].update(columna="archivada"), "columna")

    def test_cerrada_sin_resultado_valido(self):
        self.rompe(lambda d: d["postulaciones"][1].update(resultado="ganada"), "resultado")

    def test_resultado_en_columna_abierta(self):
        self.rompe(lambda d: d["postulaciones"][0].update(resultado="descartada"), "no está en «cerrada»")

    def test_encaje_fuera_de_rango(self):
        self.rompe(lambda d: d["postulaciones"][0].update(encaje=140), "encaje")

    def test_id_de_postulacion_repetido(self):
        self.rompe(lambda d: d["postulaciones"][1].update(id="acme-qa"), "id repetido")

    def test_fecha_con_otro_formato(self):
        self.rompe(lambda d: d["postulaciones"][0].update(enviada="02/11/2026"), "AAAA-MM-DD")

    def test_accion_que_apunta_a_una_postulacion_inexistente(self):
        self.rompe(lambda d: d["acciones"][0].update(postulacion="no-existe"), "no existe")

    def test_prioridad_desconocida(self):
        self.rompe(lambda d: d["acciones"][0].update(prioridad="urgente"), "prioridad")

    def test_accion_hecha_sin_fecha_de_hecha(self):
        self.rompe(lambda d: d["acciones"][1].update(hechaEl=None), "hechaEl")

    def test_historial_con_fuente_desconocida(self):
        self.rompe(lambda d: d["postulaciones"][1]["historial"][0].update(fuente="whatsapp"), "fuente")


if __name__ == "__main__":
    unittest.main()
