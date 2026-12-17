# Global Unicorn Companies — EDA report

[Home](../README.md) | [Português](analysis.pt.md)

## Executive summary
The objective is to characterize the historical universe of records provided for a course practice, compare two versions of the data and demonstrate reproducible EDA. The original file contains 1,074 records and 10 columns. Its reported valuation totals USD 3,711 billion and known funding totals USD 591.820 billion. The median valuation is USD 2 billion. The United States and China account for 735 records (68.44%). Fintech leads normalized industries with 224 records. Among nonnegative calendar-year intervals, median time to unicorn is six years. Funding and valuation exhibit a positive descriptive Pearson correlation of 0.5984. These results describe the supplied snapshot, not the current market.

## Data dictionary
| Field | Meaning |
| --- | --- |
| Company | Company name; not a unique identifier |
| Valuation | Reported value in USD billions |
| Date Joined | Date unicorn threshold reached |
| Industry | Industry label |
| City | Founding city |
| Country/Region | Founding country/region |
| Continent | Recorded continent |
| Year Founded | Founding calendar year |
| Funding | Reported funding in M/B USD or Unknown |
| Select Investors | Selected investor names, not exhaustive |

## Data quality and source comparison
| Metric | Original | Modified |
| --- | --- | --- |
| Rows / Registos | 1074 | 1074 |
| Columns / Colunas | 10 | 10 |
| Distinct names / Nomes distintos | 1073 | 1071 |
| Country labels / Rótulos países | 46 | 47 |
| Raw industry labels / Sectores brutos | 16 | 17 |
| Missing city / Cidade ausente | 16 | 17 |
| Missing investors / Investidores ausentes | 1 | 0 |
| Unknown funding / Financiamento desconhecido | 12 | 12 |
| Zero funding / Financiamento zero | 1 | 1 |
| Exact duplicates / Duplicados integrais | 0 | 0 |
| Negative year intervals / Intervalos negativos | 1 | 1 |
| Valuation (USD B) | 3711 | 3701 |
| Known funding (USD B) | 591.820 | 591.287 |

The modified file is not just a formatting change. The names Cresta and Loom are absent; BrewDog, ZocDoc and SoundHound repeat. It includes the inconsistent label UnitedKingdom. After excluding ambiguous names in either file, 1,067 unique-name matches remain: 25 raw industry labels, two founding years and one investor field differ; normalized valuation, join date, city, country, continent and funding agree for those matches. Row order is not an entity identifier. Original Bolt entries refer to different country/industry combinations and must not be automatically deleted. Original Yidian Zixun and modified InVision have negative founding-to-join intervals. One original South Africa record (Promasidor Holdings) has Asia as continent. Recorded Africa has three rows, whereas South Africa, Nigeria and Senegal together have four. Preserve source labels and flag the discrepancy. The course describes March 2022, but three original join dates extend beyond that month, to April 5.

## Geographic distribution
| Recorded continent | Records | Share / % | Valuation USD B |
| --- | --- | --- | --- |
| North America | 589 | 54.84% | 2032 |
| Asia | 310 | 28.86% | 1067 |
| Europe | 143 | 13.31% | 503 |
| South America | 21 | 1.96% | 48 |
| Oceania | 8 | 0.74% | 56 |
| Africa | 3 | 0.28% | 5 |

| Country/region | Records | Valuation USD B |
| --- | --- | --- |
| United States | 562 | 1933 |
| China | 173 | 696 |
| India | 65 | 196 |
| United Kingdom | 43 | 195 |
| Germany | 26 | 72 |
| France | 24 | 55 |
| Israel | 20 | 39 |
| Canada | 19 | 49 |
| Brazil | 16 | 37 |
| Singapore | 12 | 21 |
| South Korea | 12 | 41 |
| Australia | 8 | 56 |
| Mexico | 6 | 16 |
| Indonesia | 6 | 28 |
| Hong Kong | 6 | 18 |
| Sweden | 6 | 63 |
| Netherlands | 6 | 19 |
| Ireland | 5 | 9 |
| Switzerland | 5 | 8 |
| Japan | 5 | 8 |
| Norway | 4 | 5 |
| Finland | 4 | 12 |
| Turkey | 3 | 16 |
| Belgium | 3 | 8 |
| United Arab Emirates | 3 | 5 |
| Spain | 3 | 4 |
| Austria | 2 | 7 |
| Chile | 2 | 3 |
| Denmark | 2 | 7 |
| Colombia | 2 | 6 |
| Thailand | 2 | 3 |
| Vietnam | 2 | 5 |
| South Africa | 2 | 3 |
| Philippines | 2 | 3 |
| Estonia | 2 | 13 |
| Argentina | 1 | 2 |
| Bahamas | 1 | 32 |
| Bermuda | 1 | 2 |
| Czech Republic | 1 | 1 |
| Croatia | 1 | 1 |
| Italy | 1 | 1 |
| Lithuania | 1 | 5 |
| Luxembourg | 1 | 2 |
| Malaysia | 1 | 2 |
| Nigeria | 1 | 2 |
| Senegal | 1 | 2 |

