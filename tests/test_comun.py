"""Lo que comparten las tres páginas del tablero vive en tablero/comun.js.

Estos tests controlan dos cosas:
- que ninguna página vuelva a copiar esas funciones (si se copian, el kanban y el pueblo
  terminan ordenando las tareas distinto, que es lo que pasaba antes);
- que el orden de las tareas sea el acordado, corriendo comun.js con node si está instalado.
"""

import json
import os
import re
import shutil
import subprocess
import unittest

TABLERO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "tablero")
PAGINAS = ["tablero.html", "tablero-retro.html", "practica.html"]
COMPARTIDAS = ["esc", "iso", "hoyISO", "aFecha", "diasEntre", "prioridad", "ordenarAcciones", "esEntrevista"]


def leer(nombre):
    with open(os.path.join(TABLERO, nombre), encoding="utf-8") as f:
        return f.read()


class TestPaginas(unittest.TestCase):
    def test_cada_pagina_carga_comun_antes_de_su_script(self):
        for pagina in PAGINAS:
            with self.subTest(pagina=pagina):
                html = leer(pagina)
                carga = html.find('<script src="comun.js"></script>')
                self.assertGreater(carga, -1, "no carga comun.js")
                self.assertLess(carga, html.find("<script>"), "comun.js tiene que ir antes del script de la página")

    def test_ninguna_pagina_redefine_lo_compartido(self):
        for pagina in PAGINAS:
            html = leer(pagina)
            for nombre in COMPARTIDAS:
                with self.subTest(pagina=pagina, funcion=nombre):
                    self.assertIsNone(re.search(r"function\s+%s\s*\(" % nombre, html),
                                      f"{pagina} define {nombre}: usá COMUN.{nombre}")

    def test_comun_exporta_todo(self):
        js = leer("comun.js")
        for nombre in COMPARTIDAS:
            with self.subTest(funcion=nombre):
                self.assertRegex(js, r"\b%s:\s*%s\b" % (nombre, nombre))


@unittest.skipUnless(shutil.which("node"), "node no está instalado")
class TestComportamiento(unittest.TestCase):
    def correr(self, expresion):
        programa = "global.window = {};\n" + leer("comun.js") + "\nconst C = window.COMUN;\nprocess.stdout.write(JSON.stringify(" + expresion + "));"
        r = subprocess.run(["node", "-e", programa], capture_output=True, text=True, encoding="utf-8", timeout=20)
        self.assertEqual(r.returncode, 0, r.stderr)
        return json.loads(r.stdout)

    def test_orden_primero_fecha_y_despues_prioridad(self):
        lista = [
            {"id": "sin-fecha-alta", "fecha": None, "prioridad": "alta"},
            {"id": "manana-baja", "fecha": "2026-12-09", "prioridad": "baja"},
            {"id": "vencida-media", "fecha": "2026-12-01", "prioridad": "media"},
            {"id": "manana-alta", "fecha": "2026-12-09", "prioridad": "alta"},
            {"id": "manana-sin-prioridad", "fecha": "2026-12-09"},
        ]
        orden = self.correr("C.ordenarAcciones(%s).map(a => a.id)" % json.dumps(lista))
        self.assertEqual(orden, ["vencida-media", "manana-alta", "manana-sin-prioridad", "manana-baja", "sin-fecha-alta"])

    def test_ordenar_no_toca_la_lista_original(self):
        r = self.correr("(() => { const l = [{fecha: '2026-12-09'}, {fecha: '2026-12-01'}]; C.ordenarAcciones(l); return l[0].fecha; })()")
        self.assertEqual(r, "2026-12-09")

    def test_esc(self):
        texto = """<a href="x">O'Neil & co</a>"""
        self.assertEqual(self.correr("C.esc(%s)" % json.dumps(texto)),
                         "&lt;a href=&quot;x&quot;&gt;O&#39;Neil &amp; co&lt;/a&gt;")
        self.assertEqual(self.correr("C.esc(null)"), "")

    def test_fechas(self):
        self.assertEqual(self.correr("C.diasEntre('2026-12-01', '2026-12-08')"), 7)
        self.assertIsNone(self.correr("C.aFecha('mañana')"))
        self.assertEqual(self.correr("C.iso(C.aFecha('2026-03-05T10:00'))"), "2026-03-05")

    def test_es_entrevista(self):
        self.assertTrue(self.correr("C.esEntrevista({pedido: '/preparar-entrevista nimbus'})"))
        self.assertTrue(self.correr("C.esEntrevista({texto: 'Preparar la charla con Ana'})"))
        self.assertFalse(self.correr("C.esEntrevista({texto: 'Follow-up a Nimbus', pedido: '/redactar-mensaje follow-up'})"))


if __name__ == "__main__":
    unittest.main()
