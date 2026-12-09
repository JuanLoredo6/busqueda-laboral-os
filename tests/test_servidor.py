# SPDX-License-Identifier: MIT
# Copyright (c) 2026 Juan Rodríguez Loredo. Ver LICENSE en la raíz del repo.
"""Tests de tablero/servidor.py: los cambios que escribe en postulaciones.json, las preferencias
del tablero retro y las defensas del servidor (solo 127.0.0.1, Host y Origin propios).

Correr desde la raíz del repo: python -m unittest discover -s tests
Solo usa la biblioteca estándar. Trabaja siempre sobre una carpeta temporal: nunca toca tus datos.
"""
import copy
import datetime
import json
import os
import sys
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from unittest import mock

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(RAIZ, "tablero"))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import servidor  # noqa: E402
from test_validar import BUENO  # noqa: E402

HOY = datetime.datetime(2026, 11, 20, 9, 30)


def datos():
    d = copy.deepcopy(BUENO)
    d["postulaciones"].append({"id": "gama-pm", "empresa": "Gama", "rol": "PM", "columna": "por-enviar",
                               "resultado": None, "encaje": None, "creada": "2026-11-15", "enviada": None,
                               "ultimaNovedad": "2026-11-15", "historial": []})
    return d


class ConHoyFijo(unittest.TestCase):
    def setUp(self):
        p = mock.patch.object(servidor, "ahora", return_value=HOY)
        p.start()
        self.addCleanup(p.stop)