Country and continent figures are based on source labels; not corrected geography. A country-name choropleth may omit certain territories if the map cannot resolve their labels.

## Industries
| Normalized industry | Records | Valuation USD B | Known funding USD B |
| --- | --- | --- | --- |
| fintech | 224 | 882 | 107.996 |
| internet software & services | 205 | 595 | 72.955 |
| e-commerce & direct-to-consumer | 111 | 426 | 74.437 |
| artificial intelligence | 84 | 377 | 46.802 |
| health | 74 | 198 | 33.944 |
| other | 58 | 252 | 40.044 |
| supply chain, logistics, & delivery | 57 | 177 | 44.393 |
| cybersecurity | 50 | 129 | 21.932 |
| data management & analytics | 41 | 136 | 17.981 |
| mobile & telecommunications | 38 | 89 | 14.884 |
| hardware | 34 | 99 | 21.385 |
| auto & transportation | 31 | 99 | 35.074 |
| edtech | 28 | 100 | 21.875 |
| consumer & retail | 25 | 106 | 25.492 |
| travel | 14 | 46 | 12.626 |

Case-folding combines Artificial intelligence and Artificial Intelligence. Fifteen normalized categories remain. Funding totals omit unknown values; these are not assumed to be zero.

## Valuation and funding
| Statistic | Valuation USD B | Funding USD B |
| --- | --- | --- |
| N | 1074 | 1062 |
| Mean | 3.4553 | 0.5573 |
| Standard deviation | 8.5470 | 0.8101 |
| Min | 1 | 0 |
| Q1 | 1 | 0.223 |
| Median / Mediana | 2 | 0.37 |
| Q3 | 3 | 0.60925 |
| Max | 180 | 14 |
| Sum / Soma | 3711 | 591.820 |

| Top valuations | USD B |
| --- | --- |
| Bytedance | 180 |
| SpaceX | 100 |
| SHEIN | 100 |
| Stripe | 95 |
| Klarna | 46 |
| Canva | 40 |
| Checkout.com | 40 |
| Instacart | 39 |
| JUUL Labs | 38 |
| Databricks | 38 |

The ten highest valuations account for 19.29% of reported total valuation. Funding is known for 1,062 records; 12 are unknown and one reports zero. Pearson correlation is 0.5984 over known pairs; not a causal effect. Valuation/funding ratios use positive funding only (1,061 records), median 5.2083. They are not investment returns or profitability. JUUL Labs has the highest reported funding, USD 14 billion.

## Time to unicorn and join cohorts
| Year | Records |
| --- | --- |
| 2007 | 1 |
| 2011 | 2 |
| 2012 | 4 |
| 2013 | 3 |
| 2014 | 13 |
| 2015 | 35 |
| 2016 | 21 |
| 2017 | 44 |
| 2018 | 103 |
| 2019 | 104 |
| 2020 | 108 |
| 2021 | 520 |
| 2022 | 116 |

2021 accounts for 520 records, 48.42% of this snapshot. The 2022 cohort is incomplete. Joined year minus founded year is a calendar-year difference, not exact elapsed time. Excluding the single negative interval gives 1,073 observations, mean 7.0112 and median 6; the maximum is 98 (Otto Bock HealthCare). This snapshot is survivor/selection biased and is not evidence of the global annual rate of unicorn formation.

## Investor mentions
| Investor | Mentions |
| --- | --- |
| Accel | 60 |
| Andreessen Horowitz | 53 |
| Tiger Global Management | 53 |
| Sequoia Capital China | 48 |
| Sequoia Capital | 47 |
| Insight Partners | 47 |
| SoftBank Group | 34 |
| General Catalyst | 34 |
| Lightspeed Venture Partners | 34 |
| Index Ventures | 32 |

Split the selected-investor field on commas and trim whitespace. Counts are mentions in the supplied field, not complete investment histories, deal counts or amounts. There are 1,254 distinct trimmed tokens; aliases may remain.

## Workflow and next steps
Discover: profile shape, types, missingness and identifiers. Structure: parse USD B/M and dates, standardize industry labels, derive year interval and valuation/funding ratio. Clean/validate: retain unknown funding as missing, flag contradictory geography and dates, compare sources using unique names rather than row positions. Join: no external data merged; the comparison is an audit only. Present: publish aggregates, visualizations and reproducible code. Next: validate ambiguous entities and geography, assess selection bias, optionally integrate externally sourced country codes and build a separately dated market update.

[Code](../src/analyze.py) · [Notebook](../notebooks/01_unicorn_eda.ipynb) · [Aggregate results](../results/summary.json) · [Visualizations](../visualizations/README.md)

Independent AI-assisted portfolio; no official coursework solutions or raw course files are published.
