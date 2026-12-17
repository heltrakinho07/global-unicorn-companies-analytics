# Global Unicorn Companies Analytics

[English](README.md) | **Português**

Portfólio independente de análise exploratória de dados, desenvolvido com assistência de IA. Analisa avaliações históricas, financiamento, sectores, investidores, geografia e qualidade dos dados.

| Indicador | Resultado |
|---|---:|
| Registos | 1.074 |
| Países/regiões (rótulos) | 46 |
| Indústrias normalizadas | 15 |
| Avaliação total reportada | 3.711 mil milhões USD |
| Financiamento conhecido | 591,820 mil milhões USD |
| Avaliação mediana | 2 mil milhões USD |
| Tempo mediano até unicórnio (intervalos não negativos) | 6 anos |
| Correlação financiamento–avaliação | 0,5984 |

[Relatório PT](reports/analysis.pt.md) · [Relatório EN](reports/analysis.en.md) · [Notebook](notebooks/01_unicorn_eda.ipynb) · [Código](src/analyze.py) · [Resultados](results/summary.json) · [Visualizações](visualizations/README.md) · [Dados](data/README.md)

## Reprodução
```bash
python -m pip install -r requirements.txt
python src/analyze.py data/Unicorn_Companies.csv data/Modified_Unicorn_Companies.csv
jupyter notebook notebooks/01_unicorn_eda.ipynb
```
Coloque as duas versões autorizadas do CSV em data/. A original é a referência; a modificada serve para auditoria e não é agregada à original. Resultados gerados em outputs/.

Fonte: [Unicorn Companies — Kaggle](https://www.kaggle.com/datasets/mysarahmadbhat/unicorn-companies). O enunciado indica Março de 2022, mas o CSV original contém três entradas posteriores, até 5 de Abril de 2022. Dados históricos seleccionados, não um censo actual. Não há inferência causal nem recomendação de investimento. Dados brutos e materiais oficiais não são redistribuídos.
