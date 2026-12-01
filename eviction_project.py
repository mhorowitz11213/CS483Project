# Databricks notebook source
# /// script
# [tool.databricks.environment]
# environment_version = "6"
# dependencies = [
#   "geopandas",
#   "statsmodels",
# ]
# ///
# MAGIC %md
# MAGIC # Chicago evictions Model
# MAGIC **Part 1: Loading and Cleaning the Data.**
# MAGIC
# MAGIC | Dataset | Where it is | What we keep |
# MAGIC |---|---|---|
# MAGIC | Eviction Lab (2000–2018) + Chicago Health Atlas | `health_atlas` volume | eviction filings, filing rate, neighbourhood indicators |
# MAGIC | LCBH | `lcbh_raw` volume | eviction filings and rental units (second source, used as a check) |
# MAGIC | Cook County foreclosures 2012 | `lcbh_raw` volume | number of foreclosure filings per tract |
# MAGIC
# MAGIC **Part 2: Models.**
# MAGIC 1. Linear regression, with features chosen by stepwise RMSE selection
# MAGIC 2. Model comparison: baseline averages vs linear regression (also run on Spark) vs ridge vs lasso
# MAGIC
# MAGIC Each model is followed by checks, collected in the checks summary at the end.

# COMMAND ----------

# MAGIC %pip install geopandas statsmodels

# COMMAND ----------

raw = "/Volumes/cs483eviction/raw"

combined_csv = raw + "/health_atlas/cook_county_evictions_combined_2000_2018.csv"
lcbh_dir = raw + "/lcbh_raw"
foreclosure_file = raw + "/lcbh_raw/cook_county_foreclosures_2012.csv"
tract_map_file = raw + "/lcbh_raw/tl_2010_17031_tract10.zip"

# Eviction Lab columns
el_filings_col = "filings"
el_rate_col = "filing_rate"

# Health Atlas columns not used as features
exclude_features = ["cha_evc_2018", "cha_evf_2018"]

panel_table = "cs483eviction.cleaned.lcbh_tract_year"

# COMMAND ----------

import re
from pyspark.sql import functions as F


def tract_id(col_name):
    """Census tract ID as an 11-character string, e.g. '17031010100'."""
    return F.lpad(F.col(col_name).cast("double").cast("long").cast("string"), 11, "0")


def to_number(col_name):
    """Convert a column to a number; anything that isn't a number becomes null."""
    return F.expr("try_cast(`" + col_name + "` AS DOUBLE)")


def safe_name(name):
    """Column names with only lowercase letters, numbers and underscores."""
    return re.sub(r"[^0-9a-zA-Z]+", "_", name).strip("_").lower()


def clean_column_names(spark_df):
    for col_name in spark_df.columns:
        spark_df = spark_df.withColumnRenamed(col_name, safe_name(col_name))
    return spark_df


checks = []


def add_check(name, result, note):
    checks.append({"check": name, "result": str(result), "how to read it": note})


# COMMAND ----------

# MAGIC %md ## 1. Import the Eviction Lab and Chicago Health Atlas data

# COMMAND ----------

combined = spark.read.csv(combined_csv, header=True, inferSchema=True)
combined = clean_column_names(combined)
print("Columns:", combined.columns)

cha_cols = []
for col_name in combined.columns:
    if col_name.startswith("cha_") and col_name != "cha_tract_name":
        cha_cols.append(col_name)

columns_to_keep = [
    tract_id("geoid").alias("tract_id"),
    F.col("year").cast("int").alias("year"),
    to_number(el_filings_col).alias("el_filings"),
    to_number(el_rate_col).alias("el_rate"),
    F.col("cha_tract_name").isNotNull().cast("int").alias("is_chicago"),
]
for col_name in cha_cols:
    columns_to_keep.append(to_number(col_name).alias(col_name))
el_cha = combined.select(columns_to_keep)