class TestAplicar(ConHoyFijo):
    def test_hecha_marca_la_accion_con_la_fecha_de_hoy(self):
        d = datos()
        self.assertEqual(servidor.aplicar(d, {"tipo": "hecha", "id": "a-20261102-1"}), "acción marcada como hecha")
        a = d["acciones"][0]
        self.assertTrue(a["hecha"])
        self.assertEqual(a["hechaEl"], "2026-11-20")

    def test_hecha_dos_veces_no_cambia_la_fecha(self):
        d = datos()
        self.assertEqual(servidor.aplicar(d, {"tipo": "hecha", "id": "a-20261102-2"}), "ya estaba hecha")
        self.assertEqual(d["acciones"][1]["hechaEl"], "2026-11-05")

    def test_hecha_de_una_accion_que_no_existe(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "hecha", "id": "a-0"})

    def test_mover_de_por_enviar_a_esperando_anota_el_envio(self):
        d = datos()
        servidor.aplicar(d, {"tipo": "mover", "id": "gama-pm", "destino": "esperando"})
        p = d["postulaciones"][2]
        self.assertEqual((p["columna"], p["enviada"], p["ultimaNovedad"]), ("esperando", "2026-11-20", "2026-11-20"))
        self.assertTrue(p["historial"][-1]["texto"].startswith("Enviada (movida a"))

    def test_mover_a_cerrada_queda_para_claude(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "mover", "id": "acme-qa", "destino": "cerrada"})

    def test_reabrir_una_cerrada_queda_para_claude(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "mover", "id": "beta-dev", "destino": "esperando"})

    def test_corregir_la_fecha_de_envio_corrige_la_linea_del_tablero(self):
        d = datos()
        servidor.aplicar(d, {"tipo": "mover", "id": "gama-pm", "destino": "esperando"})
        servidor.aplicar(d, {"tipo": "fecha-enviada", "id": "gama-pm", "fechaNueva": "2026-11-18"})
        p = d["postulaciones"][2]
        self.assertEqual(p["enviada"], "2026-11-18")
        self.assertEqual(len(p["historial"]), 1)
        self.assertEqual(p["historial"][0]["fecha"], "2026-11-18")

    def test_la_fecha_de_envio_no_puede_ser_futura(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "fecha-enviada", "id": "acme-qa", "fechaNueva": "2026-12-01"})

    def test_accion_nueva_recibe_un_id_unico_y_no_se_duplica(self):
        d = datos()
        servidor.aplicar(d, {"tipo": "accion-nueva", "texto": "Escribirle a Carla", "postulacion": "acme-qa"})
        nueva = d["acciones"][-1]
        self.assertTrue(nueva["id"].startswith("a-20261120-"))
        self.assertNotIn(nueva["id"], [a["id"] for a in d["acciones"][:-1]])
        self.assertEqual(servidor.aplicar(d, {"tipo": "accion-nueva", "texto": "escribirle a carla"}), "la acción ya estaba")

    def test_nota_vacia_se_rechaza(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "nota", "id": "acme-qa", "texto": "  "})

    def test_tipo_desconocido(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.aplicar(datos(), {"tipo": "borrar", "id": "acme-qa"})


class TestGuardarCambios(ConHoyFijo):
    def setUp(self):
        super().setUp()
        self.dir = tempfile.TemporaryDirectory()
        self.addCleanup(self.dir.cleanup)
        self.raiz = self.dir.name
        os.makedirs(os.path.join(self.raiz, "postulaciones"))
        os.makedirs(os.path.join(self.raiz, "tablero"))
        self.json = os.path.join(self.raiz, "postulaciones", "postulaciones.json")
        self.js = os.path.join(self.raiz, "tablero", "datos.js")

    def escribir(self, texto):
        with open(self.json, "w", encoding="utf-8") as f:
            f.write(texto)

    def leer(self, ruta):
        with open(ruta, encoding="utf-8") as f:
            return f.read()

    def test_guarda_el_json_y_regenera_datos_js(self):
        self.escribir(json.dumps(datos()))
        codigo, r = servidor.guardar_cambios(self.raiz, [{"tipo": "hecha", "id": "a-20261102-1"}])
        self.assertEqual(codigo, 200)
        self.assertTrue(r["resultados"][0]["ok"])
        guardado = json.loads(self.leer(self.json))
        self.assertTrue(guardado["acciones"][0]["hecha"])
        self.assertEqual(guardado["actualizado"], "2026-11-20T09:30")
        self.assertTrue(self.leer(self.js).startswith("window.DATOS_TABLERO = {"))

    def test_json_roto_no_se_toca(self):
        self.escribir('{"postulaciones": [')
        codigo, r = servidor.guardar_cambios(self.raiz, [{"tipo": "hecha", "id": "a-20261102-1"}])
        self.assertEqual(codigo, 409)
        self.assertEqual(self.leer(self.json), '{"postulaciones": [')
        self.assertFalse(os.path.exists(self.js))

    def test_si_ningun_cambio_se_aplica_no_se_escribe(self):
        original = json.dumps(datos())
        self.escribir(original)
        codigo, r = servidor.guardar_cambios(self.raiz, [{"tipo": "mover", "id": "acme-qa", "destino": "cerrada"}])
        self.assertEqual(codigo, 200)
        self.assertFalse(r["resultados"][0]["ok"])
        self.assertEqual(self.leer(self.json), original)

    def test_sin_postulaciones_json(self):
        self.assertEqual(servidor.guardar_cambios(self.raiz, [])[0], 409)


class TestPreferencias(unittest.TestCase):
    def test_pasan_solo_las_claves_conocidas(self):
        p = servidor.limpiar_preferencias({
            "dia": "noche", "velocidad": 2, "musica": False, "efectos": True, "minimapa": True,
            "tema": "fiestas", "nieve": True, "hemisferio": "norte", "estaciones": False,
            "estiloMusica": "milonga", "mascota": "gato", "ganadas": ["traje", "inventada"],
            "avatar": {"figura": "mujer", "ropa": "club", "piel": "#aabbcc", "pelo": "#112233",
                       "club": {"J": "#ffffff", "Y": "#d8302a", "P": "nada"}},
            "otra": "cosa",
        })
        self.assertNotIn("otra", p)
        self.assertEqual(p["ganadas"], ["traje"])
        self.assertEqual((p["tema"], p["nieve"], p["hemisferio"], p["estaciones"]), ("fiestas", True, "norte", False))
        self.assertEqual((p["estiloMusica"], p["mascota"]), ("milonga", "gato"))
        self.assertEqual(p["avatar"]["ropa"], "club")
        self.assertEqual(p["avatar"]["club"], {"J": "#ffffff", "Y": "#d8302a"})

    def test_valores_desconocidos_se_descartan(self):
        p = servidor.limpiar_preferencias({"tema": "halloween", "mascota": "dragón", "estiloMusica": "reggaeton",
                                           "hemisferio": "este", "nieve": "sí", "dia": "siempre"})
        self.assertEqual(p, {})

    def test_ropa_desconocida_vuelve_a_la_primera(self):
        p = servidor.limpiar_preferencias({"avatar": {"figura": "neutro", "ropa": "smoking"}})
        self.assertEqual(p["avatar"]["ropa"], "boca")
        self.assertNotIn("club", p["avatar"])

    def test_preferencias_mal_formadas(self):
        with self.assertRaises(servidor.Rechazo):
            servidor.limpiar_preferencias(["no", "es", "un", "objeto"])


class TestHttp(unittest.TestCase):
    """Levanta el servidor de verdad en un puerto libre de 127.0.0.1, sobre una carpeta temporal."""

    @classmethod
    def setUpClass(cls):
        cls.dir = tempfile.TemporaryDirectory()
        raiz = cls.dir.name
        os.makedirs(os.path.join(raiz, "postulaciones"))
        os.makedirs(os.path.join(raiz, "tablero"))
        with open(os.path.join(raiz, "postulaciones", "postulaciones.json"), "w", encoding="utf-8") as f:
            json.dump(datos(), f)
        servidor.transcriptor = servidor.Transcriptor(None)
        servidor.Manejador.raiz = raiz
        cls.srv = servidor.Servidor(("127.0.0.1", 0), servidor.Manejador)
        cls.puerto = cls.srv.server_address[1]
        servidor.Manejador.puerto = cls.puerto
        cls.hilo = threading.Thread(target=cls.srv.serve_forever, daemon=True)
        cls.hilo.start()

    @classmethod
    def tearDownClass(cls):
        cls.srv.shutdown()
        cls.srv.server_close()
        cls.dir.cleanup()

    def pedir(self, ruta, cuerpo=None, origen="propio", host=None):
        url = f"http://127.0.0.1:{self.puerto}{ruta}"
        req = urllib.request.Request(url, data=json.dumps(cuerpo).encode() if cuerpo is not None else None)
        if cuerpo is not None:
            req.add_header("Content-Type", "application/json")
        if origen == "propio":
            req.add_header("Origin", f"http://127.0.0.1:{self.puerto}")
        elif origen:
            req.add_header("Origin", origen)
        if host:
            req.add_header("Host", host)
        try:
            with urllib.request.urlopen(req, timeout=5) as r:
                return r.status, r.read()
        except urllib.error.HTTPError as e:
            with e:
                return e.code, e.read()

    def test_sirve_comun_js(self):
        # Las tres páginas lo cargan: sin él, ni el kanban ni el pueblo arrancan.
        codigo, cuerpo = self.pedir("/comun.js")
        self.assertEqual(codigo, 200)
        self.assertIn(b"window.COMUN", cuerpo)

    def test_sirve_los_datos(self):
        codigo, cuerpo = self.pedir("/datos.js")
        self.assertEqual(codigo, 200)
        self.assertTrue(cuerpo.startswith(b"window.DATOS_TABLERO = "))

    def test_otro_host_no_entra(self):
        self.assertEqual(self.pedir("/datos.js", host="evil.example:80")[0], 403)

    def test_post_desde_otro_origen_se_rechaza(self):
        codigo, _ = self.pedir("/api/cambios", {"cambios": [{"tipo": "hecha", "id": "a-20261102-1"}]}, origen="http://evil.example")
        self.assertEqual(codigo, 403)

    def test_post_sin_origen_se_rechaza(self):
        codigo, _ = self.pedir("/api/cambios", {"cambios": []}, origen=None)
        self.assertEqual(codigo, 403)

    def test_no_sirve_archivos_fuera_de_la_lista(self):
        self.assertEqual(self.pedir("/servidor.py")[0], 404)
        self.assertEqual(self.pedir("/../postulaciones/postulaciones.json")[0], 404)

    def test_preferencias_ida_y_vuelta(self):
        codigo, _ = self.pedir("/api/preferencias", {"preferencias": {"mascota": "gato", "tema": "ninguno"}})
        self.assertEqual(codigo, 200)
        codigo, cuerpo = self.pedir("/api/preferencias")
        self.assertEqual(json.loads(cuerpo)["preferencias"], {"mascota": "gato", "tema": "ninguno"})


if __name__ == "__main__":
    unittest.main()
