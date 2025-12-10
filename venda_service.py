import sqlite3
from datetime import datetime

class VendaService:

    @staticmethod
    def conectar():
        return sqlite3.connect("estoque.db")

    def registrar_venda(self, produto_id, quantidade):
        con = self.conectar()
        cur = con.cursor()

        
        cur.execute("SELECT quantidade FROM Produtos WHERE id = ?", (produto_id,))
        quantidade_atual = cur.fetchone()[0]

        if quantidade > quantidade_atual:
            con.close()
            return "Estoque insuficiente!"

        data = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cur.execute("""
            INSERT INTO Vendas (produto_id, quantidade_vendida, data_venda)
            VALUES (?, ?, ?)
        """, (produto_id, quantidade, data))

        novo_estoque = quantidade_atual - quantidade
        cur.execute("""
            UPDATE Produtos SET quantidade = ? WHERE id = ?
        """, (novo_estoque, produto_id))

        con.commit()
        con.close()
        return "Venda registrada com sucesso!"