el_cha = el_cha.withColumn("el_renters",
                           F.when(F.col("el_rate") > 0, F.col("el_filings") / F.col("el_rate") * 100))

print("Eviction Lab + Health Atlas rows:", el_cha.count(), "| Health Atlas indicators:", len(cha_cols))

# COMMAND ----------

# MAGIC %md ## 2. Import the LCBH evictions and census data

# COMMAND ----------

lcbh_ev = spark.read.csv(lcbh_dir + "/eviction_data_tract.csv", header=True, inferSchema=True)
lcbh_cen = spark.read.csv(lcbh_dir + "/census_data_tract.csv", header=True, inferSchema=True)

lcbh_ev = (lcbh_ev
           .withColumn("tract_id", tract_id("tract"))
           .withColumnRenamed("filing_year", "year")
           .dropDuplicates(["tract_id", "year"])
           .withColumn("acs_key", F.when(F.col("year") <= 2012, "2006-2010").otherwise("2014-2018")))

lcbh_cen = (lcbh_cen
            .withColumn("tract_id", tract_id("tract"))
            .withColumn("acs_key", F.regexp_extract(F.col("census_year").cast("string"), r"^(\d{4}-\d{4})", 1))
            .dropDuplicates(["tract_id", "acs_key"]))

lcbh = (lcbh_ev.join(lcbh_cen.select("tract_id", "acs_key", "housing_units_rental"),
                     ["tract_id", "acs_key"], "left")
        .select("tract_id", F.col("year").cast("int").alias("year"),
                F.col("eviction_filings_total").alias("lcbh_filings"),
                F.col("housing_units_rental").alias("lcbh_renters")))

print("LCBH rows:", lcbh.count())
display(lcbh.limit(5))

# COMMAND ----------

import geopandas as gpd

tracts = gpd.read_file(tract_map_file).to_crs("EPSG:4326")
tracts["tract_id"] = tracts["GEOID10"].astype(str)
tracts = tracts[["tract_id", "geometry"]]

fc = spark.read.csv(foreclosure_file, header=True, inferSchema=True, multiLine=True)
fc = clean_column_names(fc)
fc = fc.dropDuplicates(["doc_number"])
fc = fc.withColumn("year", F.lit(2012))

# Coordinates from location_1, e.g. "(41.88, -87.63)"
fc = (fc
      .withColumn("lat_text", F.regexp_extract(F.col("location_1").cast("string"), r"\(([^,]+),", 1))
      .withColumn("lon_text", F.regexp_extract(F.col("location_1").cast("string"), r",\s*(-?[0-9.]+)\)", 1))
      .withColumn("latitude", to_number("lat_text"))
      .withColumn("longitude", to_number("lon_text")))

fc_pd = fc.filter(F.col("latitude").isNotNull()).select("year", "latitude", "longitude").toPandas()
points = gpd.GeoDataFrame(fc_pd, geometry=gpd.points_from_xy(fc_pd["longitude"], fc_pd["latitude"]),
                          crs="EPSG:4326")
fc_in_tracts = gpd.sjoin(points, tracts, how="inner", predicate="within")

total_foreclosures = fc.count()
matched = len(fc_in_tracts)
print(matched, "of", total_foreclosures, "foreclosures matched to a tract")
add_check("Foreclosures matched to a tract", str(round(matched / total_foreclosures * 100, 1)) + "%",
          "Most should match. A low share means the coordinates weren't read correctly.")

counts_pd = fc_in_tracts.groupby(["tract_id", "year"]).size().reset_index(name="foreclosures")
foreclosure_counts = spark.createDataFrame(counts_pd)

# COMMAND ----------

# MAGIC %md ## 4. Combine everything into one table

# COMMAND ----------

panel = el_cha.join(lcbh, ["tract_id", "year"], "full")
panel = panel.join(foreclosure_counts, ["tract_id", "year"], "left")
panel = panel.withColumn("foreclosures",
                         F.when(F.col("year") == 2012, F.coalesce(F.col("foreclosures"), F.lit(0))))
