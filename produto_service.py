import sqlite3

class ProdutoService:

    @staticmethod
    def conectar():
        return sqlite3.connect("estoque.db")

    def criar_produto(self, nome, descricao, quantidade, preco):
        con = self.conectar()
        cur = con.cursor()
        cur.execute("""
            INSERT INTO Produtos (nome, descricao, quantidade, preco)
            VALUES (?, ?, ?, ?)
        """, (nome, descricao, quantidade, preco))
        con.commit()
        con.close()

    def listar_produtos(self):
        con = self.conectar()
        cur = con.cursor()
        cur.execute("SELECT * FROM Produtos")
        dados = cur.fetchall()
        con.close()
        return dados

    def atualizar_quantidade(self, id, nova_quantidade):
        con = self.conectar()
        cur = con.cursor()
        cur.execute("""
            UPDATE Produtos SET quantidade = ? WHERE id = ?
        """, (nova_quantidade, id))
        con.commit()
        con.close()

    def deletar_produto(self, id):
        con = self.conectar()
        cur = con.cursor()
        cur.execute("DELETE FROM Produtos WHERE id = ?", (id,))
        con.commit()
        con.close()
