CREATE TABLE ganhos_agendor (
    id INT IDENTITY(1,1) PRIMARY KEY,
    nome VARCHAR(150),
    responsavel VARCHAR(100),
    data_ganho DATE,
    valor DECIMAL(12,2),
    gapm1 DECIMAL(12,2),
    gapm2 DECIMAL(12,2),
    gapm3 DECIMAL(12,2),
    total_vendido DECIMAL(12,2),
    data_importacao DATETIME DEFAULT GETDATE()
);