panel = panel.fillna(0, subset=["is_chicago"])

panel.write.mode("overwrite").option("overwriteSchema", "true").saveAsTable(panel_table)
panel = spark.table(panel_table)
print("panel rows:", panel.count(), "| columns:", len(panel.columns))

display(panel.groupBy("year")
             .agg(F.count("*").alias("tracts"),
                  F.sum("is_chicago").alias("chicago_tracts"),
                  F.sum("el_filings").alias("eviction_lab_filings"),
                  F.sum("lcbh_filings").alias("lcbh_filings"),
                  F.sum("foreclosures").alias("foreclosures"))
             .orderBy("year"))

# COMMAND ----------

# MAGIC %md ## 5. Data checks

# COMMAND ----------

duplicates = panel.groupBy("tract_id", "year").count().filter("count > 1").count()
add_check("Duplicate tract-years", duplicates, "Should be 0: each tract appears once per year.")

bad_ids = panel.filter(F.length("tract_id") != 11).count()
add_check("Tract IDs not 11 characters", bad_ids, "Should be 0: every Census tract ID has 11 digits.")

bad_rates = panel.filter((F.col("el_rate") < 0) | (F.col("el_rate") > 100)).count()
add_check("Eviction Lab rates below 0 or above 100", bad_rates,
          "Should be 0 or close to it: a rate is filings per 100 renter households.")

chicago_tracts = panel.filter("is_chicago = 1").select("tract_id").distinct().count()
add_check("Chicago tracts with Health Atlas data", chicago_tracts,
          "Chicago has about 800 census tracts (2010 boundaries).")

missing_rows = []
for col_name in ["el_filings", "el_rate", "el_renters", "lcbh_filings", "lcbh_renters", "foreclosures"]:
    n_missing = panel.filter(F.col(col_name).isNull()).count()
    missing_rows.append((col_name, n_missing))
display(spark.createDataFrame(missing_rows, "column_name string, rows_missing long"))

for row in checks:
    print(row["check"], "->", row["result"])

# COMMAND ----------

# MAGIC %md # Part 2: Models

# COMMAND ----------

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

n_test_years = 3
blue = "#257de0"
grey = "#9c9c9c"

df = spark.table(panel_table).toPandas()

for col_name in df.columns:
    if col_name.startswith("cha_"):
        tract_values = df.groupby("tract_id")[col_name].max()
        df[col_name] = df[col_name].fillna(df["tract_id"].map(tract_values))
df["is_chicago"] = df["tract_id"].map(df.groupby("tract_id")["is_chicago"].max())

tract_median_renters = df.groupby("tract_id")["el_renters"].median()
df["el_renters"] = df["el_renters"].fillna(df["tract_id"].map(tract_median_renters))

d = df[(df["is_chicago"] == 1) & (df["el_renters"] >= 50) & df["el_rate"].notna()].copy()
d["log_rate"] = np.log1p(d["el_rate"])
print("Model data:", len(d), "tract-years,", d["tract_id"].nunique(), "tracts,",
      d["year"].min(), "to", d["year"].max())

# COMMAND ----------

fig, axes = plt.subplots(1, 3, figsize=(15, 4))
axes[0].hist(d["el_rate"], bins=50, color=blue)
axes[0].set_title("Filing rate (per 100 renter households)", loc="left")
axes[1].hist(d["log_rate"], bins=50, color=blue)
axes[1].set_title("log(1 + rate): closer to symmetric", loc="left")
yearly = d.groupby("year")[["el_filings", "el_renters"]].sum()
axes[2].plot(yearly.index, yearly["el_filings"] / yearly["el_renters"] * 100, color=blue, linewidth=2, marker="o")
axes[2].set_title("Chicago filing rate by year", loc="left")
for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.show()

# COMMAND ----------

# MAGIC %md ## Choose features

# COMMAND ----------

