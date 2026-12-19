# Loja Dropshipping 🛍️ v2 — clientes + estoque ligados

Loja com estoque do fornecedor, agora ligada aos clientes e ao estoque de vendas:

- Cadastra **produto** com custo, margem, fornecedor e **estoque do fornecedor**
- Cadastra **cliente** com contato
- **Pedido** só sai para cliente e produto cadastrados, **baixa o estoque** do fornecedor e calcula total e lucro (exemplo: custo R$ 50 + 50% = R$ 75, lucro R$ 25)
- **Sem estoque, bloqueia** — não vende o que o fornecedor não tem
- Reposição de estoque e resumo (produtos, clientes, pedidos, lucro total)
- **Mosca de Segurança sempre ativa**, vigiando cada pedido

## Rodar (Linux)
```bash
python3 loja.py
python3 testar_100.py        # 100/100
python3 testar_mosca_100.py  # Mosca 100/100
```

## Limite honesto
Nenhum fornecedor real está ligado ainda e não há pagamento: os dados do exemplo são só exemplo. Para vender e lucrar de verdade, é preciso cadastrar fornecedor e produtos reais, com preço e estoque reais. Lucro não é garantido.

## Aberto para estudantes e universidades
Código aberto para estudo, fork e contribuição de estudantes e universidades.

Licença MIT — Copyright (c) 2026 Luciano Alves Bucci.
