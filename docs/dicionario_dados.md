# Dicionário de Dados

## Tabela: Silver - Orders

| Coluna | Descrição |
|------|----------|
| order_id | Identificador único do pedido |
| customer_id | Identificador do cliente |
| product_id | Identificador do produto |
| quantity | Quantidade de itens no pedido |
| order_date | Data do pedido |

---

## Tabela: Gold - Daily Metrics

| Coluna | Descrição |
|------|----------|
| order_date | Data de referência das métricas |
| total_orders | Quantidade total de pedidos no período |
| total_items | Quantidade total de itens vendidos |
| total_revenue | Receita total do período |
| average_ticket | Receita média por pedido |
