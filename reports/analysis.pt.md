# Empresas unicórnio globais — Relatório EDA

[Início](../README.pt.md) | [English](analysis.en.md)

## Resumo executivo
O objectivo é caracterizar os registos históricos fornecidos para a prática, comparar duas versões dos dados e demonstrar EDA reproduzível. O ficheiro original contém 1.074 registos e 10 colunas. O valor total reportado é de 3.711 mil milhões USD e o financiamento conhecido totaliza 591,820 mil milhões USD. A avaliação mediana é de 2 mil milhões USD. Estados Unidos e China concentram 735 registos (68,44%). Fintech lidera os sectores normalizados com 224 registos. Entre intervalos de anos civis não negativos, o tempo mediano até unicórnio é seis anos. A correlação descritiva de Pearson entre financiamento e avaliação é 0,5984. Os resultados descrevem a amostra fornecida, não o mercado actual.

## Dicionário de dados
| Campo | Significado |
| --- | --- |
| Company | Nome; não é identificador único |
| Valuation | Avaliação reportada em mil milhões USD |
| Date Joined | Data de alcance do estatuto |
| Industry | Sector |
| City | Cidade de fundação |
| Country/Region | País/região de fundação |
| Continent | Continente registado |
| Year Founded | Ano de fundação |
| Funding | Financiamento em milhões/mil milhões USD ou desconhecido |
| Select Investors | Investidores seleccionados, não exaustivos |

## Qualidade e comparação das fontes
| Indicador | Original | Modificado |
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
| Known funding (USD B) | 591,820 | 591,287 |

O ficheiro modificado não é apenas uma alteração de formato. Cresta e Loom estão ausentes; BrewDog, ZocDoc e SoundHound repetem-se. Contém o rótulo UnitedKingdom. Excluindo nomes ambíguos em qualquer ficheiro, restam 1.067 correspondências por nome único: 25 rótulos brutos de indústria, dois anos de fundação e um campo de investidores diferem; avaliação normalizada, data de entrada, cidade, país, continente e financiamento coincidem nessas correspondências. A ordem das linhas não identifica entidades. Os registos Bolt no original correspondem a combinações distintas de país/sector e não devem ser eliminados automaticamente. Yidian Zixun no original e InVision no modificado têm intervalos temporais negativos. Promasidor Holdings, na África do Sul, está classificada como Ásia. O rótulo África tem três linhas, enquanto África do Sul, Nigéria e Senegal somam quatro. Preservar rótulos e sinalizar a divergência. O curso indica Março de 2022, mas três datas originais vão além desse mês, até 5 de Abril.

## Distribuição geográfica
| Continente registado | Registos | Share / % | Valuation USD B |
| --- | --- | --- | --- |
| North America | 589 | 54,84% | 2032 |
| Asia | 310 | 28,86% | 1067 |
| Europe | 143 | 13,31% | 503 |
| South America | 21 | 1,96% | 48 |
| Oceania | 8 | 0,74% | 56 |
| Africa | 3 | 0,28% | 5 |

| País/região | Registos | Valuation USD B |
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

Os valores por país e continente baseiam-se nos rótulos de origem, não em geografia corrigida. Um mapa por nome de país pode omitir territórios cujos rótulos não sejam reconhecidos.

## Indústrias
| Indústria normalizada | Registos | Valuation USD B | Known funding USD B |
| --- | --- | --- | --- |
| fintech | 224 | 882 | 107,996 |
| internet software & services | 205 | 595 | 72,955 |
| e-commerce & direct-to-consumer | 111 | 426 | 74,437 |
| artificial intelligence | 84 | 377 | 46,802 |
| health | 74 | 198 | 33,944 |
| other | 58 | 252 | 40,044 |
| supply chain, logistics, & delivery | 57 | 177 | 44,393 |
| cybersecurity | 50 | 129 | 21,932 |
| data management & analytics | 41 | 136 | 17,981 |
| mobile & telecommunications | 38 | 89 | 14,884 |
| hardware | 34 | 99 | 21,385 |
| auto & transportation | 31 | 99 | 35,074 |
| edtech | 28 | 100 | 21,875 |
| consumer & retail | 25 | 106 | 25,492 |
| travel | 14 | 46 | 12,626 |

A normalização de maiúsculas/minúsculas combina Artificial intelligence e Artificial Intelligence. Restam 15 categorias normalizadas. Os totais de financiamento excluem valores desconhecidos; estes não são assumidos como zero.

## Avaliação e financiamento
| Estatística | Valuation USD B | Funding USD B |
| --- | --- | --- |
| N | 1074 | 1062 |
| Média | 3,4553 | 0,5573 |
| Desvio-padrão | 8,5470 | 0,8101 |
| Min | 1 | 0 |
| Q1 | 1 | 0.223 |
| Median / Mediana | 2 | 0.37 |
| Q3 | 3 | 0.60925 |
| Max | 180 | 14 |
| Sum / Soma | 3711 | 591,820 |

| Maiores avaliações | USD B |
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

As dez maiores avaliações representam 19,29% do total reportado. O financiamento é conhecido em 1.062 registos; 12 são desconhecidos e um reporta zero. A correlação de Pearson é 0,5984 nos pares conhecidos; não representa efeito causal. A razão avaliação/financiamento utiliza apenas valores positivos (1.061 registos), com mediana 5,2083. Não representa retorno de investimento nem rentabilidade. JUUL Labs tem o maior financiamento reportado, 14 mil milhões USD.

## Tempo até unicórnio e coortes
| Ano | Registos |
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

2021 corresponde a 520 registos, 48,42% da amostra. A coorte de 2022 está incompleta. A diferença entre ano de entrada e ano de fundação é uma aproximação em anos civis, não tempo exacto. Excluindo o intervalo negativo, restam 1.073 observações, média 7,0112 e mediana 6; o máximo é 98 (Otto Bock HealthCare). A amostra está sujeita a enviesamento de selecção/sobrevivência e não demonstra a taxa global anual de formação de unicórnios.

## Menções de investidores
| Investidor | Menções |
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

Separar o campo de investidores por vírgulas e remover espaços. Contagens representam menções no campo fornecido, não históricos completos, negócios ou montantes. Há 1.254 rótulos distintos após remoção de espaços; podem permanecer aliases.

## Fluxo de trabalho e próximas etapas
Discover: caracterizar dimensões, tipos, ausências e identificadores. Structure: converter USD B/M e datas, normalizar sectores, derivar intervalo anual e razão avaliação/financiamento. Clean/validate: conservar financiamento desconhecido como ausente, sinalizar geografia e datas contraditórias, comparar fontes por nomes únicos em vez de posições. Join: não houve junção com dados externos; a comparação é apenas auditoria. Present: publicar agregados, visualizações e código reproduzível. Próximos passos: validar entidades e geografia, avaliar enviesamento e, opcionalmente, integrar códigos nacionais externos e produzir actualização de mercado com data própria.

[Código](../src/analyze.py) · [Notebook](../notebooks/01_unicorn_eda.ipynb) · [Resultados agregados](../results/summary.json) · [Visualizações](../visualizations/README.md)

Portfólio independente com assistência de IA; não são publicados exercícios oficiais resolvidos nem ficheiros brutos do curso.
