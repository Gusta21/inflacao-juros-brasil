# 📈 Inflação, juros e câmbio no Brasil (2003–2026)

Análise exploratória de 24 anos de indicadores macroeconômicos brasileiros (IPCA, Selic, dólar e desemprego), com dados coletados direto da API pública do Banco Central.

## ❓ Perguntas

1. Quais foram os períodos de inflação mais alta, e como a Selic reagiu?
2. Qual foi o **juro real** (Selic descontada a inflação) ao longo do tempo?
3. A alta do dólar antecede a alta da inflação?
4. A inflação tem padrão sazonal?

## 🔍 Principais resultados

![Selic e IPCA](reports/figures/01_selic_ipca.png)

- **Dois grandes episódios de inflação:** 2015–2016 (~10,7%) e 2021–2022 (pico de **12,1%** em abril de 2022). Em 2021–2022 a Selic subiu de 7,65% para 13,65% em 12 meses.
- **O juro real foi positivo em 92% dos meses** (média de 5,2% a.a.). Ele só ficou negativo de forma relevante em 2020–2021 (mínimo de -4,4%). Em 2025–2026 está perto de 9% a.a., entre os mais altos da série.

![Juro real](reports/figures/02_juro_real.png)

- **O câmbio chega aos preços com atraso:** a correlação entre a variação do dólar e o IPCA sobe de 0,12 (mesmo mês) para **0,34 com ~10 meses de defasagem**.
- **Sazonalidade:** fevereiro é o mês mais inflacionário (mediana de 0,65%, por causa dos reajustes de educação). Junho a agosto são os mais baratos (~0,23%).

![Sazonalidade](reports/figures/04_sazonalidade_ipca.png)

## 🗂️ Dados

Séries do [SGS – Banco Central](https://www3.bcb.gov.br/sgspub):

| Série | Código SGS | Frequência |
|---|---|---|
| IPCA – variação mensal (%) | 433 | mensal |
| Selic acumulada no mês, anualizada (% a.a.) | 4189 | mensal |
| Dólar comercial (venda) – média mensal (R$) | 3698 | mensal |
| Taxa de desocupação – PNAD Contínua (%) | 24369 | mensal (desde 2012) |

## 🛠️ Metodologia

- Coleta via API em blocos de 10 anos (limite da API) → `src/coleta.py`
- Limpeza: conversão de tipos, padronização mensal e junção das séries
- Variáveis criadas: IPCA acumulado em 12 meses, juro real ex-post e variação do dólar em 12 meses
- Análise de correlação com defasagens para testar o repasse cambial

## ▶️ Como rodar

```bash
python -m venv .venv
.venv\Scripts\activate        # Windows  (Linux/Mac: source .venv/bin/activate)
pip install -r requirements.txt
python src/coleta.py          # baixa e trata os dados
jupyter notebook notebooks/01_analise_exploratoria.ipynb
```

## 📁 Estrutura

```
├── data/
│   ├── raw/            # dados brutos da API (não versionados)
│   └── processed/      # macro.csv, séries limpas e unidas
├── notebooks/          # análise exploratória
├── reports/figures/    # gráficos gerados
├── src/coleta.py       # coleta e limpeza
└── requirements.txt
```

## ⚠️ Limitações e próximos passos

- Correlação não implica causalidade. O próximo passo é testar o repasse cambial com regressão defasada ou causalidade de Granger.
- Comparar o IPCA com a meta de inflação de cada ano.
- Abrir o IPCA por grupos (alimentos, serviços, administrados).

---
🛠️ **Ferramentas:** Python · pandas · matplotlib · seaborn · API do Banco Central
