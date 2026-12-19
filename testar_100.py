from loja import Loja

ok = 0
for i in range(100):
    l = Loja()
    estoque = (i % 5) + 1
    l.cadastrar_produto(f"P{i}", 50, 0.5, "Fornecedor", estoque)
    l.cadastrar_cliente(f"C{i}", "contato")
    ped = l.pedido(f"P{i}", f"C{i}", 1)
    sem_estoque = l.pedido(f"P{i}", f"C{i}", estoque + 5)
    sem_cliente = l.pedido(f"P{i}", "Ninguem", 1)
    ok += (
        ped["status"] == "aguardando fornecedor entregar"
        and ped["total"] == 75 and ped["lucro"] == 25
        and ped["estoque_restante"] == estoque - 1
        and sem_estoque["status"].startswith("bloqueado")
        and sem_cliente["status"].startswith("bloqueado")
        and l.resumo()["lucro_total"] == 25
    )
print(f"{ok}/100")
assert ok == 100
