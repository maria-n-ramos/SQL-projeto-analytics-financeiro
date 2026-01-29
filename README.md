# SQL Analytics Pipeline

Projeto prático para demonstrar minha experiência com SQL e engenharia de dados,
cobrindo ingestão de dados, modelagem analítica e organização de pipeline.

## Arquitetura
Pipeline organizado em camadas:

- Bronze: dados crus ingeridos via API pública e armazenados em Parquet
- Silver: dados tratados e normalizados
- Gold: métricas analíticas prontas para consumo

Projeto executado localmente, com lógica compatível com ambientes como Databricks.

## Fonte de dados
Dados provenientes da Fake Store API, uma API pública com dados sintéticos de
e-commerce, utilizada apenas para fins de demonstração técnica.

## Métricas
Principais métricas da camada Gold:
- total_orders
- total_items
- total_revenue
- average_ticket

## SQL
Transformações escritas em SQL (CTEs, normalização e agregações).
Parte do SQL foi executada localmente via DuckDB.

## Estrutura
├── scripts/
├── sql/
├── docs/
├── data/
└── README.md

## Observações
- Volume de dados reduzido por se tratar de uma API demonstrativa
- Foco em SQL, modelagem e organização do pipeline
