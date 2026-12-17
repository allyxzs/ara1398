[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo de ARA 1398](assets/demo.gif)

<img src="assets/logo.svg" width="110" alt="Logo de ARA 1398">

# ARA 1398 — Explorador de la Memoria de Internet

**Sigue los hipervínculos de la web antigua: centros, páginas huérfanas, enlaces puente y caminos más cortos, solo desde metadatos locales.**

Un agente local y privado que convierte una lista de páginas e hipervínculos que *tú* entregas en un grafo explorable: quién es el gran centro, qué páginas están huérfanas, qué hipervínculo único sostiene un rincón de la web y cuántos clics separan dos memorias. Nunca busca una URL: las direcciones son etiquetas, nada sale de tu máquina.

## Qué hace

- **Núcleo de grafo** sobre metadatos entregados por el usuario: nodos (id, title, url, year, kind) y aristas de hipervínculos.
- **Grados y centros**: grado de entrada/salida/total por nodo, centros ordenados.
- **Estructura**: componentes conexos, huérfanas (sin ningún enlace), fuentes, callejones sin salida, densidad, grado medio, reciprocidad (enlaces mutuos), diámetro del grafo.
- **Hipervínculos puente**: aristas cuya eliminación desconecta parte del grafo, los hilos frágiles de la memoria de la web.
- **Camino más corto** entre dos nodos por búsqueda en anchura (dirigido, con ruta sin dirección cuando la dirección bloquea el paso).
- **Curiosidades**: hechos estructurados: mayor centro, huérfanas, puentes, memoria más antigua→más nueva, callejones sin salida, diámetro.
- **Interfaz web trilingüe** (inglés por defecto, Português, Español) con selector visible, preferencia guardada, grafo magenta de hipervínculos como héroe, clic para inspeccionar nodos, buscador de caminos y explorador de JSON pegado.

## Demo (determinista, sin conexión, datos ficticios `.example`)

```console
$ ./bin/ara1398 demo --lang es
ARA 1398 — Explorador de la Memoria de Internet (demo, 2026-12-17)
- archive      Snapshot Archive         2006  degree 6 (in 3 / out 3)  https://archive.example/
- blog         Dial-up Diary            2003  degree 4 (in 2 / out 2)  https://diary.example/
- home         Old Home Page            1998  degree 4 (in 2 / out 2)  https://home.example/
...
10 nodos · 15 hipervínculos · 2 componentes · densidad 0.1667 · avg degree 3.0 · reciprocity 0.25
centros: archive (6), blog (4), home (4), webring (4), wiki (4)
huérfanas: lost · callejones sin salida: guestbook · puentes: archive-mirror, guestbook-home
sin camino dirigido; ruta sin dirección: guestbook - home - archive - mirror
```

El archivo de instantáneas es el centro (grado 6), la «Lost Page» de 1997 está huérfana y dos hipervínculos puente — `guestbook–home` y `archive–mirror` — son todo lo que mantiene conectados el libro de visitas y el espejo.

![Captura de ARA 1398](assets/print.png)

![Gráfico del grafo de hipervínculos](assets/grafico.svg)

## Cómo ejecutarlo

Requiere Python 3.10+ (solo biblioteca estándar, cero dependencias).

```console
./bin/ara1398 demo                          # demo determinista
./bin/ara1398 demo --lang es                # demo en español (en|pt|es)
./bin/ara1398 explore exemplo/memoria.json  # explora tu archivo de metadatos
./bin/ara1398 explore exemplo/memoria.json --from start --to album
./bin/ara1398 grafico assets/grafico.svg    # regenera el gráfico (determinista)
./bin/ara1398 serve                         # interfaz en http://127.0.0.1:13980
./bin/ara1398 --version
make test                                   # pruebas unitarias
make check                                  # pruebas + diff del gráfico + demo + ejemplo
```

Formato de entrada (`exemplo/memoria.json`): `{"nodes": [{"id", "title", "url", "year", "kind"}], "links": [["origen", "destino"], ...], "from": "...", "to": "..."}`. Los enlaces también pueden ser objetos `{"source": ..., "target": ...}`. Los enlaces duplicados se fusionan y los auto-bucles se cuentan aparte.

## API (solo 127.0.0.1:13980)

| Ruta | Descripción |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1398", "porta": 13980}` |
| `GET /api/demo` | Análisis completo del grafo de la demo, con curiosidades |
| `POST /api/explore` | Cuerpo: JSON de nodes/links (`from`/`to` opcionales) → análisis completo |

## Pruebas

```console
python3 -m unittest discover -s tests -v
```

Las pruebas cubren el núcleo de grafo (grados, centros, componentes, puentes, caminos BFS, densidad, reciprocidad, errores de validación), el determinismo del gráfico, la página trilingüe (mismo conjunto de claves i18n en EN/PT/ES, selector, localStorage) y que los tres README existen y se enlazan.

## Privacidad

Local y privado por diseño: el servidor escucha solo en `127.0.0.1:13980`, sin red externa, sin CDN y sin telemetría, y **nunca se busca una URL**: el agente solo lee los metadatos que entregas. Los datos de la demo son ficticios (`.example`) con fecha de referencia fija (2026-12-17).

## Límites honestos

- Solo explora las páginas que listes; no descubre la web real ni verifica si una dirección existió.
- La búsqueda de puentes es fuerza bruta exacta y se omite sobre 800 hipervínculos (reportado como `bridges_skipped`); el diámetro se omite sobre 200 nodos.
- Los años y tipos se aceptan tal cual: metadato torcido entra, grafo curioso sale.

## Licencia

MIT — Copyright (c) 2026 allyxzs. Ver [LICENSE](LICENSE).
