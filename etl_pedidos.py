
# Importar bibliotecas necessárias
import sqlite3 as sql
import pandas as pd
import os
os.system("cls")


# Criação de variáveis de Conexão e Codificação
conn = sql.connect(r"C:/Users/muril/OneDrive/Desktop/northwind/banco de dados/northwind.db")
cursor = conn.cursor()


# Criação da VIEW
cursor.execute("""
CREATE VIEW IF NOT EXISTS Pedidos AS
SELECT
    OrderID AS Pedido_ID,
    CustomerID AS Cliente_ID,
    EmployeeID AS Colaborador_ID,
    OrderDate AS Data_Pedido,
    RequiredDate AS Data_Requerida,
    ShippedDate AS Data_Envio,
    ShipVia AS Via_Envio,
    Freight AS Frete,
    ShipName AS Destinatario,
    ShipAddress AS Destino_Entrega,
    ShipCity AS Destino_Cidade,
    ShipRegion AS Destino_Regiao,
    ShipPostalCode AS Destino_CEP,
    ShipCountry AS Destino_Pais
FROM Orders;
""")


# Grava a VIEW no banco
conn.commit()


# Criação do dataframe com as informações da VIEW 'Pedidos'
df_pedidos = pd.read_sql_query("SELECT * FROM Pedidos", conn)


# Exibição das primeiras 5 linhas - teste
print(df_pedidos.head())


# Fecha a conexão com o banco e libera recursos
conn.close()

