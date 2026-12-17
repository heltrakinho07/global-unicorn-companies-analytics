"""Reproducible unicorn EDA / EDA reproduzível de empresas unicórnio."""
import argparse, json, hashlib
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import plotly.express as px

def load(path, modified=False):
    raw = pd.read_csv(path)
    d = raw.copy()
    d["valuation_usd_b"] = pd.to_numeric(d.Valuation.astype(str).str.replace(r"[$B]", "", regex=True), errors="coerce")
    money = d.Funding.str.extract(r"^\$([\d.]+)([MB])$")
    d["funding_usd_b"] = pd.to_numeric(money[0],errors="coerce") * money[1].map({"M":0.001,"B":1})
    d["joined_date"] = pd.to_datetime(d["Date Joined"],format="%Y-%m-%d" if modified else "%m/%d/%y",errors="coerce")
    d["joined_year"] = d.joined_date.dt.year
    d["years_to_unicorn"] = d.joined_year - d["Year Founded"]
    d["industry_normalized"] = d.Industry.str.strip().str.casefold().replace({"data management and analytics":"data management & analytics"})
    d["valuation_funding_ratio"] = d.valuation_usd_b / d.funding_usd_b.where(d.funding_usd_b.gt(0))
    return raw,d

def audit(raw,d,path):
    lag=d.years_to_unicorn
    return {"sha256":hashlib.sha256(Path(path).read_bytes()).hexdigest(),
            "rows":len(raw),"columns":len(raw.columns),"missing_cells":int(raw.isna().sum().sum()),
            "missing_by_column":{k:int(v) for k,v in raw.isna().sum().items()},
            "duplicate_rows":int(raw.duplicated().sum()),"distinct_company_names":int(raw.Company.nunique()),
            "country_labels":int(raw["Country/Region"].nunique()),"raw_industries":int(raw.Industry.nunique()),
            "normalized_industries":int(d.industry_normalized.nunique()),
            "valuation_total_usd_b":float(d.valuation_usd_b.sum()),
            "valuation_mean_usd_b":float(d.valuation_usd_b.mean()),"valuation_median_usd_b":float(d.valuation_usd_b.median()),
            "known_funding_rows":int(d.funding_usd_b.notna().sum()),"unknown_funding_rows":int(d.funding_usd_b.isna().sum()),
            "zero_funding_rows":int(d.funding_usd_b.eq(0).sum()),"known_funding_usd_b":round(float(d.funding_usd_b.sum()),6),
            "negative_year_intervals":int(lag.lt(0).sum()),"median_nonnegative_years":float(lag[lag.ge(0)].median()),
            "mean_nonnegative_years":float(lag[lag.ge(0)].mean()),"funding_valuation_pearson":float(d.valuation_usd_b.corr(d.funding_usd_b)),
            "earliest_joined":str(d.joined_date.min().date()),"latest_joined":str(d.joined_date.max().date()),
            "joined_after_march_2022":int(d.joined_date.gt("2022-03-31").sum())}

def analyze(original, modified, output="outputs"):
    out=Path(output);out.mkdir(parents=True,exist_ok=True)
    a,d=load(original); b,e=load(modified,True)
    # Only match names unique in each input: no positional alignment or ambiguous entity merge.
    x=d[~d.Company.duplicated(False)].set_index("Company")
    y=e[~e.Company.duplicated(False)].set_index("Company")
    keys=x.index.intersection(y.index)
    columns=["valuation_usd_b","joined_date","Industry","City","Country/Region","Continent","Year Founded","Funding","Select Investors"]
    changes={c:int((x.loc[keys,c].astype(str).fillna("<NA>")!=y.loc[keys,c].astype(str).fillna("<NA>")).sum()) for c in columns}
    summary={"original":audit(a,d,original),"modified":audit(b,e,modified),
             "comparison":{"unique_name_matches":len(keys),"only_original_names":sorted(set(a.Company)-set(b.Company)),
                           "only_modified_names":sorted(set(b.Company)-set(a.Company)),"different_values_by_field":changes}}
    tables={}
    for label,frame in [("original",a),("modified",b)]:
        tables[label+"_profile"]=pd.DataFrame({"dtype":frame.dtypes.astype(str),"missing":frame.isna().sum(),"non_null":frame.notna().sum(),"distinct":frame.nunique()})
    for key,col in [("countries","Country/Region"),("continents","Continent"),("industries","industry_normalized"),("joined_years","joined_year")]:
        tables[key]=d.groupby(col,dropna=False).agg(records=("Company","size"),valuation_usd_b=("valuation_usd_b","sum"),known_funding_usd_b=("funding_usd_b",lambda s:s.sum(min_count=1)),known_funding_records=("funding_usd_b","count")).sort_values("records",ascending=False)
    tables["investor_mentions"]=d["Select Investors"].dropna().str.split(",").explode().str.strip().loc[lambda s:s.ne("")].value_counts().to_frame("mentions")
    tables["numeric_statistics"]=d[["valuation_usd_b","funding_usd_b","years_to_unicorn","valuation_funding_ratio"]].describe().T
    tables["top_valuations"]=d.nlargest(10,"valuation_usd_b")[["Company","valuation_usd_b"]]
    tables["top_funding"]=d.nlargest(10,"funding_usd_b")[["Company","funding_usd_b"]]
    tables["country_continent_conflicts"]=d.groupby("Country/Region").Continent.nunique().loc[lambda s:s.gt(1)].to_frame("continent_labels")
    for key,t in tables.items():t.to_csv(out/f"{key}.csv")
    (out/"summary.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False),encoding="utf-8")
    def bar(s,name,title):
        ax=s.plot.barh(figsize=(10,5),title=title,color="#157d83");ax.invert_yaxis()
        ax.set_xlabel("Company records / Registos")
        ax.figure.tight_layout();ax.figure.savefig(out/f"{name}.png",dpi=160);plt.close(ax.figure)
    bar(tables["countries"].records.head(10),"countries","Top countries / Principais países")
    bar(tables["continents"].records,"continents","Recorded continents / Continentes registados")
    bar(tables["industries"].records.head(10),"industries","Industries / Indústrias")
    bar(tables["investor_mentions"].mentions.head(10),"investors","Investor mentions / Menções de investidores")
    ax=tables["joined_years"].records.sort_index().plot.bar(figsize=(10,5),title="Joined year / Ano de entrada")
    ax.set_ylabel("Records / Registos");ax.figure.tight_layout();ax.figure.savefig(out/"joined_years.png",dpi=160);plt.close(ax.figure)
    ax=d.plot.scatter(x="funding_usd_b",y="valuation_usd_b",alpha=.35,figsize=(9,5),title="Funding vs valuation / Financiamento e avaliação")
    ax.figure.tight_layout();ax.figure.savefig(out/"funding_valuation.png",dpi=160);plt.close(ax.figure)
    geo=tables["countries"].reset_index()
    fig=px.choropleth(geo,locations="Country/Region",locationmode="country names",color="records",hover_data=["valuation_usd_b"],title="Historical unicorn records / Registos históricos")
    fig.write_html(out/"world_map.html",include_plotlyjs=True)
    return d,tables,summary

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("original");p.add_argument("modified");p.add_argument("--output",default="outputs")
    args=p.parse_args();_,_,s=analyze(args.original,args.modified,args.output);print(json.dumps(s,indent=2))
