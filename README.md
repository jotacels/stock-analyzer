Stock Analyzer – Valuation Tool (Brasil)

Ferramenta de análise fundamentalista desenvolvida em Python para cálculo de valuation de ações brasileiras utilizando modelos clássicos de avaliação.

O projeto tem como objetivo aplicar conceitos financeiros na prática, estruturando um sistema modular e extensível.

Funcionalidades

Coleta automática de dados via Yahoo Finance

Cálculo manual de Dividend Yield com base nos últimos 12 meses de proventos

Implementação do Método de Graham

Implementação do Método de Bazin

Implementação de DCF simplificado (Modelo de crescimento constante)

Geração de relatório via terminal com comparação entre modelos

Modelos Implementados
Graham

Modelo conservador baseado em lucro por ação (LPA) e valor patrimonial por ação (VPA), com foco em margem de segurança.

Bazin

Define preço teto com base em dividend yield alvo.

DCF Simplificado

Modelo de crescimento constante (Gordon Growth Model) que desconta lucros futuros a valor presente utilizando taxa de desconto e taxa de crescimento fixas.
Observações

O Dividend Yield é calculado manualmente utilizando o histórico bruto de dividendos (incluindo JCP) dos últimos 12 meses.

O projeto possui finalidade educacional e não constitui recomendação de investimento.

O modelo DCF utiliza premissas fixas de crescimento e taxa de desconto.

Tecnologias Utilizadas

Python

yfinance

pandas

Estrutura do Projeto

stock-analyzer/
│
├── core/
│   ├── data_fetcher.py
│   ├── valuation.py
│   └── scoring.py
│
├── cli/
│   └── main.py
│
├── requirements.txt
└── README.md

Como Executar

Instalar dependências:

pip install -r requirements.txt

Executar:

python cli/main.py
Roadmap

Implementação de sistema de score quantitativo

Parametrização de taxa de crescimento e taxa de desconto

Implementação de múltiplos cenários (conservador, base, otimista)

Transformação do backend em API REST

Interface Web

Versão Desktop ou Mobile