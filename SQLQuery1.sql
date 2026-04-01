CREATE TABLE ganhos (
    id INT IDENTITY(1,1) PRIMARY KEY,
    data DATE,
    cliente VARCHAR(100),
    produto VARCHAR(100),
    valor DECIMAL(10,2),
    origem VARCHAR(50),
    data_importacao DATETIME DEFAULT GETDATE()
);