cha_cols = []
for col_name in d.columns:
    if col_name.startswith("cha_") and col_name not in exclude_features:
        cha_cols.append(col_name)

tract_table = d.groupby("tract_id")[cha_cols + ["log_rate"]].mean()

usable = []
for col_name in cha_cols:
    if tract_table[col_name].isna().mean() <= 0.2:  # drop indicators missing for more than 20% of tracts
        usable.append(col_name)

corr = tract_table[usable].corrwith(tract_table["log_rate"]).dropna()
corr = corr.loc[corr.abs().sort_values(ascending=False).index]
display(corr.round(3).rename("corr_with_log_rate").reset_index())
print("Top 3 determinants:", corr.head(3).round(3).to_dict())

# Drop features correlated above 0.8 with a stronger (higher-ranked) feature
candidates = []
for col_name in corr.index:
    too_similar = False
    for chosen in candidates:
        if abs(tract_table[col_name].corr(tract_table[chosen])) > 0.8:
            too_similar = True
    if not too_similar:
        candidates.append(col_name)
print("Candidates:", candidates)

feature_stats = {}
for col_name in candidates:
    median = d[col_name].median()
    filled = d[col_name].fillna(median)
    feature_stats[col_name] = [median, filled.mean(), filled.std()]


def prepare_features(frame):
    for col_name in candidates:
        median, mean, sd = feature_stats[col_name]
        frame[col_name] = (frame[col_name].fillna(median) - mean) / sd
    return frame


d = prepare_features(d)

# COMMAND ----------

# Stepwise selection: feed the candidates into the regression one at a time (in order of
# correlation) and keep a feature only if it lowers the RMSE.
# RMSE comes from 5 folds by tract on the training years only, so the test years stay unseen.
years = sorted(d["year"].unique())
sel = d[d["year"] < years[-n_test_years]]
sel_fold = pd.factorize(sel["tract_id"])[0] % 5


def cv_rmse(cols):
    x = np.column_stack([np.ones(len(sel))] + [sel[c].to_numpy(dtype=float) for c in cols + ["year"]])
    y = sel["log_rate"].to_numpy(dtype=float)
    errors = []
    for f in range(5):
        tr, te = sel_fold != f, sel_fold == f
        b = np.linalg.lstsq(x[tr], y[tr], rcond=None)[0]
        errors.append(y[te] - x[te] @ b)
    return np.sqrt(np.mean(np.concatenate(errors) ** 2))


features = []
current_rmse = cv_rmse(features)
step_rows = [{"feature": "(year only)", "rmse_with_feature": current_rmse, "change": np.nan, "added": "start"}]
for col_name in candidates:
    new_rmse = cv_rmse(features + [col_name])
    added = new_rmse < current_rmse
    step_rows.append({"feature": col_name, "rmse_with_feature": new_rmse,
                      "change": new_rmse - current_rmse, "added": "yes" if added else "no"})
    if added:
        features.append(col_name)
        current_rmse = new_rmse
stepwise = pd.DataFrame(step_rows)
display(stepwise.round(4))
print("Features:", features)
add_check("Stepwise RMSE: features kept", str(len(features)) + " of " + str(len(candidates)),
          "Each kept feature lowered the RMSE on the training years.")

# COMMAND ----------

# MAGIC %md ## Model 1: Linear regression (OLS)

# COMMAND ----------

import statsmodels.formula.api as smf
from statsmodels.stats.outliers_influence import variance_inflation_factor

formula = "log_rate ~ " + " + ".join(features) + " + C(year)"
tract_groups = pd.factorize(d["tract_id"])[0]
ols = smf.ols(formula, data=d).fit(cov_type="cluster", cov_kwds={"groups": tract_groups})

coef = pd.DataFrame({"coef": ols.params[features], "p_value": ols.pvalues[features]})
coef["pct_change_per_SD"] = (np.exp(coef["coef"]) - 1) * 100
print("R-squared:", round(ols.rsquared, 3), "| observations:", int(ols.nobs))
display(coef.round(3).reset_index().rename(columns={"index": "feature"}))

