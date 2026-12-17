"""Core of ARA 1398 Internet Memory Explorer.

Works ONLY on local metadata supplied by the user (nodes + hyperlink
edges described in JSON). It never fetches a URL: addresses are treated
as plain labels, so the whole analysis is offline and private.
"""
import math
from collections import deque

DATE = "2026-12-17"
BRIDGE_EDGE_LIMIT = 800
DIAMETER_NODE_LIMIT = 200


def demo_data():
    """Deterministic fictional web-memory snapshot (all .example)."""
    nodes = [
        {"id": "home", "title": "Old Home Page", "url": "https://home.example/", "year": 1998, "kind": "page"},
        {"id": "webring", "title": "Neighborhood Webring", "url": "https://webring.example/", "year": 1999, "kind": "index"},
        {"id": "forum", "title": "Modem Forum", "url": "https://forum.example/", "year": 2001, "kind": "forum"},
        {"id": "blog", "title": "Dial-up Diary", "url": "https://diary.example/", "year": 2003, "kind": "blog"},
        {"id": "wiki", "title": "Community Wiki", "url": "https://wiki.example/", "year": 2005, "kind": "wiki"},
        {"id": "archive", "title": "Snapshot Archive", "url": "https://archive.example/", "year": 2006, "kind": "archive"},
        {"id": "photos", "title": "Photo Album", "url": "https://photos.example/", "year": 2004, "kind": "gallery"},
        {"id": "guestbook", "title": "Guestbook", "url": "https://guestbook.example/", "year": 2000, "kind": "guestbook"},
        {"id": "mirror", "title": "Mirror Copy", "url": "https://mirror.example/", "year": 2008, "kind": "mirror"},
        {"id": "lost", "title": "Lost Page", "url": "https://lost.example/", "year": 1997, "kind": "page"},
    ]
    links = [
        ["home", "webring"], ["webring", "home"], ["webring", "forum"],
        ["webring", "blog"], ["forum", "blog"], ["blog", "wiki"],
        ["blog", "photos"], ["wiki", "archive"], ["wiki", "forum"],
        ["archive", "home"], ["archive", "wiki"], ["archive", "mirror"],
        ["photos", "archive"], ["mirror", "archive"], ["home", "guestbook"],
    ]
    return {"nodes": nodes, "links": links, "from": "guestbook", "to": "mirror"}


def _norm_link(link):
    if isinstance(link, dict):
        src = link.get("source", link.get("from"))
        dst = link.get("target", link.get("to"))
    elif isinstance(link, (list, tuple)) and len(link) == 2:
        src, dst = link
    else:
        raise ValueError(f"bad link: {link!r}")
    if not src or not dst:
        raise ValueError(f"bad link: {link!r}")
    return str(src), str(dst)


def normalize(data):
    """Validate metadata; return (nodes_by_id, directed_edges, self_loops)."""
    if not isinstance(data, dict):
        raise ValueError("expected an object with nodes and links")
    raw_nodes = data.get("nodes")
    if not raw_nodes:
        raise ValueError("no nodes")
    nodes = {}
    for n in raw_nodes:
        if not isinstance(n, dict) or not n.get("id"):
            raise ValueError("node without id")
        nid = str(n["id"])
        if nid in nodes:
            raise ValueError(f"duplicate node id: {nid}")
        year = n.get("year")
        if year is not None and not (1900 <= int(year) <= 2100):
            raise ValueError(f"bad year for {nid}: {year}")
        nodes[nid] = {
            "id": nid,
            "title": str(n.get("title") or nid),
            "url": str(n.get("url") or ""),
            "year": int(year) if year is not None else None,
            "kind": str(n.get("kind") or "page"),
        }
    edges, seen, self_loops = [], set(), 0
    for link in data.get("links") or []:
        src, dst = _norm_link(link)
        for end in (src, dst):
            if end not in nodes:
                raise ValueError(f"link to unknown node: {end}")
        if src == dst:
            self_loops += 1
            continue
        if (src, dst) in seen:
            continue
        seen.add((src, dst))
        edges.append((src, dst))
    return nodes, sorted(edges), self_loops


def _adjacency(nodes, edges, directed=True):
    adj = {nid: set() for nid in nodes}
    for src, dst in edges:
        adj[src].add(dst)
        if not directed:
            adj[dst].add(src)
    return {k: sorted(v) for k, v in adj.items()}


