-- schema.sql
CREATE SCHEMA IF NOT EXISTS app_garantia AUTHORIZATION CURRENT_USER;

CREATE TABLE IF NOT EXISTS loja (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(150) NOT NULL UNIQUE,
    endereco TEXT
);

CREATE TABLE IF NOT EXISTS equipamento (
    id SERIAL PRIMARY KEY,
    loja_id INTEGER NOT NULL,
    nome VARCHAR(150) NOT NULL,
    modelo VARCHAR(100),
    serial VARCHAR(100) UNIQUE,
    data_compra DATE NOT NULL,
    preco NUMERIC(12,2) CHECK (preco >= 0),
    CONSTRAINT fk_loja FOREIGN KEY (loja_id) REFERENCES loja(id) ON DELETE RESTRICT
);

CREATE TABLE IF NOT EXISTS garantia (
    id SERIAL PRIMARY KEY,
    equipamento_id INTEGER NOT NULL,
    data_inicio DATE NOT NULL,
    data_fim DATE NOT NULL,
    documento_path TEXT,
    CONSTRAINT fk_equip FOREIGN KEY (equipamento_id) REFERENCES equipamento(id) ON DELETE RESTRICT,
    CONSTRAINT chk_datas CHECK (data_fim > data_inicio)
);