# COMMAND ----------

# MAGIC %md ### Model 1 checks

# COMMAND ----------

# Residual plots
fig, axes = plt.subplots(1, 2, figsize=(11, 4))
axes[0].scatter(ols.fittedvalues, ols.resid, s=4, alpha=0.3, color=blue)
axes[0].axhline(0, color=grey, linewidth=1)
axes[0].set(xlabel="Fitted value", ylabel="Residual")
axes[0].set_title("Residuals vs fitted", loc="left")
axes[1].hist(ols.resid, bins=50, color=blue)
axes[1].set_title("Residual distribution", loc="left")
for ax in axes:
    ax.spines[["top", "right"]].set_visible(False)
plt.tight_layout()
plt.show()
add_check("Model 1: mean residual (size)", round(abs(ols.resid.mean()), 4), "Should be about 0.")

# VIF
x_vif = d[features].to_numpy()
vif_rows = []
for i in range(len(features)):
    vif_rows.append({"feature": features[i], "VIF": variance_inflation_factor(x_vif, i)})
vif = pd.DataFrame(vif_rows)
display(vif.round(2))
add_check("Model 1: largest VIF", round(vif["VIF"].max(), 2), "Below 5 means multicollinearity isn't a big problem.")

# Year dummies only vs full model
ols_years_only = smf.ols("log_rate ~ C(year)", data=d).fit()
print("R-squared, year dummies only:", round(ols_years_only.rsquared, 3))
print("R-squared, with neighbourhood features:", round(ols.rsquared, 3))
add_check("Model 1: R-squared added by neighbourhood features",
          round(ols.rsquared - ols_years_only.rsquared, 3),
          "How much of the variation the neighbourhood features explain beyond year-to-year changes.")

# Clustered vs regular standard errors
ols_plain = smf.ols(formula, data=d).fit()
se_table = pd.DataFrame({"se_regular": ols_plain.bse[features], "se_clustered": ols.bse[features]})
se_table["ratio"] = se_table["se_clustered"] / se_table["se_regular"]
display(se_table.round(3).reset_index().rename(columns={"index": "feature"}))
add_check("Model 1: clustered / regular standard error (average)", round(se_table["ratio"].mean(), 2),
          "Above 1 means regular standard errors would have made results look more certain than they are.")

# COMMAND ----------

# MAGIC %md ## Helper functions

# COMMAND ----------

class Standardizer:
    """Centers each column to mean 0 and scales it to standard deviation 1."""
    def fit(self, x):
        x = np.asarray(x, dtype=float)
        self.mean = x.mean(axis=0)
        sd = x.std(axis=0)
        self.sd = np.where(sd == 0, 1.0, sd)
        return self

    def transform(self, x):
        return (np.asarray(x, dtype=float) - self.mean) / self.sd


def r2_score_np(y_true, y_pred):
    y_true = np.asarray(y_true, dtype=float)
    y_pred = np.asarray(y_pred, dtype=float)
    ss_res = np.sum((y_true - y_pred) ** 2)
    ss_tot = np.sum((y_true - y_true.mean()) ** 2)
    return 1 - ss_res / ss_tot


def mse_np(y_true, y_pred):
    return np.mean((np.asarray(y_true, dtype=float) - np.asarray(y_pred, dtype=float)) ** 2)


def mae_np(y_true, y_pred):
    return np.mean(np.abs(np.asarray(y_true, dtype=float) - np.asarray(y_pred, dtype=float)))


