-- MySQL script: crea base de datos nifi2 y tabla ventas
-- en CMD:
--   mysql -u <usuario> -p < mysql_nifi2_ventas.sql

CREATE DATABASE IF NOT EXISTS nifi2
  DEFAULT CHARACTER SET utf8mb4
  DEFAULT COLLATE utf8mb4_general_ci;

USE nifi2;

CREATE TABLE IF NOT EXISTS ventas (
  venta_id        INT          NOT NULL PRIMARY KEY,
  cliente_id      INT          NOT NULL,
  fecha           DATE         NOT NULL,
  producto        VARCHAR(100) NOT NULL,
  cantidad        INT          NOT NULL,
  precio_unitario DECIMAL(12,2) NOT NULL,
  total           DECIMAL(12,2) NOT NULL,
  ciudad          VARCHAR(60)  NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;