def components(nodes, edges):
    """Undirected connected components, largest first, ids sorted."""
    adj = _adjacency(nodes, edges, directed=False)
    seen, comps = set(), []
    for start in sorted(nodes):
        if start in seen:
            continue
        comp, queue = [], deque([start])
        seen.add(start)
        while queue:
            cur = queue.popleft()
            comp.append(cur)
            for nxt in adj[cur]:
                if nxt not in seen:
                    seen.add(nxt)
                    queue.append(nxt)
        comps.append(sorted(comp))
    return sorted(comps, key=lambda c: (-len(c), c))


def shortest_path(nodes, edges, start, goal, directed=True):
    """Breadth-first shortest path; [] when unreachable, [start] if equal."""
    for end in (start, goal):
        if end not in nodes:
            raise ValueError(f"unknown node: {end}")
    if start == goal:
        return [start]
    adj = _adjacency(nodes, edges, directed=directed)
    prev, queue = {start: None}, deque([start])
    while queue:
        cur = queue.popleft()
        for nxt in adj[cur]:
            if nxt in prev:
                continue
            prev[nxt] = cur
            if nxt == goal:
                path = [goal]
                while prev[path[-1]] is not None:
                    path.append(prev[path[-1]])
                return list(reversed(path))
            queue.append(nxt)
    return []


def bridges(nodes, edges):
    """Undirected bridges of the simple graph (brute force, small graphs).

    An edge whose removal increases the number of connected components:
    the single hyperlink keeping a corner of the old web attached.
    """
    undirected = sorted({tuple(sorted(e)) for e in edges})
    base = len(components(nodes, edges))
    found = []
    for edge in undirected:
        rest = [e for e in edges if tuple(sorted(e)) != edge]
        if len(components(nodes, rest)) > base:
            found.append(list(edge))
    return found


def _diameter(nodes, edges):
    if len(nodes) > DIAMETER_NODE_LIMIT:
        return None
    adj = _adjacency(nodes, edges, directed=False)
    best = 0
    for start in nodes:
        dist, queue = {start: 0}, deque([start])
        while queue:
            cur = queue.popleft()
            for nxt in adj[cur]:
                if nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    best = max(best, dist[nxt])
                    queue.append(nxt)
    return best


def analyze(data):
    nodes, edges, self_loops = normalize(data)
    n, m = len(nodes), len(edges)
    in_deg = {nid: 0 for nid in nodes}
    out_deg = {nid: 0 for nid in nodes}
    for src, dst in edges:
        out_deg[src] += 1
        in_deg[dst] += 1
    degree = {nid: in_deg[nid] + out_deg[nid] for nid in nodes}
    ranked = sorted(nodes, key=lambda nid: (-degree[nid], nid))
    comps = components(nodes, edges)
    unordered = {tuple(sorted(e)) for e in edges}
    edge_set = set(edges)
    mutual = sum(1 for a, b in unordered if (a, b) in edge_set and (b, a) in edge_set)
    skip_bridges = m > BRIDGE_EDGE_LIMIT
    found_bridges = [] if skip_bridges else bridges(nodes, edges)
    years = [v["year"] for v in nodes.values() if v["year"] is not None]
    start, goal = data.get("from"), data.get("to")
    path = undirected_path = []
    if start and goal:
        path = shortest_path(nodes, edges, str(start), str(goal), directed=True)
        if not path:
            undirected_path = shortest_path(nodes, edges, str(start), str(goal), directed=False)
    node_rows = [dict(nodes[nid], in_degree=in_deg[nid], out_degree=out_deg[nid],
                      degree=degree[nid]) for nid in ranked]
    return {
        "agent": "ara1398", "date": DATE,
        "node_count": n, "edge_count": m, "self_loops": self_loops,
        "density": round(m / (n * (n - 1)), 4) if n > 1 else 0.0,
        "avg_degree": round(sum(degree.values()) / n, 2),
        "reciprocity": round(mutual / len(unordered), 4) if unordered else 0.0,
        "component_count": len(comps),
        "components": comps,
        "largest_component": len(comps[0]) if comps else 0,
        "diameter": _diameter(nodes, edges),
        "hubs": [{"id": nid, "degree": degree[nid], "in_degree": in_deg[nid],
                  "out_degree": out_deg[nid]} for nid in ranked[:5] if degree[nid] > 0],
        "orphans": sorted(nid for nid in nodes if degree[nid] == 0),
        "sources": sorted(nid for nid in nodes if in_deg[nid] == 0 and out_deg[nid] > 0),
        "sinks": sorted(nid for nid in nodes if out_deg[nid] == 0 and in_deg[nid] > 0),
        "bridges": found_bridges, "bridges_skipped": skip_bridges,
        "oldest": min((v for v in nodes.values() if v["year"] is not None),
                      key=lambda v: (v["year"], v["id"]), default=None),
        "newest": max((v for v in nodes.values() if v["year"] is not None),
                      key=lambda v: (v["year"], v["id"]), default=None),
        "year_span": (max(years) - min(years)) if years else None,
        "path_from": start, "path_to": goal,
        "path": path, "undirected_path": undirected_path,
        "nodes": node_rows,
        "links": [list(e) for e in edges],
    }


