import json, os, re, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from memoria_internet.core import (analyze, bridges, chart_svg, components,
                                   curiosities, demo_data, normalize, shortest_path)
from memoria_internet.web import PAGE

ROOT = os.path.join(os.path.dirname(__file__), "..")

class TestGraph(unittest.TestCase):
    def test_demo(self):
        s = analyze(demo_data())
        self.assertEqual(s["node_count"], 10)
        self.assertEqual(s["edge_count"], 15)
        self.assertEqual(s["component_count"], 2)
        self.assertEqual(s["largest_component"], 9)
        self.assertEqual(s["density"], 0.1667)
        self.assertEqual(s["avg_degree"], 3.0)
        self.assertEqual(s["reciprocity"], 0.25)
        self.assertEqual(s["diameter"], 3)
        self.assertEqual(s["hubs"][0], {"id": "archive", "degree": 6,
                                        "in_degree": 3, "out_degree": 3})
        self.assertEqual(s["orphans"], ["lost"])
        self.assertEqual(s["sinks"], ["guestbook"])
        self.assertEqual(s["bridges"], [["archive", "mirror"], ["guestbook", "home"]])
        self.assertEqual(s["oldest"]["id"], "lost")
        self.assertEqual(s["newest"]["id"], "mirror")
        self.assertEqual(s["year_span"], 11)

    def test_path_bfs(self):
        nodes, edges, _ = normalize(demo_data())
        self.assertEqual(shortest_path(nodes, edges, "home", "mirror"),
                         ["home", "webring", "blog", "photos", "archive", "mirror"])
        self.assertEqual(shortest_path(nodes, edges, "archive", "guestbook"),
                         ["archive", "home", "guestbook"])
        self.assertEqual(shortest_path(nodes, edges, "guestbook", "mirror"), [])
        self.assertEqual(shortest_path(nodes, edges, "guestbook", "mirror", directed=False),
                         ["guestbook", "home", "archive", "mirror"])
        self.assertEqual(shortest_path(nodes, edges, "home", "home"), ["home"])
        with self.assertRaises(ValueError):
            shortest_path(nodes, edges, "home", "nope")
        s = analyze(demo_data())
        self.assertEqual(s["path"], [])
        self.assertEqual(s["undirected_path"], ["guestbook", "home", "archive", "mirror"])

    def test_components_and_bridges(self):
        data = {"nodes": [{"id": c} for c in "abcd"],
                "links": [["a", "b"], ["b", "c"], ["c", "a"], ["c", "d"]]}
        nodes, edges, _ = normalize(data)
        self.assertEqual(components(nodes, edges), [["a", "b", "c", "d"]])
        self.assertEqual(bridges(nodes, edges), [["c", "d"]])

    def test_normalize_dedup_selfloop_dict_links(self):
        data = {"nodes": [{"id": "a"}, {"id": "b"}],
                "links": [{"source": "a", "target": "b"}, ["a", "b"], ["a", "a"]]}
        s = analyze(data)
        self.assertEqual(s["edge_count"], 1)
        self.assertEqual(s["self_loops"], 1)
        self.assertEqual(s["density"], 0.5)
        self.assertEqual(s["sources"], ["a"])
        self.assertEqual(s["sinks"], ["b"])

    def test_errors(self):
        with self.assertRaises(ValueError):
            analyze({"nodes": [], "links": []})
        with self.assertRaises(ValueError):
            analyze({"nodes": [{"id": "a"}, {"id": "a"}], "links": []})
        with self.assertRaises(ValueError):
            analyze({"nodes": [{"id": "a"}], "links": [["a", "ghost"]]})
        with self.assertRaises(ValueError):
            analyze({"nodes": [{"id": "a", "year": 1200}], "links": []})
        with self.assertRaises(ValueError):
            analyze({"nodes": [{"title": "no id"}], "links": []})

    def test_curiosities(self):
        codes = [c["code"] for c in curiosities(analyze(demo_data()))]
        self.assertEqual(codes, ["hub", "orphans", "bridges", "span", "sinks", "diameter"])

    def test_chart_deterministic(self):
        self.assertEqual(chart_svg(demo_data()), chart_svg(demo_data()))
        svg = chart_svg(demo_data())
        self.assertIn("archive (6)", svg)
        self.assertIn("#facc15", svg)  # bridge highlight

    def test_trilingual_page(self):
        for needle in ["en:{", "pt:{", "es:{", "localStorage", "ara1398-lang",
                       'data-lang="en"', 'data-lang="pt"', 'data-lang="es"',
                       "document.documentElement.lang"]:
            self.assertIn(needle, PAGE)
        blocks = {}
        for lang in ("en", "pt", "es"):
            m = re.search(lang + r":\{(.*?)\n\}", PAGE, re.S)
            self.assertIsNotNone(m, lang)
            blocks[lang] = set(re.findall(r'(\w+):"', m.group(1)))
        self.assertEqual(blocks["en"], blocks["pt"])
        self.assertEqual(blocks["en"], blocks["es"])
        self.assertGreaterEqual(len(blocks["en"]), 30)

    def test_readmes(self):
        for f in ["README.md", "README.pt-BR.md", "README.es.md"]:
            with open(os.path.join(ROOT, f), encoding="utf-8") as fh:
                txt = fh.read()
            for link in ["README.md", "README.pt-BR.md", "README.es.md",
                         "assets/demo.gif", "assets/print.png", "assets/grafico.svg",
                         "13980", "/api/explore"]:
                self.assertIn(link, txt, f)

    def test_example_file(self):
        with open(os.path.join(ROOT, "exemplo/memoria.json"), encoding="utf-8") as fh:
            s = analyze(json.load(fh))
        self.assertEqual(s["node_count"], 6)
        self.assertEqual(s["path"], ["start", "index", "archive"])

if __name__ == "__main__":
    unittest.main()
