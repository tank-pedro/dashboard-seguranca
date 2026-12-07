-- schema.sql
-- Dashboard de segurança para estudo — Pedro (tank-pedro)
--
-- Aviso: todos os dados deste projeto são INVENTADOS e servem apenas
-- como exemplo. Não há varreduras reais, clientes reais ou testes
-- não autorizados.
--
-- Este arquivo define as tabelas usadas pelo dashboard e criadas
-- também pelo script gerar_dados.py no banco SQLite seguranca.db.
-- Para aplicar: sqlite3 seguranca.db < schema.sql

CREATE TABLE IF NOT EXISTS sites (
    id INTEGER PRIMARY KEY,
    site TEXT NOT NULL UNIQUE,
    empresa TEXT NOT NULL,
    status TEXT NOT NULL,
    ultima_verificacao TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS vulnerabilidades (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    site_id INTEGER NOT NULL,
    titulo TEXT NOT NULL,
    severidade TEXT NOT NULL
        CHECK (severidade IN ('critica', 'alta', 'media', 'baixa')),
    data_encontrada TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'aberta',
    FOREIGN KEY (site_id) REFERENCES sites (id)
);

CREATE INDEX IF NOT EXISTS idx_vulnerabilidades_site_id
    ON vulnerabilidades (site_id);

CREATE INDEX IF NOT EXISTS idx_vulnerabilidades_severidade
    ON vulnerabilidades (severidade);