def group_kfold_indices(groups, n_splits=5):
    """Yields (train_rows, test_rows) so no group appears in both (same idea as GroupKFold)."""
    groups = np.asarray(groups)
    _, inverse, counts = np.unique(groups, return_inverse=True, return_counts=True)
    fold_of_group = np.zeros(len(counts), dtype=int)
    fold_size = np.zeros(n_splits)
    # Biggest groups first, each to the fold that currently has the fewest rows
    for g in np.argsort(-counts, kind="stable"):
        f = int(np.argmin(fold_size))
        fold_of_group[g] = f
        fold_size[f] += counts[g]
    fold_of_row = fold_of_group[inverse]
    for f in range(n_splits):
        yield np.where(fold_of_row != f)[0], np.where(fold_of_row == f)[0]


def tune_by_group_cv(make_model, settings, x, y, groups, n_splits=5):
    """Try each setting with group folds, keep the best average R2, refit on all rows."""
    x = np.asarray(x, dtype=float)
    y = np.asarray(y, dtype=float)
    fold_means = []
    for setting in settings:
        scores = []
        for tr, te in group_kfold_indices(groups, n_splits):
            m = make_model(**setting).fit(x[tr], y[tr])
            scores.append(r2_score_np(y[te], m.predict(x[te])))
        fold_means.append(np.mean(scores))
    best = settings[int(np.argmax(fold_means))]
    model = make_model(**best).fit(x, y)
    model.best_params_ = best
    return model


class MeanRegressor:
    """Baseline: always predicts the training average."""
    def fit(self, x, y):
        self.mean_ = np.mean(np.asarray(y, dtype=float))
        return self

    def predict(self, x):
        return np.full(len(x), self.mean_)


class LinearRegressionNP:
    """Ordinary least squares with an intercept, on standardized features."""
    def fit(self, x, y):
        y = np.asarray(y, dtype=float)
        self.scaler = Standardizer().fit(x)
        xs = self.scaler.transform(x)
        self.y_mean = y.mean()
        self.coef_ = np.linalg.lstsq(xs, y - self.y_mean, rcond=None)[0]
        return self

    def predict(self, x):
        return self.scaler.transform(x) @ self.coef_ + self.y_mean


class RidgeNP:
    """Ridge regression (L2 penalty, intercept not penalized), on standardized features."""
    def __init__(self, alpha=1.0):
        self.alpha = alpha

    def fit(self, x, y):
        y = np.asarray(y, dtype=float)
        self.scaler = Standardizer().fit(x)
        xs = self.scaler.transform(x)
        self.y_mean = y.mean()
        p = xs.shape[1]
        self.coef_ = np.linalg.solve(xs.T @ xs + self.alpha * np.eye(p), xs.T @ (y - self.y_mean))
        return self

    def predict(self, x):
        return self.scaler.transform(x) @ self.coef_ + self.y_mean


class LassoNP:
    """Lasso (L1 penalty) fitted by coordinate descent, on standardized features."""
    def __init__(self, alpha=0.1, max_iter=10000, tol=1e-6):
        self.alpha = alpha
        self.max_iter = max_iter
        self.tol = tol

    def fit(self, x, y):
        y = np.asarray(y, dtype=float)
        self.scaler = Standardizer().fit(x)
        xs = self.scaler.transform(x)
        self.y_mean = y.mean()
        n, p = xs.shape
        r = y - self.y_mean          # current residuals
        col_sq = (xs ** 2).sum(axis=0) / n
        w = np.zeros(p)
        for _ in range(self.max_iter):
            w_old = w.copy()
            for j in range(p):
                if col_sq[j] == 0:
                    continue
                r += xs[:, j] * w[j]  # remove feature j's contribution
                rho = xs[:, j] @ r / n
                w[j] = np.sign(rho) * max(abs(rho) - self.alpha, 0.0) / col_sq[j]
                r -= xs[:, j] * w[j]  # put it back with the new weight
            if np.max(np.abs(w - w_old)) < self.tol:
                break
        self.coef_ = w
        return self

    def predict(self, x):
        return self.scaler.transform(x) @ self.coef_ + self.y_mean


# COMMAND ----------

# MAGIC %md ## Model 2: Compare prediction models

