"""Loja Dropshipping v2 — clientes + estoque do fornecedor ligados.

Cliente cadastrado compra produto cadastrado: o pedido baixa o estoque
do fornecedor, calcula o lucro (preço - custo) e fica aguardando o
fornecedor entregar. Sem estoque, o pedido é bloqueado. Sem cliente
ou sem produto cadastrado, também bloqueia. Mosca sempre ativa.

Limite honesto: nenhum fornecedor real está ligado ainda e não há
pagamento. Para vender de verdade, cadastre fornecedor/produtos reais.
"""
from mosca_seguranca import MoscaSeguranca


class Loja:
    def __init__(self):
        self.mosca = MoscaSeguranca()
        self.produtos = {}   # nome -> {custo, preco, fornecedor, estoque}
        self.clientes = {}   # nome -> {contato}
        self.pedidos = []

    def cadastrar_produto(self, nome, custo, margem, fornecedor, estoque):
        if custo <= 0 or margem < 0 or estoque < 0:
            raise ValueError("custo, margem ou estoque inválido")
        p = {"nome": nome, "custo": round(custo, 2),
             "preco": round(custo * (1 + margem), 2),
             "fornecedor": fornecedor, "estoque": int(estoque)}
        self.produtos[nome] = p
        return p

    def cadastrar_cliente(self, nome, contato):
        c = {"nome": nome, "contato": contato}
        self.clientes[nome] = c
        return c

    def repor_estoque(self, produto, quantidade):
        if produto not in self.produtos or quantidade <= 0:
            raise ValueError("produto ou quantidade inválida")
        self.produtos[produto]["estoque"] += int(quantidade)
        return self.produtos[produto]["estoque"]

    def pedido(self, produto, cliente, quantidade=1):
        self.mosca.vigiar("loja", "pedido")
        if cliente not in self.clientes:
            return {"status": "bloqueado: cliente não cadastrado"}
        if produto not in self.produtos:
            return {"status": "bloqueado: produto não cadastrado"}
        p = self.produtos[produto]
        if quantidade <= 0 or p["estoque"] < quantidade:
            return {"status": "bloqueado: sem estoque no fornecedor",
                    "estoque": p["estoque"]}
        p["estoque"] -= quantidade
        ped = {"produto": produto, "cliente": cliente,
               "quantidade": quantidade, "fornecedor": p["fornecedor"],
               "total": round(p["preco"] * quantidade, 2),
               "lucro": round((p["preco"] - p["custo"]) * quantidade, 2),
               "estoque_restante": p["estoque"],
               "status": "aguardando fornecedor entregar"}
        self.pedidos.append(ped)
        return ped

    def resumo(self):
        return {"produtos": len(self.produtos), "clientes": len(self.clientes),
                "pedidos": len(self.pedidos),
                "lucro_total": round(sum(x["lucro"] for x in self.pedidos), 2)}


if __name__ == "__main__":
    l = Loja()
    l.cadastrar_produto("Exemplo", 50, 0.5, "Fornecedor Exemplo", 10)
    l.cadastrar_cliente("Cliente Exemplo", "contato-exemplo")
    print(l.pedido("Exemplo", "Cliente Exemplo", 2))
    print(l.resumo())
