"""Verifica los ejemplos documentales. No ejecuta el programa de pista."""
import csv
import json
from copy import deepcopy
from pathlib import Path
from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parents[1]
if not __debug__:
    raise RuntimeError("Ejecutar sin -O para habilitar las comprobaciones")


def leer(nombre):
    return json.loads((ROOT / "contratos" / nombre).read_text(encoding="utf-8"))


def zona(distancia, error):
    def puntos(mm):
        return 15 if mm <= 20 else 8 if mm <= 50 else 0
    inferior, superior = puntos(distancia - error), puntos(distancia + error)
    return inferior if inferior == superior else None


schema = leer("eventos.schema.json")
Draft202012Validator.check_schema(schema)
v = Draft202012Validator(schema)
ejemplo = leer("ejemplos.json")
eventos = ejemplo["events"]
assert set(schema["$defs"]) == {e["type"] for e in eventos}
por_id = {}
secuencias = {}
enlaces = {}
for evento in eventos:
    v.validate(evento)
    assert evento["event_id"] not in por_id
    por_id[evento["event_id"]] = evento
    origen = evento["session_id"], evento["producer_id"]
    assert evento["seq"] > secuencias.get(origen, 0)
    secuencias[origen] = evento["seq"]
    datos = evento["payload"]
    if "start_us" in datos:
        assert datos["start_us"] < datos["end_us"]
    if evento["type"] == "IdentityLink":
        clave = datos["link_id"]
        assert evento["revision"] == enlaces.get(clave, 0) + 1
        enlaces[clave] = evento["revision"]

# Casos negativos de estructura y compatibilidad.
fallos = [
    ("Observation", {"generation": 0}),
    ("TrackSample", {"drift_deg": 180}),
    ("TrackSample", {"observations": []}),
    ("ZoneEvent", {"decision": "review", "points": 15}),
    ("Score", {"total": 101}),
    ("Score", {"status": "review", "total": 85}),
    ("MediaSegment", {"timescale": 0}),
    ("IdentityLink", {"status": "confirmed", "driver_id": None}),
]
for tipo, cambio in fallos:
    malo = deepcopy(next(e for e in eventos if e["type"] == tipo))
    malo["payload"].update(cambio)
    assert not v.is_valid(malo), cambio
assert not v.is_valid(dict(eventos[0], schema="2.0"))
assert v.is_valid(dict(eventos[0], schema="1.1", extra=True))

clip = por_id["e4"]
z = clip["payload"]
assert z["start_us"] <= clip["t_us"] < z["end_us"]
assert por_id["e3"]["payload"]["state"] == "observed"
assert por_id["e3"]["payload"]["observations"] == ["e1", "e2"]
assert zona(z["value"], z["error"]) == z["points"] == 15
assert zona(18, 4) is None
assert [zona(x, 0) for x in (20, 21, 50, 51)] == [15, 8, 8, 0]
medios = [e["payload"] for e in eventos if e["type"] == "MediaSegment"]
assert len({m["camera_id"] for m in medios}) == 2
for m in medios:
    assert m["start_us"] <= clip["t_us"] < m["end_us"]
    pts = m["pts0"] + (clip["t_us"] - m["start_us"]) * m["timescale"] / 1_000_000
    assert pts == 108000

resumen = ejemplo["summary"]
nota = por_id["e7"]["payload"]
assert nota["evidence"] == [clip["event_id"], resumen["id"]]
assert nota["line"] == z["points"] + 15 * resumen["exterior"] + 10 * resumen["line"]
assert nota["angle"] == 25 * resumen["angle"] + 5 * resumen["stability"]
assert nota["style"] == (resumen["initiation"] + resumen["transitions"]
                         + 10 * resumen["continuity"] + resumen["smoothness"])
assert nota["penalty"] == resumen["penalty"]
assert nota["total"] == nota["line"] + nota["angle"] + nota["style"] - nota["penalty"] == 85


def consumir(flujo):
    vistos, vinculos, notas = {}, {}, {}
    for e in flujo:
        if e["event_id"] in vistos:
            assert vistos[e["event_id"]] == e
            continue
        vistos[e["event_id"]] = e
        if e["type"] not in ("IdentityLink", "Score"):
            continue
        p = e["payload"]
        clave = e["session_id"], e["heat_id"], e["run_id"], p["track_id"]
        destino = notas if e["type"] == "Score" else vinculos
        if e["revision"] > destino.get(clave, (0, None))[0]:
            destino[clave] = (e["revision"], p)
    return notas, vinculos


base = consumir(eventos[:7])[0]
desconocido = dict(eventos[0], type="OtroTipo", event_id="e11")
for flujo in (eventos, eventos * 2, list(reversed(eventos)) + [desconocido]):
    notas, vinculos = consumir(flujo)
    assert notas == base and len(notas) == 1
    assert vinculos[next(iter(notas))][1]["driver_id"] == "p2"
assert next(iter(consumir(eventos[:9])[1].values()))[1]["status"] == "revoked"

with (ROOT / "pruebas/matriz_aceptacion.csv").open(encoding="utf-8-sig", newline="") as f:
    filas = list(csv.DictReader(f, delimiter=";"))
esperados = {f"{grupo}{i:02}" for grupo, n in zip("ABCDEX", [7, 8, 9, 6, 3, 7])
             for i in range(1, n + 1)}
assert len(filas) == 40 and {r["ID"] for r in filas} == esperados
assert sum(r["Alcance"] == "V1" for r in filas) == 33
doc = (ROOT / "docs/RCVision_02_Funciones_y_cierre.md").read_text(encoding="utf-8")
for r in filas:
    assert f'| {r["ID"]}|{r["Prueba"]}|{r["Criterio y evidencia"]} |' in doc
print("OK. 6 tipos, 10 ejemplos, 9 rechazos, R1 = 85,0, dos vistas y 40 casos documentados.")