# COMMAND ----------

x_cols = features + ["year"]
MODEL_NAMES = ["Baseline (predict the average)", "Linear regression", "Ridge", "Lasso"]


def fit_model(name, x, y, groups):
    """Fit one model by name. Ridge and Lasso are tuned with group CV first."""
    if name == "Baseline (predict the average)":
        return MeanRegressor().fit(x, y)
    if name == "Linear regression":
        return LinearRegressionNP().fit(x, y)
    if name == "Ridge":
        return tune_by_group_cv(RidgeNP, [{"alpha": a} for a in [0.1, 1, 10, 100]], x, y, groups)
    if name == "Lasso":
        return tune_by_group_cv(LassoNP, [{"alpha": a} for a in [0.001, 0.01, 0.1]], x, y, groups)
    raise ValueError("Unknown model: " + name)


years = sorted(d["year"].unique())
print("Tract-years with data, by year:", d.groupby("year").size().to_dict())
test_years = []
for y in years[-n_test_years:]:
    test_years.append(int(y))
train = d[d["year"] < min(test_years)]
test = d[d["year"].isin(test_years)]
print("Train:", int(years[0]), "to", min(test_years) - 1, "(", len(train), "rows ) | Test:", test_years,
      "(", len(test), "rows )")

x_train, y_train, train_groups = train[x_cols], train["log_rate"], train["tract_id"]
x_test, y_test = test[x_cols], test["log_rate"]

models = {}
results = []
for name in MODEL_NAMES:
    model = fit_model(name, x_train, y_train, train_groups)
    models[name] = model
    train_pred = model.predict(x_train)
    pred = model.predict(x_test)
    tuned_setting = ""
    if hasattr(model, "best_params_"):
        tuned_setting = str(model.best_params_)
    results.append({
        "model": name,
        "train R2": r2_score_np(y_train, train_pred),
        "test R2": r2_score_np(y_test, pred),
        "RMSE (log scale)": np.sqrt(mse_np(y_test, pred)),
        "MAE (filings per 100 renters)": mae_np(np.expm1(y_test), np.expm1(pred)),
        "tuned setting": tuned_setting,
    })

# Baseline: each tract's own past average
tract_past_average = train.groupby("tract_id")["log_rate"].mean()
past_pred = test["tract_id"].map(tract_past_average).fillna(y_train.mean()).to_numpy()
results.append({
    "model": "Baseline (tract's own past average)",
    "train R2": np.nan,
    "test R2": r2_score_np(y_test, past_pred),
    "RMSE (log scale)": np.sqrt(mse_np(y_test, past_pred)),
    "MAE (filings per 100 renters)": mae_np(np.expm1(y_test), np.expm1(past_pred)),
    "tuned setting": "",
})

results = pd.DataFrame(results).sort_values("test R2", ascending=False)
display(results.round(3))
best_name = results.iloc[0]["model"]
print("Best on the test years:", best_name)

# COMMAND ----------

# MAGIC %md ### Linear regression on Spark

# COMMAND ----------

from pyspark.ml.feature import VectorAssembler
from pyspark.ml.regression import LinearRegression
from pyspark.ml.evaluation import RegressionEvaluator

# Same linear regression, run on Spark MLlib (trained before the test years, tested on the test years)
model_sdf = spark.createDataFrame(d[["tract_id", "year", "log_rate"] + features].astype({"year": "int64"}))
assembler = VectorAssembler(inputCols=x_cols, outputCol="x")
train_sdf = assembler.transform(model_sdf.filter(F.col("year") < min(test_years)))
test_sdf = assembler.transform(model_sdf.filter(F.col("year").isin(test_years)))

