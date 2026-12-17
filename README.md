# Global Unicorn Companies Analytics

**English** | [Português](README.pt.md)

Independent, AI-assisted exploratory data analysis portfolio inspired by Google Advanced Data Analytics coursework. This project investigates historical unicorn valuations, funding, industry concentration, investor mentions, geographic patterns and data quality.

## Key results (original CSV)
| Metric | Value |
|---|---:|
| Company records | 1,074 |
| Country/region labels | 46 |
| Normalized industries | 15 |
| Total reported valuation | USD 3,711 billion |
| Known funding | USD 591.820 billion |
| Median valuation | USD 2 billion |
| Median calendar years to unicorn (nonnegative) | 6 |
| Funding–valuation Pearson correlation | 0.5984 |

## Project
- [English report](reports/analysis.en.md) / [Portuguese report](reports/analysis.pt.md)
- [Bilingual notebook](notebooks/01_unicorn_eda.ipynb)
- [Python pipeline](src/analyze.py)
- [Verified aggregate results](results/summary.json)
- [Visualizations](visualizations/README.md)
- [Data provenance](data/README.md)

## Reproduce
```bash
python -m pip install -r requirements.txt
python src/analyze.py data/Unicorn_Companies.csv data/Modified_Unicorn_Companies.csv
jupyter notebook notebooks/01_unicorn_eda.ipynb
```
Supply the two authorized source CSVs under data/. The original is the analytical baseline; the modified file is audited separately, never pooled. Generated outputs are written to outputs/.

Source: [Unicorn Companies on Kaggle](https://www.kaggle.com/datasets/mysarahmadbhat/unicorn-companies), course-provided CSV variants. The lab describes March 2022, but the original contains join dates through April 5, 2022. This is a historical selected-company snapshot, not a current census or investment recommendation. Funding is incomplete, valuation is not revenue, and correlation is not causation. Raw datasets and official coursework are not redistributed.