def curiosities(summary):
    """Structured curiosity facts (codes + values) for CLI/UI localization."""
    out = []
    if summary["hubs"]:
        h = summary["hubs"][0]
        out.append({"code": "hub", "id": h["id"], "degree": h["degree"]})
    if summary["orphans"]:
        out.append({"code": "orphans", "ids": summary["orphans"],
                    "count": len(summary["orphans"])})
    if summary["bridges"]:
        out.append({"code": "bridges", "edges": summary["bridges"],
                    "count": len(summary["bridges"])})
    if summary["oldest"] and summary["newest"]:
        out.append({"code": "span", "oldest": summary["oldest"]["id"],
                    "oldest_year": summary["oldest"]["year"],
                    "newest": summary["newest"]["id"],
                    "newest_year": summary["newest"]["year"]})
    if summary["sinks"]:
        out.append({"code": "sinks", "ids": summary["sinks"],
                    "count": len(summary["sinks"])})
    if summary["diameter"]:
        out.append({"code": "diameter", "value": summary["diameter"]})
    return out


def chart_svg(data):
    """Deterministic hyperlink-graph chart generated by this code itself."""
    summary = analyze(data)
    rows = summary["nodes"]
    cx, cy, radius = 450, 320, 215
    pos = {}
    for i, row in enumerate(rows):
        ang = -math.pi / 2 + 2 * math.pi * i / max(len(rows), 1)
        pos[row["id"]] = (cx + radius * math.cos(ang), cy + radius * math.sin(ang))
    bridge_set = {tuple(b) for b in summary["bridges"]}
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="900" height="640" viewBox="0 0 900 640">',
        '<rect width="900" height="640" fill="#160512"/>',
        '<text x="36" y="52" fill="#fdf4ff" font-family="sans-serif" font-size="27" '
        'font-weight="700">ARA 1398 — Internet Memory Explorer</text>',
        f'<text x="36" y="82" fill="#f0abfc" font-family="sans-serif" font-size="16">'
        f'{summary["node_count"]} nodes · {summary["edge_count"]} hyperlinks · '
        f'{summary["component_count"]} components · density {summary["density"]}</text>',
    ]
    for src, dst in summary["links"]:
        x1, y1 = pos[src]
        x2, y2 = pos[dst]
        is_bridge = tuple(sorted((src, dst))) in bridge_set
        color = "#facc15" if is_bridge else "#e879f9"
        width = 3.5 if is_bridge else 1.8
        parts.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" '
                     f'stroke="{color}" stroke-width="{width}" opacity="0.75"/>')
    for row in rows:
        x, y = pos[row["id"]]
        r = 13 + 3 * row["degree"]
        fill = "#701a75" if row["degree"] == 0 else "#d946ef"
        parts.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" '
                     f'stroke="#fdf4ff" stroke-width="2"/>')
        parts.append(f'<text x="{x:.1f}" y="{y + r + 17:.1f}" fill="#fae8ff" '
                     f'font-family="sans-serif" font-size="13" text-anchor="middle">'
                     f'{row["id"]} ({row["degree"]})</text>')
    parts.append('<text x="36" y="612" fill="#c084fc" font-family="sans-serif" '
                 'font-size="13">local metadata only · no URL is ever fetched · '
                 'yellow = bridge hyperlink</text>')
    parts.append("</svg>")
    return "\n".join(parts) + "\n"
