[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![Demo do ARA 1398](assets/demo.gif)

<img src="assets/logo.svg" width="110" alt="Logo do ARA 1398">

# ARA 1398 — Explorador de Memória da Internet

**Siga os hiperlinks da web antiga — hubs, páginas órfãs, links-ponte e caminhos mais curtos, só a partir de metadados locais.**

Um agente local e privado que transforma uma lista de páginas e hiperlinks que *você* fornece num grafo explorável: quem é o grande hub, quais páginas estão órfãs, qual hiperlink único segura um canto da web e quantos cliques separam duas memórias. Ele nunca busca uma URL — endereços são rótulos, nada sai da sua máquina.

## O que faz

- **Núcleo de grafo** sobre metadados fornecidos pelo usuário: nós (id, title, url, year, kind) e arestas de hiperlinks.
- **Graus e hubs**: grau de entrada/saída/total por nó, hubs ranqueados.
- **Estrutura**: componentes conexos, órfãos (sem link algum), fontes, becos sem saída, densidade, grau médio, reciprocidade (links mútuos), diâmetro do grafo.
- **Hiperlinks-ponte**: arestas cuja remoção desconecta parte do grafo — os fios frágeis da memória da web.
- **Caminho mais curto** entre dois nós por busca em largura (dirigido, com rota sem direção quando a direção bloqueia o caminho).
- **Curiosidades**: fatos estruturados — maior hub, órfãos, pontes, memória mais antiga→mais nova, becos sem saída, diâmetro.
- **Interface web trilíngue** (inglês padrão, Português, Español) com seletor visível, preferência salva, grafo magenta de hiperlinks como herói, clique para inspecionar nós, buscador de caminhos e explorador de JSON colado.

## Demo (determinística, offline, dados fictícios `.example`)

```console
$ ./bin/ara1398 demo --lang pt
ARA 1398 — Explorador de Memória da Internet (demo, 2026-12-17)
- archive      Snapshot Archive         2006  degree 6 (in 3 / out 3)  https://archive.example/
- blog         Dial-up Diary            2003  degree 4 (in 2 / out 2)  https://diary.example/
- home         Old Home Page            1998  degree 4 (in 2 / out 2)  https://home.example/
...
10 nós · 15 hiperlinks · 2 componentes · densidade 0.1667 · avg degree 3.0 · reciprocity 0.25
hubs: archive (6), blog (4), home (4), webring (4), wiki (4)
órfãos: lost · becos sem saída: guestbook · pontes: archive-mirror, guestbook-home
sem caminho dirigido; rota sem direção: guestbook - home - archive - mirror
```

O arquivo de snapshots é o hub (grau 6), a "Lost Page" de 1997 está órfã e dois hiperlinks-ponte — `guestbook–home` e `archive–mirror` — são tudo que mantém o livro de visitas e o espelho conectados.

![Print do ARA 1398](assets/print.png)

![Gráfico do grafo de hiperlinks](assets/grafico.svg)

## Como rodar

Requer Python 3.10+ (só biblioteca padrão, zero dependências).

```console
./bin/ara1398 demo                          # demo determinística
./bin/ara1398 demo --lang pt                # demo em português (en|pt|es)
./bin/ara1398 explore exemplo/memoria.json  # explore seu arquivo de metadados
./bin/ara1398 explore exemplo/memoria.json --from start --to album
./bin/ara1398 grafico assets/grafico.svg    # regenera o gráfico (determinístico)
./bin/ara1398 serve                         # interface em http://127.0.0.1:13980
./bin/ara1398 --version
make test                                   # testes unitários
make check                                  # testes + diff do gráfico + demo + exemplo
```

Formato de entrada (`exemplo/memoria.json`): `{"nodes": [{"id", "title", "url", "year", "kind"}], "links": [["origem", "destino"], ...], "from": "...", "to": "..."}`. Links também podem ser objetos `{"source": ..., "target": ...}`. Links duplicados são fundidos e auto-loops são contados à parte.

## API (só 127.0.0.1:13980)

| Rota | Descrição |
|---|---|
| `GET /api/health` | `{"ok": true, "agente": "ara1398", "porta": 13980}` |
| `GET /api/demo` | Análise completa do grafo da demo, com curiosidades |
| `POST /api/explore` | Corpo: JSON de nodes/links (`from`/`to` opcionais) → análise completa |

## Testes

```console
python3 -m unittest discover -s tests -v
```

Os testes cobrem o núcleo de grafo (graus, hubs, componentes, pontes, caminhos BFS, densidade, reciprocidade, erros de validação), o determinismo do gráfico, a página trilíngue (mesmo conjunto de chaves i18n em EN/PT/ES, seletor, localStorage) e que os três READMEs existem e se linkam.

## Privacidade

Local e privado por desenho: o servidor escuta só em `127.0.0.1:13980`, sem rede externa, sem CDN e sem telemetria, e **nenhuma URL é buscada** — o agente só lê os metadados que você entrega. Os dados da demo são fictícios (`.example`) com data de referência fixa (2026-12-17).

## Limites honestos

- Ele só explora páginas que você listar; não descobre a web real nem verifica se um endereço existiu.
- A busca de pontes é força bruta exata e é pulada acima de 800 hiperlinks (reportado como `bridges_skipped`); o diâmetro é pulado acima de 200 nós.
- Anos e tipos são aceitos como dados — metadado torto entra, grafo curioso sai.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
