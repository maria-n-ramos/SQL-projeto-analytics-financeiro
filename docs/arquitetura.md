# Arquitetura do Projeto

O projeto foi desenvolvido seguindo o padrão de arquitetura Medalhão.

## Bronze
Camada de ingestão de dados crus, armazenando as informações exatamente como são
recebidas da API pública, sem aplicação de regras de negócio.

## Silver
Camada de dados tratados e normalizados. Nesta etapa são realizadas:
- Tipagem correta dos dados
- Normalização de estruturas aninhadas
- Padronização de identificadores
- Preparação para análise analítica

## Gold
Camada analítica final, contendo métricas agregadas e prontas para consumo por
ferramentas de BI e análise exploratória.

## Considerações técnicas
O pipeline foi executado localmente, utilizando armazenamento em formato Parquet e
transformações em SQL e Python, mantendo compatibilidade conceitual com plataformas
distribuídas como Databricks.
