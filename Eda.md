# Exploratory Data Analysis
# Matthew Horowitz, Rana Aslam, Ramon Vazquez, Nick Laird

## Methodology

Our team looked at housing instability within Chicago and Milwaukee using five different sources. Firstly, we used the Princeton Eviction Lab Tract panel joined with the Chicago Health Atlas indicators, the Law Center for Better Housing (LCBH) eviction and census files (2010–2019), and the 2012 Cook County foreclosure filings. For Milwaukee, we used the Marquette Lubar Center foreclosure dataset and the City of Milwaukee property sales for 2010 and 2020. All work was ran using these datasets on Databricks. The raw volumes are in cs483eviction.raw, and cleaned outputs were saved as tables.

We cleaned our dataset by firstly organizing joins through tract IDs, PINs, and column names. We removed duplicates in our dataset and filled in missing numbers with medians to avoid NULL pieces of data. We also took out any outliers within our dataset and categories that weren't included throughout every column as well. Lastly, we can tests to confirm the cleaned data had no gaps or impossible values.

## Key Findings:

Filling Rates went from a low 4% to a peak of 5.65% during 2008-2009 financial crisis. While Chicago tracts generate higher raw eviction counts, Suburban Cook County has higher normalized eviction intensity across both filing rates  and judgement rates. Tracts in the highest SVI quartile averaged 6.47% annual filing rates and 2.37% judgement rates which is nearly 3× the rates of the lowest quartile. Median Household Income and Social Vulnerability Index are strongly collinear, as are Poverty Rate and Income, and Filings with Judgements.

## Spark DAG Verification

The screenshots below were exported from Databricks and show the DAG plans for our combined data models. The first DAG counts the rows in the Chicago eviction data.

![Eviction project count DAG](images/dag/eviction_project_count_dag.jpg)

The second DAG saves the cleaned Milwaukee tables.

![Delta writes of cleaned Milwaukee tables](images/dag/descstats_delta_writes.png)

The third DAG balances the Milwaukee foreclosure data before training the model.

![Logistic regression rebalancing DAG](images/dag/ml_logistic_rebalance_dag.png)

![Logistic regression rebalancing DAG](images/dag/EDA_Regression.png)


Together, these findings show that foreclosure risk is the highest within disadvantaged neighberhoods. 