CREATE TABLE Produtos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    descricao TEXT,
    quantidade INTEGER NOT NULL,
    preco REAL NOT NULL
);

CREATE TABLE Vendas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    produto_id INTEGER NOT NULL,
    quantidade_vendida INTEGER NOT NULL,
    data_venda TEXT NOT NULL,
    FOREIGN KEY (produto_id) REFERENCES Produtos(id)
);
