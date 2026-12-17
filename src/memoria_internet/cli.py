import argparse, json, sys
from .core import analyze, chart_svg, curiosities, demo_data
from .server import serve

TITLES = {"en": "ARA 1398 — Internet Memory Explorer (demo, 2026-12-17)",
          "pt": "ARA 1398 — Explorador de Memória da Internet (demo, 2026-12-17)",
          "es": "ARA 1398 — Explorador de la Memoria de Internet (demo, 2026-12-17)"}
LABELS = {
    "en": dict(nodes="nodes", links="hyperlinks", comps="components", density="density",
               hubs="hubs", orphans="orphans", sinks="dead ends", bridges="bridges",
               path="shortest directed path", undirected="undirected route", nopath="no directed path"),
    "pt": dict(nodes="nós", links="hiperlinks", comps="componentes", density="densidade",
               hubs="hubs", orphans="órfãos", sinks="becos sem saída", bridges="pontes",
               path="caminho dirigido mais curto", undirected="rota sem direção", nopath="sem caminho dirigido"),
    "es": dict(nodes="nodos", links="hipervínculos", comps="componentes", density="densidad",
               hubs="centros", orphans="huérfanas", sinks="callejones sin salida", bridges="puentes",
               path="camino dirigido más corto", undirected="ruta sin dirección", nopath="sin camino dirigido"),
}

def show(summary, lang="en"):
    lab = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for n in summary["nodes"]:
        print(f"- {n['id']:<12} {n['title']:<24} {n['year'] or '----'}  "
              f"degree {n['degree']} (in {n['in_degree']} / out {n['out_degree']})  {n['url']}")
    print(f"{summary['node_count']} {lab['nodes']} · {summary['edge_count']} {lab['links']} · "
          f"{summary['component_count']} {lab['comps']} · {lab['density']} {summary['density']} · "
          f"avg degree {summary['avg_degree']} · reciprocity {summary['reciprocity']}")
    print(f"{lab['hubs']}: " + ", ".join(f"{h['id']} ({h['degree']})" for h in summary["hubs"]))
    print(f"{lab['orphans']}: {', '.join(summary['orphans']) or '-'} · "
          f"{lab['sinks']}: {', '.join(summary['sinks']) or '-'} · "
          f"{lab['bridges']}: {', '.join(a + '-' + b for a, b in summary['bridges']) or '-'}")
    if summary["path"]:
        print(f"{lab['path']}: {' -> '.join(summary['path'])}")
    elif summary["undirected_path"]:
        print(f"{lab['nopath']}; {lab['undirected']}: {' - '.join(summary['undirected_path'])}")
    elif summary["path_from"]:
        print(lab["nopath"])
    for fact in curiosities(summary):
        print("curiosity:", json.dumps(fact, ensure_ascii=False, sort_keys=True))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1398 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1398")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "explore", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    ap.add_argument("--from", dest="from_", default=None)
    ap.add_argument("--to", dest="to", default=None)
    a = ap.parse_args(argv)
    if a.cmd == "demo":
        data = demo_data()
        if a.from_:
            data["from"] = a.from_
        if a.to:
            data["to"] = a.to
        show(analyze(data), a.lang); return 0
    if a.cmd == "explore":
        if not a.arg:
            print("usage: ara1398 explore exemplo/memoria.json", file=sys.stderr); return 2
        with open(a.arg, encoding="utf-8") as f:
            data = json.load(f)
        if a.from_:
            data["from"] = a.from_
        if a.to:
            data["to"] = a.to
        show(analyze(data), a.lang); return 0
    if a.cmd == "grafico":
        out = a.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_data()))
        print("wrote", out); return 0
    if a.cmd == "serve":
        serve(); return 0
    return 2
