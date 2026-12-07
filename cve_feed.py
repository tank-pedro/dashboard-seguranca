# -*- coding: utf-8 -*-
"""
Feed público de CVEs recentes (fonte: NVD - National Vulnerability Database).

Este script busca as CVEs mais recentes na API pública do NVD
(https://services.nvd.nist.gov/rest/json/cves/2.0) sem usar chave de API
e salva o resultado em "cves-recentes.json".

O que é uma CVE?
    CVE (Common Vulnerabilities and Exposures) é um identificador público
    e único para uma vulnerabilidade conhecida de segurança em um software
    ou sistema. Ex.: CVE-2026-144497. O NVD é o banco de dados público do
    governo dos Estados Unidos que cataloga essas vulnerabilidades.

Uso:
    python cve_feed.py

Observação:
    - Os dados usados aqui são públicos (OSINT) e vêm do NVD.
    - Nenhum teste, varredura ou tentativa de exploração é feita por este
      script: ele apenas lê a API pública do NVD.
    - Se a API estiver indisponível, o script mantém uma pequena lista de
      exemplo, claramente marcada como exemplo, para o dashboard não
      ficar vazio.
"""

import json
import urllib.request
import urllib.error

# URL pública da API do NVD, sem chave de API.
# "resultsPerPage=10" limita a resposta às 10 CVEs mais recentes.
URL_NVD = (
    "https://services.nvd.nist.gov/rest/json/cves/2.0"
    "?resultsPerPage=10"
)

# Arquivo de saída, lido pela seção "CVEs recentes" do index.html.
ARQUIVO_SAIDA = "cves-recentes.json"

# Lista de exemplo, usada SOMENTE se a API do NVD estiver indisponível.
# Os IDs abaixo são inventados e servem apenas como demonstração.
EXEMPLOS = [
    {
        "id": "CVE-2026-00001",
        "description": "Example vulnerability (fallback example, not a real CVE).",
        "severity": "MEDIUM",
        "published": "2026-12-07T00:00:00.000Z",
        "source": "exemplo (fallback) - API do NVD indisponível",
    },
    {
        "id": "CVE-2026-00002",
        "description": "Example vulnerability (fallback example, not a real CVE).",
        "severity": "LOW",
        "published": "2026-12-07T00:00:00.000Z",
        "source": "exemplo (fallback) - API do NVD indisponível",
    },
]


def extrair_severidade(metricas):
    """Retorna a severidade (ex.: HIGH, MEDIUM, LOW) a partir das métricas CVSS."""
    # Prefere o CVSS 3.1, quando disponível; senão, usa o CVSS 2.0.
    for chave in ("cvssMetricV31", "cvssMetricV30", "cvssMetricV2"):
        lista = metricas.get(chave)
        if lista:
            return lista[0]["cvssData"].get("baseSeverity", "Não informada")
    return "Não informada"


def buscar_cves():
    """Busca as 10 CVEs mais recentes na API pública do NVD."""
    requisicao = urllib.request.Request(
        URL_NVD, headers={"User-Agent": "dashboard-seguranca/1.0"}
    )
    with urllib.request.urlopen(requisicao, timeout=30) as resposta:
        dados = json.load(resposta)
    cves = []
    for item in dados.get("vulnerabilities", []):
        cve = item["cve"]
        # A descrição em inglês, exatamente como publicada no NVD.
        descricao = ""
        for texto in cve.get("descriptions", []):
            if texto.get("lang") == "en":
                descricao = texto.get("value", "")
                break
        cves.append({
            "id": cve["id"],
            "description": descricao,
            "severity": extrair_severidade(cve.get("metrics", {})),
            "published": cve.get("published", ""),
            "source": "NVD - National Vulnerability Database (fonte pública)",
        })
    return cves


def main():
    """Busca as CVEs, salva em JSON e imprime um resumo no terminal."""
    try:
        cves = buscar_cves()
    except (urllib.error.URLError, TimeoutError, ValueError) as erro:
        # API indisponível: usa a lista de exemplo, marcada como tal.
        print(f"Aviso: não foi possível acessar a API do NVD ({erro}).")
        print("Usando a lista de exemplo (dados inventados, apenas demonstração).")
        cves = EXEMPLOS
    with open(ARQUIVO_SAIDA, "w", encoding="utf-8") as arquivo:
        json.dump(cves, arquivo, ensure_ascii=False, indent=2)
    print(f"Total de CVEs salvas: {len(cves)}")
    print(f"Arquivo gerado: {ARQUIVO_SAIDA}")
    for cve in cves:
        print(f"- {cve['id']} [{cve['severity']}] publicado em {cve['published']}")


if __name__ == "__main__":
    main()
