-- inserts.sql

-- Lojas
INSERT INTO loja (nome, endereco) VALUES
('Loja Central', 'Rua A, 123'),
('TecnoStore', 'Av. B, 456'),
('Eletrônicos & Cia', 'Praça C, 789');

-- Equipamentos
INSERT INTO equipamento (loja_id, nome, modelo, serial, data_compra, preco) VALUES
(1, 'Notebook Ultra', 'NU-15', 'SN12345', '2023-08-10', 3500.00),
(1, 'Impressora Laser', 'IL-200', 'SN54321', '2022-05-20', 900.00),
(2, 'Smartphone X', 'SX-Pro', 'SN99999', '2024-01-15', 2500.00),
(3, 'Monitor 24"', 'M24', 'SN77777', '2023-11-01', 700.00),
(2, 'Tablet Z', 'TZ-10', 'SN88888', '2022-09-05', 1200.00);

-- Garantias
INSERT INTO garantia (equipamento_id, data_inicio, data_fim, documento_path) VALUES
(1, '2023-08-10', '2024-08-10', '/docs/nota_nu15.pdf'),
(2, '2022-05-20', '2023-05-20', '/docs/nota_il200.pdf'),
(3, '2024-01-15', '2025-01-15', '/docs/nota_sxpro.pdf'),
(4, '2023-11-01', '2024-11-01', '/docs/nota_m24.pdf'),
(5, '2022-09-05', '2023-09-05', '/docs/nota_tz10.pdf');
