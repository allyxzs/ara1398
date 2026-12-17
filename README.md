[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![ARA 1398 demo](assets/demo.gif)

<img src="assets/logo.svg" width="110" alt="ARA 1398 logo">

# ARA 1398 — Internet Memory Explorer

**Follow the hyperlinks of the old web — hubs, orphan pages, bridge links and shortest paths, from local metadata only.**

A local, private agent that turns a list of pages and hyperlinks *you* provide into a graph you can explore: who is the great hub, which pages are orphaned, which single hyperlink holds a corner of the web together, and how many clicks separate two memories. It never fetches a URL — addresses are labels, nothing leaves your machine.

## What it does

- **Graph core** over user-supplied metadata: nodes (id, title, url, year, kind) and hyperlink edges.
- **Degrees and hubs**: in/out/total degree per node, top hubs ranked.
- **Structure**: connected components, orphans (no links at all), sources, dead ends (sinks), density, average degree, reciprocity (mutual links), graph diameter.
- **Bridge hyperlinks**: edges whose removal disconnects part of the graph — the fragile threads of web memory.
- **Shortest path** between two nodes by breadth-first search (directed, with an undirected fallback route when direction blocks the way).
- **Curiosities**: structured facts — biggest hub, orphans, bridges, oldest→newest memory span, dead ends, diameter.
- **Trilingual web UI** (English default, Português, Español) with a visible selector, saved preference, magenta hyperlink-graph hero, click-to-inspect nodes, path finder and a paste-your-own-JSON explorer.

## Demo (deterministic, offline, fictional `.example` data)

```console
$ ./bin/ara1398 demo
ARA 1398 — Internet Memory Explorer (demo, 2026-12-17)
- archive      Snapshot Archive         2006  degree 6 (in 3 / out 3)  https://archive.example/
- blog         Dial-up Diary            2003  degree 4 (in 2 / out 2)  https://diary.example/
- home         Old Home Page            1998  degree 4 (in 2 / out 2)  https://home.example/
...
10 nodes · 15 hyperlinks · 2 components · density 0.1667 · avg degree 3.0 · reciprocity 0.25
hubs: archive (6), blog (4), home (4), webring (4), wiki (4)
orphans: lost · dead ends: guestbook · bridges: archive-mirror, guestbook-home
no directed path; undirected route: guestbook - home - archive - mirror
```

The snapshot archive is the hub (degree 6), the 1997 "Lost Page" is orphaned, and two bridge hyperlinks — `guestbook–home` and `archive–mirror` — are all that keep the guestbook and the mirror attached.

![ARA 1398 print](assets/print.png)

![Hyperlink graph chart](assets/grafico.svg)

## How to run

Requires Python 3.10+ (standard library only, zero dependencies).

```console
./bin/ara1398 demo                          # deterministic demo
./bin/ara1398 demo --lang pt                # demo in Portuguese (en|pt|es)
./bin/ara1398 explore exemplo/memoria.json  # explore your metadata file
./bin/ara1398 explore exemplo/memoria.json --from start --to album
./bin/ara1398 grafico assets/grafico.svg    # regenerate the chart (deterministic)
./bin/ara1398 serve                         # web UI at http://127.0.0.1:13980
./bin/ara1398 --version
make test                                   # unit tests
make check                                  # tests + chart diff + demo + example
```

Input format (`exemplo/memoria.json`): `{"nodes": [{"id", "title", "url", "year", "kind"}], "links": [["source", "target"], ...], "from": "...", "to": "..."}`. Links may also be objects `{"source": ..., "target": ...}`. Duplicate links are merged and self-loops are counted separately.

## API (127.0.0.1:13980 only)

| Route | Description |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1398", "porta": 13980}` |
| `GET /api/demo` | Full analysis of the demo graph, including curiosities |
| `POST /api/explore` | Body: nodes/links JSON (optional `from`/`to`) → full analysis |

## Tests

```console
python3 -m unittest discover -s tests -v
```

Tests cover the graph core (degrees, hubs, components, bridges, BFS paths, density, reciprocity, validation errors), chart determinism, the trilingual page (same i18n key set in EN/PT/ES, selector, localStorage) and that the three READMEs exist and link each other.

## Privacy

Local and private by design: the server binds only to `127.0.0.1:13980`, there is no external network, no CDN and no telemetry, and **no URL is ever fetched** — the agent only reads metadata you hand it. Demo data is fictional (`.example`) with a fixed reference date (2026-12-17).

## Honest limits

- It can only explore pages you list; it cannot discover the real web or verify that an address ever existed.
- Bridge search is exact brute force and is skipped above 800 hyperlinks (reported as `bridges_skipped`); diameter is skipped above 200 nodes.
- Years and kinds are taken as given — garbage metadata in, curious graph out.

## License

MIT — Copyright (c) 2026 allyxzs. See [LICENSE](LICENSE).
