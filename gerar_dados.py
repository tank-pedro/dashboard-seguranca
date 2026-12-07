"""Gera o banco de dados SQLite seguranca.db para o dashboard de segurança.

Projeto de estudo de Pedro (tank-pedro).

Aviso: todos os dados inseridos por este script são INVENTADOS e servem
apenas como exemplo. Não há varreduras reais, clientes reais ou testes
não autorizados.

Uso:
    python gerar_dados.py

O script cria (ou recria) o arquivo seguranca.db com as tabelas
sites e vulnerabilidades e insere os mesmos exemplos inventados
usados em dados-exemplo.json e em index.html.
"""

import sqlite3
from pathlib import Path

BANCO = Path(__file__).resolve().parent / "seguranca.db"

SITES = [
    (1, "loja-exemplo.com.br", "Loja Exemplo Ltda.", "Ativo", "2026-12-05"),
    (2, "banco-ficticio.com.br", "Banco Fictício S.A.", "Crítico", "2026-12-06"),
    (3, "portal-noticias-exemplo.com.br", "Portal Notícias Exemplo", "Atenção", "2026-12-04"),
    (4, "clinica-exemplo.com.br", "Clínica Exemplo", "Ativo", "2026-12-03"),
    (5, "escola-exemplo.edu.br", "Escola Exemplo", "Atenção", "2026-12-07"),
    (6, "restaurante-exemplo.com.br", "Restaurante Exemplo", "Ativo", "2026-12-02"),
]

VULNERABILIDADES = [
    # (site_id, titulo, severidade, data_encontrada, status)
    (1, "Cabeçalho de segurança ausente (exemplo)", "alta", "2026-12-05", "aberta"),
    (1, "Cookie sem atributo de segurança (exemplo)", "media", "2026-12-05", "aberta"),
    (1, "Versão de biblioteca desatualizada (exemplo)", "media", "2026-12-04", "em_correcao"),
    (1, "Página de erro com informação excessiva (exemplo)", "baixa", "2026-12-03", "aberta"),
    (1, "Link sem atributo de segurança (exemplo)", "baixa", "2026-12-03", "aberta"),
    (1, "Certificado próximo do vencimento (exemplo)", "baixa", "2026-12-02", "aberta"),
    (2, "Falha de autenticação simulada (exemplo)", "critica", "2026-12-06", "aberta"),
    (2, "Sessão sem expiração adequada (exemplo)", "alta", "2026-12-06", "aberta"),
    (2, "Validação de entrada insuficiente (exemplo)", "alta", "2026-12-05", "em_correcao"),
    (2, "Cabeçalho de segurança ausente (exemplo)", "media", "2026-12-05", "aberta"),
    (2, "Exposição de dados em resposta de exemplo", "media", "2026-12-04", "aberta"),
    (2, "Política de senha fraca (exemplo)", "baixa", "2026-12-04", "aberta"),
    (2, "Mensagem de erro detalhada (exemplo)", "baixa", "2026-12-03", "aberta"),
    (3, "Script de terceiros sem integridade verificada (exemplo)", "alta", "2026-12-04", "aberta"),
    (3, "Formulário sem proteção contra envios repetidos (exemplo)", "media", "2026-12-04", "aberta"),
    (3, "Redirecionamento aberto simulado (exemplo)", "media", "2026-12-03", "em_correcao"),
    (3, "Imagem com descrição ausente (exemplo)", "baixa", "2026-12-03", "aberta"),
    (3, "Link externo sem aviso (exemplo)", "baixa", "2026-12-02", "aberta"),
    (3, "Página sem política de privacidade de exemplo", "baixa", "2026-12-02", "aberta"),
    (4, "Formulário de contato sem confirmação (exemplo)", "media", "2026-12-03", "aberta"),
    (4, "Certificado com configuração incompleta (exemplo)", "baixa", "2026-12-02", "aberta"),
    (4, "Página antiga ainda publicada (exemplo)", "baixa", "2026-12-01", "aberta"),
    (5, "Área administrativa sem segundo fator (exemplo)", "critica", "2026-12-07", "aberta"),
    (5, "Upload sem validação de tipo (exemplo)", "alta", "2026-12-06", "em_correcao"),
    (5, "Página de login sem limite de tentativas (exemplo)", "media", "2026-12-05", "aberta"),
    (5, "Rodapé com link quebrado (exemplo)", "baixa", "2026-12-04", "aberta"),
]


def criar_banco():
    """Cria as tabelas e insere os exemplos inventados."""
    if BANCO.exists():
        BANCO.unlink()
    conexao = sqlite3.connect(BANCO)
    try:
        cursor = conexao.cursor()
        cursor.execute("""
            CREATE TABLE sites (
                id INTEGER PRIMARY KEY,
                site TEXT NOT NULL UNIQUE,
                empresa TEXT NOT NULL,
                status TEXT NOT NULL,
                ultima_verificacao TEXT NOT NULL
            )
        """)
        cursor.execute("""
            CREATE TABLE vulnerabilidades (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                site_id INTEGER NOT NULL,
                titulo TEXT NOT NULL,
                severidade TEXT NOT NULL
                    CHECK (severidade IN ('critica', 'alta', 'media', 'baixa')),
                data_encontrada TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'aberta',
                FOREIGN KEY (site_id) REFERENCES sites (id)
            )
        """)
        cursor.executemany(
            "INSERT INTO sites (id, site, empresa, status, ultima_verificacao)"
            " VALUES (?, ?, ?, ?, ?)",
            SITES,
        )
        cursor.executemany(
            "INSERT INTO vulnerabilidades"
            " (site_id, titulo, severidade, data_encontrada, status)"
            " VALUES (?, ?, ?, ?, ?)",
            VULNERABILIDADES,
        )
        conexao.commit()
        total_sites = cursor.execute("SELECT COUNT(*) FROM sites").fetchone()[0]
        total_vulns = cursor.execute(
            "SELECT COUNT(*) FROM vulnerabilidades"
        ).fetchone()[0]
        print(f"Banco criado: {BANCO}")
        print(f"Sites inseridos: {total_sites}")
        print(f"Vulnerabilidades inseridas: {total_vulns}")
    finally:
        conexao.close()


if __name__ == "__main__":
    criar_banco()
