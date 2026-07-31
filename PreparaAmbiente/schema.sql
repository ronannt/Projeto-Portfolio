CREATE DATABASE IF NOT EXISTS db_portfolio;
USE db_portfolio;
CREATE TABLE IF NOT EXISTS clientes (id_cliente INT PRIMARY KEY AUTO_INCREMENT,
	nome VARCHAR(45) NOT NULL,
	cpf BIGINT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP);
    
CREATE TABLE IF NOT EXISTS veiculos (id_veiculo INT PRIMARY KEY AUTO_INCREMENT,
	modelo VARCHAR(45) NOT NULL,
    valor DECIMAL(12,2) NOT NULL);
CREATE TABLE IF NOT EXISTS contratos (id_contrato INT PRIMARY KEY AUTO_INCREMENT, 
	id_cliente INT NOT NULL,
	id_veiculo INT NOT NULL,
	valor_entrada DECIMAL(12,2) NOT NULL, 
	valor_financiado DECIMAL(12,2) NOT NULL,
	taxa_juros DECIMAL(5,2) NOT NULL,
	numero_parcelas INT NOT NULL,
	valor_parcela DECIMAL(12,2) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
	FOREIGN KEY (id_cliente)
		REFERENCES clientes(id_cliente),
        
    FOREIGN KEY (id_veiculo)
		REFERENCES veiculos(id_veiculo));
CREATE TABLE IF NOT EXISTS parcelas (id_parcela INT PRIMARY KEY AUTO_INCREMENT, 
	id_contrato INT NOT NULL,
	numero_parcela INT NOT NULL,
	valor_parcela DECIMAL(12,2) NOT NULL, 
	data_vencimento DATE NOT NULL,
	status_parcela ENUM('Pendente','Pago','Atrasado'),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
	FOREIGN KEY (id_contrato) REFERENCES contratos(id_contrato));
CREATE TABLE IF NOT EXISTS pagamentos (
    id_pagamento INT PRIMARY KEY AUTO_INCREMENT,
    id_parcela INT NOT NULL,
    data_pagamento DATE NOT NULL,
    valor_pago DECIMAL(12,2) NOT NULL,
    juros_pago DECIMAL(12,2) DEFAULT 0,
    desconto DECIMAL(12,2) DEFAULT 0,
    forma_pagamento ENUM('Pix','Boleto','App') NOT NULL,
    status_pagamento ENUM('Processando','Pago','Cancelado','Erro') NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,

    FOREIGN KEY (id_parcela)
        REFERENCES parcelas(id_parcela)
);