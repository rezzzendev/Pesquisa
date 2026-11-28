#!/usr/bin/env python3
"""
metricas_desempenho.py - Análise de desempenho (performance analysis) da base WoS
e tabela de termos por cluster, conforme o protocolo bibliométrico
(Donthu et al., 2021; Moraes; Kafure, 2020).

Uso:  python3 analise/metricas_desempenho.py wos_completo.txt resultados

Gera em <saida>/tabelas/:
  desempenho.txt             métricas de publicação, citação e colaboração (texto)
  autores.csv                autores com mais documentos (nome como na WoS)
  instituicoes.csv           instituições com mais documentos (campo C1)
  mais_citados.csv           documentos mais citados (Times Cited da WoS)
  clusters_palavras_chave.csv  20 termos mais frequentes de cada cluster do mapa
                               (lido de <saida>/mapas/palavras_chave_map.txt)
"""
import csv
import os
import re
import sys
from collections import Counter, defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gerar_redes import campo, ler_registros  # noqa: E402

TOP = 20


def instituicoes(rec):
    """Instituições distintas do documento (1º segmento de cada endereço C1)."""
    out = set()
    for linha in rec.get("C1", []):
        end = re.sub(r"^\[[^\]]*\]\s*", "", linha)      # remove "[Autores] "
        inst = end.split(",")[0].strip()
        if inst:
            out.add(inst)
    return out


def h_index(citacoes):
    c = sorted(citacoes, reverse=True)
    return sum(1 for i, v in enumerate(c, 1) if v >= i)


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    entrada, saida = sys.argv[1], sys.argv[2]
    tab = os.path.join(saida, "tabelas")
    os.makedirs(tab, exist_ok=True)

    docs = []
    autores, insts = Counter(), Counter()
    for r in ler_registros(entrada):
        au = r.get("AU", [])
        tc = int(campo(r, "TC") or 0)
        docs.append({"ano": campo(r, "PY"), "tc": tc, "n_au": len(au), "titulo": campo(r, "TI"),
                     "fonte": campo(r, "SO"), "doi": campo(r, "DI"), "autores": "; ".join(au[:3]) +
                     ("; et al." if len(au) > 3 else "")})
        autores.update(set(au))
        insts.update(instituicoes(r))

    n = len(docs)
    tcs = [d["tc"] for d in docs]
    anos = Counter(d["ano"] for d in docs if d["ano"])
    anos_ativos = len(anos)
    solo = sum(1 for d in docs if d["n_au"] == 1)
    n_autorias = sum(d["n_au"] for d in docs)
    citados = sum(1 for v in tcs if v > 0)

    with open(os.path.join(tab, "autores.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["autor", "documentos"])
        w.writerows(autores.most_common(50))
    with open(os.path.join(tab, "instituicoes.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["instituicao", "documentos"])
        w.writerows(insts.most_common(50))
    mais = sorted(docs, key=lambda d: -d["tc"])[:30]
    with open(os.path.join(tab, "mais_citados.csv"), "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["citacoes", "ano", "autores", "titulo", "fonte", "doi"])
        for d in mais:
            w.writerow([d["tc"], d["ano"], d["autores"], d["titulo"], d["fonte"], d["doi"]])

    # termos por cluster (mapa final do VOSviewer)
    mapa = os.path.join(saida, "mapas", "palavras_chave_map.txt")
    clusters = defaultdict(list)
    if os.path.exists(mapa):
        with open(mapa, encoding="utf-8-sig") as f:
            for d in csv.DictReader(f, delimiter="\t"):
                clusters[int(d["cluster"])].append((float(d["weight<Occurrences>"]), d["label"]))
        ordem = sorted(clusters)
        listas = {c: [l for _, l in sorted(clusters[c], reverse=True)[:TOP]] for c in ordem}
        with open(os.path.join(tab, "clusters_palavras_chave.csv"), "w", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            w.writerow([f"Cluster {c}" for c in ordem])
            for i in range(TOP):
                w.writerow([listas[c][i] if i < len(listas[c]) else "" for c in ordem])

    linhas = [
        "ANÁLISE DE DESEMPENHO (performance analysis)", "",
        "Métricas de publicação",
        f"  total de publicações ............................ {n}",
        f"  número de autores distintos ..................... {len(autores)}",
        f"  publicações com um único autor .................. {solo} ({100*solo/n:.1f}%)",
        f"  publicações em coautoria ........................ {n-solo} ({100*(n-solo)/n:.1f}%)",
        f"  anos em atividade ............................... {anos_ativos} ({min(anos)}–{max(anos)})",
        f"  publicações por ano ............................. ver producao_por_ano.csv "
        f"(pico: {anos.most_common(1)[0][0]}, {anos.most_common(1)[0][1]} docs)",
        "",
        "Métricas de citação",
        f"  total de citações (Times Cited WoS) ............. {sum(tcs)}",
        f"  média de citações por publicação ................ {sum(tcs)/n:.2f}",
        "",
        "Índices de publicação e citação",
        f"  média de autores por publicação (colaboração) ... {n_autorias/n:.2f}",
        f"  publicações citadas ao menos uma vez ............ {citados} ({100*citados/n:.1f}%)",
        f"  h-index do conjunto ............................. {h_index(tcs)}",
        "",
        "Top 10 autores (documentos): " + "; ".join(f"{a} ({c})" for a, c in autores.most_common(10)),
        "Top 10 instituições (documentos): " + "; ".join(f"{a} ({c})" for a, c in insts.most_common(10)),
        "Top 5 mais citados: " + " | ".join(f"{d['autores']} ({d['ano']}) {d['tc']} cit." for d in mais[:5]),
    ]
    with open(os.path.join(tab, "desempenho.txt"), "w", encoding="utf-8") as f:
        f.write("\n".join(linhas) + "\n")
    print("\n".join(linhas))


if __name__ == "__main__":
    main()