spark_lr = LinearRegression(featuresCol="x", labelCol="log_rate", regParam=0.0, solver="normal").fit(train_sdf)
spark_pred = spark_lr.transform(test_sdf)
spark_r2 = RegressionEvaluator(labelCol="log_rate", predictionCol="prediction", metricName="r2").evaluate(spark_pred)
spark_rmse = RegressionEvaluator(labelCol="log_rate", predictionCol="prediction", metricName="rmse").evaluate(spark_pred)
print("Spark linear regression on the test years: R2 =", round(spark_r2, 3), "| RMSE =", round(spark_rmse, 3))

lin_r2 = results[results["model"] == "Linear regression"]["test R2"].iloc[0]
add_check("Model 2: Spark R2 minus linear regression R2", round(spark_r2 - lin_r2, 4),
          "Should be about 0: Spark fits the same model.")

# COMMAND ----------

# MAGIC %md ### Model 2 checks

# COMMAND ----------

# Test on tracts the models have never seen
x_all, y_all, groups_all = d[x_cols], d["log_rate"], d["tract_id"]
new_tract_scores = {name: [] for name in MODEL_NAMES}

for train_idx, test_idx in group_kfold_indices(groups_all, n_splits=5):
    for name in MODEL_NAMES:
        fold_model = fit_model(name, x_all.iloc[train_idx], y_all.iloc[train_idx], groups_all.iloc[train_idx])
        pred = fold_model.predict(x_all.iloc[test_idx])
        new_tract_scores[name].append(r2_score_np(y_all.iloc[test_idx], pred))

compare_rows = []
for name in new_tract_scores:
    year_r2 = results[results["model"] == name]["test R2"].iloc[0]
    compare_rows.append({"model": name,
                         "R2, later years (same tracts)": year_r2,
                         "R2, new tracts": np.mean(new_tract_scores[name])})
compare = pd.DataFrame(compare_rows)
compare["drop"] = compare["R2, later years (same tracts)"] - compare["R2, new tracts"]
display(compare.round(3))

lin_compare = compare[compare["model"] == "Linear regression"].iloc[0]
add_check("Model 2: linear regression R2 on new tracts", round(lin_compare["R2, new tracts"], 3),
          "Compare with its R2 on later years. A big drop means it was mostly remembering tracts.")

# Past-average baseline
past_r2 = results[results["model"] == "Baseline (tract's own past average)"]["test R2"].iloc[0]
add_check("Model 2: R2 of 'tract's own past average' baseline", round(past_r2, 3),
          "If this matches the best model, eviction rates mostly stay the same within a tract.")

# COMMAND ----------

# MAGIC %md ## Checks summary

# COMMAND ----------

checks_table = pd.DataFrame(checks)
display(checks_table)

# COMMAND ----------

# MAGIC %md ## Save Results

# COMMAND ----------

def save(pdf, name):
    new_names = {}
    for col_name in pdf.columns:
        new_names[col_name] = safe_name(str(col_name))
    pdf = pdf.rename(columns=new_names)
    (spark.createDataFrame(pdf).write.mode("overwrite").option("overwriteSchema", "true")
          .saveAsTable("cs483eviction.cleaned." + name))
    print("saved", name)


save(corr.rename("corr_with_log_rate").reset_index().rename(columns={"index": "feature"}), "feature_correlations")
save(stepwise, "stepwise_rmse")
save(results, "model_comparison")
save(compare, "model_new_tract_check")
save(coef.reset_index().rename(columns={"index": "feature"}), "ols_coefficients")
save(checks_table, "checks_summary")

# COMMAND ----------

# MAGIC %md ## AI Usage Statement
# MAGIC We used Claude (Opus 5.5, Anthropic) to help write the PySpark and Python code that combines the Eviction Lab, Chicago Health Atlas, LCBH and Cook County foreclosure data into one tract-by-year table, as permitted by CS483. Claude also wrote the code for our models (stepwise feature selection, linear regression, also run on Spark MLlib, ridge, lasso and the baseline averages) and the checks that test them. All AI-written code was run on our data, checked against the actual outputs, and edited by our team, and we wrote the final conclusions ourselves.