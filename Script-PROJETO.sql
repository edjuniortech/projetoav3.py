CREATE TABLE usuario (
    id_usuario SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    senha BYTEA NOT NULL
);

select * from usuario u 

CREATE TABLE cliente (
    cod_cliente SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cpf CHAR(11) UNIQUE NOT NULL,
    email VARCHAR(100) NOT NULL,
    telefone VARCHAR(15),
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario)
);
 select * from cliente c 

CREATE TABLE funcionario (
    cod_funcionario SERIAL PRIMARY KEY,
    nome VARCHAR(100) NOT NULL,
    cargo VARCHAR(50) NOT NULL,
    data_admissao DATE,
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario)
);

CREATE TABLE produto (
    cod_produto SERIAL PRIMARY KEY,
    nome_produto VARCHAR(100) NOT NULL,
    descricao VARCHAR(200),
    preco_atual NUMERIC(10,2) NOT NULL,
    estoque INTEGER NOT NULL,
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario)
);

CREATE TABLE venda (
    num_venda SERIAL PRIMARY KEY,
    cod_cliente INTEGER NOT NULL REFERENCES cliente(cod_cliente),
    cod_funcionario INTEGER NOT NULL REFERENCES funcionario(cod_funcionario),
    data DATE NOT NULL,
    horario TIME NOT NULL,
    valor_total NUMERIC(10,2) NOT NULL,
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario)
);

CREATE TABLE item_venda (
    num_venda INTEGER NOT NULL REFERENCES venda(num_venda),
    cod_produto INTEGER NOT NULL REFERENCES produto(cod_produto),
    quantidade_comprada INTEGER NOT NULL,
    preco_venda NUMERIC(10,2) NOT NULL,
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario),
    PRIMARY KEY (num_venda, cod_produto)
);


CREATE TABLE IF NOT EXISTS item_venda (
    num_venda INTEGER NOT NULL REFERENCES venda(num_venda),
    cod_produto INTEGER NOT NULL REFERENCES produto(cod_produto),
    quantidade_comprada INTEGER NOT NULL,
    preco_venda NUMERIC(10,2) NOT NULL,
    id_usuario INTEGER NOT NULL REFERENCES usuario(id_usuario),
    PRIMARY KEY (num_venda, cod_produto)
);


-- ========================= INSERTS =========================

-- 1. CLIENTE
INSERT INTO cliente (nome, cpf, email, telefone, id_usuario) 
VALUES
('João Silva', '12345678901', 'joao@gmail.com', '82999991111', 1),
('Maria Santos', '23456789012', 'maria@gmail.com', '82999992222', 1),
('Pedro Oliveira', '34567890123', 'pedro@gmail.com', '82999993333', 1);

-- 2. FUNCIONARIO
INSERT INTO funcionario (nome, cargo, data_admissao, id_usuario) 
VALUES
('Carlos Mendes', 'Atendente', '2024-01-10', 1),
('Fernanda Lima', 'Caixa', '2023-08-15', 1),
('Roberto Alves', 'Gerente', '2022-05-20', 1);

-- 3. PRODUTO
INSERT INTO produto (nome_produto, descricao, preco_atual, estoque, id_usuario) 
VALUES
('Pão Francês', 'Pão francês tradicional', 0.75, 200, 1),
('Bolo de Chocolate', 'Bolo de chocolate com cobertura', 25.00, 15, 1),
('Coxinha', 'Coxinha de frango', 6.00, 50, 1);

-- 4. VENDA
INSERT INTO venda (cod_cliente, cod_funcionario, data, horario, valor_total, id_usuario) 
VALUES
(1, 1, '2026-11-03', '08:00:00', 15.00, 1),
(2, 2, '2026-11-03', '08:30:00', 25.00, 1),
(3, 3, '2026-11-03', '09:00:00', 12.00, 1);

-- 5. ITEM_VENDA
INSERT INTO item_venda (num_venda, cod_produto, quantidade_comprada, preco_venda, id_usuario) 
VALUES
(1, 1, 20, 0.75, 1),
(2, 2, 1, 25.00, 1),
(3, 3, 2, 6.00, 1);


-- ======================== JOINS ========================

-- INNER JOIN
SELECT
    venda.num_venda,
    cliente.nome AS nome_cliente,
    funcionario.nome AS nome_funcionario,
    venda.data,
    venda.valor_total
FROM venda
INNER JOIN cliente
    ON venda.cod_cliente = cliente.cod_cliente
INNER JOIN funcionario
    ON venda.cod_funcionario = funcionario.cod_funcionario;

-- LEFT JOIN
SELECT
    cliente.cod_cliente,
    cliente.nome AS nome_cliente,
    venda.num_venda,
    venda.data,
    venda.valor_total
FROM cliente
LEFT JOIN venda
    ON cliente.cod_cliente = venda.cod_cliente;

-- RIGHT JOIN
SELECT
    produto.cod_produto,
    produto.nome_produto,
    produto.preco_atual,
    item_venda.num_venda,
    item_venda.quantidade_comprada
FROM item_venda 
RIGHT JOIN produto
    ON item_venda.cod_produto = produto.cod_produto;

select * from item_venda i