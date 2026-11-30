Matthew Horowitz Rana Aslam Ramon Vazquez Nick Laird

ML Report

Section One: Research Topic and Questions

Foreclosures remain a major issue for the American housing market. The loss of home introduces housing instability, potential homelessness, loss of credit worthiness, and financial hardship. As a result, all attempts must be made to understand what causes foreclosures, so that policy makers can work to diminish the potential for foreclosures, bringing greater housing and financial stability to the American populace.

This report aims to uncover the apex attributes that can best predict a foreclosure. 

In particular, this report is namely interested in answering the following Questions:

1. What causes a foreclosure? What are the key features or aspects of the housing market that best predict if a foreclosure will occur?

2. <ADD ANOTHER RESEARCH QUESTION>


In addition to the above research question, graduate student Matthew Horowitz built onto the research by looking at the following two questions:

1. What features best determine which home sales price? Given that those in financial hardship can always sell a home, if they can get a sufficient price and stave off a short sale, they can avoid a foreclosure and finanical ruin.

2. Can the features that best explain the variation in housing price also help to better understand what causes a foreclosure?

The goal in answering these questions is to a) understand the anticendents that lead to a foreclosure and b) potentially proffer solutions to mitigate foreclosures.

Section Two: Datasets

To answer these questions, the following datasets were examined:

1. The Law Center for Better Housing Chicago Eviction Data: http://eviction.lcbh.org. To access the data simply click the download section.
    This data set is provided by the Law Center for Better Housing, a free legal aid society helping to stop foreclosures and evictions, and has been ranked as extremely reputable by Charity Navigator.
2. Chicago Health Atlas: https://chicagohealthatlas.org/indicators/EVC.
    The Chicago Health Atlas website hosted by the City of Chicago, UIC Public Health, OSA Sprague Memorial Institute, Metopio, Schreiber Philanthropy, and Michael Reese has a variety of data on maps and tables that show evictions throughout the city, these will need to be scraped from the website. These is a well regarded cite supported by official city and civic institutions.
3. 

In addition, graduate student Matthew Horowitz explored the following two datasets:

1. The Milwaukee Foreclosure GitHub repository: https://github.com/jdjohn215/milwaukee-foreclosures. To download just click on each file. 
    This repository is maintained by John D Johnson, a research fellow at Marquette University Law School's Lubar Center, who specializes in housing research[^3]. Sources for where he acquired specific data including the images, tabular data, and JSON files are documented in his README.
2. City of Milwaukee Real Estate Sales Dataset: https://data.milwaukee.gov/dataset/property-sales-data/resource/9047305c-fb7d-43b4-8f5b-9475a5a74ac5?inner_span=True 
    This dataset is mainatined by the City of Milwaukee and shows all homes sold in a given period, their features, and sales price. Years 2010 and 2020 were selected from the available years as the Milwaukee Foreclosure GitHub repository contained census data from 2010 and 2020 years, and thus it was decided to restrict the data to these years to ensure continuity.

Section Three: Dataset Types

To fully capture the research question at hand, a variety of datasets were utilized and analyzed each with varying structures. These included:
    1. Tabular (Structured)
    2. JSON File (Semi-structured)
    4. HTML/Web-Scrapped (Semi-structured to Unstructured)

Tabular:
The tabular data for this project comes from:
    1. The Law Center for Better Housing. This dataset consists of the following:
    -Eviction data: 4 CSVs, with each row per year for each corresponding year, tract, community area and ward, with the largest files containing over 8000 obs.
    -Census data: 7 CSVs, with census data at each geographic unity--city, community area, ward, tract--for Chicago.

    2. The Milwaukee Foreclosure GitHub repository. This repository contains five CSV files on Milwaukee foreclosures at each census level plus a geocoded foreclosure list with over 36,000 observations.

    3. City of Milwaukee provided dataset. The two datasets used are for years 2010 and 2020 covering the two periods that best match the data from the Milwaukee foreclosure dataset. This dataset is comprised of 21 columns of different features of a home, plus geographic info and tax id (which will allow for a join on the GitHub provided data), with 1922 records for 2010 and 6355 records for 2020.

JSON:
<ADD JSON INFO HERE>


Web Scrapped:

<ADD DATA ACQUIRED THROUGH WEB SCRAPPING HERE. RANA I BELIEVE YOU SAID YOU ADDED WEBSCRAPPED DATA>

Note: While all attempts were made to aquire data outside of tabular CSV format, the group began to realize that in the domain of foreclosures, evictions, and legal data, most datasets are tabular. This is most likely an aspect of the domain itself, and what researchers in the field demand. The group notes that when possible, JSON and Web Scrapped data were examined to add richness to datasources studied. 

Section Four: The 5 V's

1. Volume:


2. Velocity:
Our research uses datasets from several sources, whose data are collected and are updated at different periods. As such, the following must be accounted for:
    1. The LCBH runs one of the most comprehensive eviction datasets, with over 8,000 records and 36 columns. But the data is not updated in frequently, or on a recurring schedule. The legal center updates in infrequent time periods, especially since COVID. Prior to COVID, the LCBH updated the dataset approximately every quarter.
    While this is not ideal, the quality of LCBH data--given they are one of the largest legal groups dedicated to foreclosures and evictions--means that this is data that cannot be ignored. Also, since the data was updated quite frequently prior to COVID, the team will focus on pre-covid datasets.
    2. Chicago Health Atlas, contains eviction data and its relationship to health indicators. Much of its evication data comes in yearly from the Cook County Sheriff's Office with supplemental informaton coming in monthly--or when available--from the Eviction Lab at Princeton University. The data acquired from the Chicago Health Atlas is some of the most up to date.
    3. <RANA, NICK, AND RAMON, ADD ANY ADDITIONAL INFO AND INFO ON THE FINAL DATA SOURCES HERE>

    Graduate Student Matthew Horowitz

    1. Milwaukee Foreclosure GitHub repository. The dataset acquired from this respository was last updated in 2024. While the data isn't the newest, it was last updated almost two years ago, it does represent one of the most comprehensive datasets on foreclosures in a midwestern city, with strong documentation. During his research process, researcher John D Johnson frequently updated datasets--as evidenced by his GitHub repository--, and thus any concerns about the "newness" of data had to be weighed against the strength of this dataset. Given that the data is just under two years of age, and given the strength of the dataset and the data it captured, it was decided that it was best to included it.

    2. City of Milwaukee Home Sales Dataset. This dataset is updated frequently, with a final year end codification--the last fully completed dataset is for 2025--. For this research, Matthew selected data from years 2010 and 2020. While they are not the newest, the Milwaukee Foreclosures GitHub repository dataset included specific data from census years 2010 and 2020. Because the newest finalized dataset, 2025, was conducted after the 2020 census, careful consideration of what years to include were undertaken by both the group and by Matthew himself. In order to ensure consistency with the Milwaukee Foreclosure GitHub project, years 2010 and 2020 were selected both to match the census data and also to potentially see the effects of the 2008 recession itself. While this does mean that the data provided by the Milwaukee Home Sales Data is slightly out of date, that was an unfortuate but necessary tradeoff to ensure that the best data integration and cross-examination could be made.   

Overall Comments on Velocity:

The data is updated at different frequencies. This means some information may be more recent than others. This can make it difficult to compare datasets for the same year or identify immediate changes. To address these limitations, the group considered the publication dates and time periods of the datasets when analyzing them. Data was selected that was both the most recent, but also that could be aligned with as much of the other data, by year, as possible. We will identify gaps between lastest data. Finally, our data includes recent data and some historical data, which added richness to the research.
The datasets selected also include a mix of static and real time data. Groups like LCBH, the City of Chicago, Cook County, and the Health Atlas update regularly. Much of the research provided herein can be replicated with newer data added. Ideally, this research would include up to date live data. Unfortunately, after scouring high quality datasets related to both foreclosures and evictions, it became obvious that the best quality data comes from static datasets, that if updated, are done on a delay.

3. Variety
In terms of variety, the datasets selected come in both different formats and contain a wide range of data.
    1. LCBH
    2. Chicago Health Atlas
    3. <INSERT FINAL DATA INFO HERE>

Graduate Student Matthew Horowitz:

    1. Milwaukee Foreclosure GitHub Dataset:
    This dataset was of CSV structure
    2. City of Milwaukee Home Sales Dataset:
    This datset was of CSV structure  


For variety, there are different types, formats, and structures of data. Our project combines education, government, and legal sources to identify eviction patterns, neighborhood demographics, housing conditions, and more.
    1. LCBH and Milwaukee: These datasets primarily contain structured tabular data. These records are generally organized in CSV         or spreadsheet formulas making them suitable for statistical analysis and data visualization.
    2. Health Atlas: These are structured demographic and socioeconomic information like population estimates and household               characteristics. This allows us to compare eviction activity with characteristics of different communities.
    

Our data variety allows us to combine structured, semi-structured, and unstructured information to develop a better understanding of eviction patterns. We can also explore data through textual characteristics and visual through the images.

4. Veracity:
Our data comes from reliable academic, government, and legal institutions. These datasets were created by official authories who have been given the mandate to create and retain official documents, and thus these datasets can be seen to be of the highest caliber. Short of collecting data in the fields by ourselves, data collected by official governmental organizations and legal groups who rely on data they create for legal filings is of the highest quality. For this reason, these data sets were selected by the group for research. 

That is not to say that the data is perfect. Null values, extreme outliers, and errors including coding errors exist. In the next section, the group will discuss how these errors were handled, to the best of our ability, noting the limited domain knowledge members of the team possess.

Graduate Student Matthew Horowitz:

The two datasets from Milwaukee Foreclosure GitHub repository and City of Milwaukee Homesales were specifically selected because they come from reputable sources. The first comes from academic research put forth by Marquette University a leading academic institution, while the second comes from official filings then put out by the City of Milwaukee, an official government source. These two sources were selected due to their trustworthiness and expertise in the field.

5. Value
    Our data is valuable because it shows where evictions happen, which demographics they affect, and what might help prevent them. Evictions in general can also cause immense financial strain on households that can become homeless or jobless due to the loss of an address for themselves and their families.

    This data is also valuable because different legal groups throughout Chicago can also use these datasets to help them decide which neighborhoods to focus on first, such as where to offer free legal help, rental assistance, or tenant education. The LCBH data also breaks down data by ward, which allows for local members of the City Council of Chicago to visually see eviction rates in the areas they represent and push towards the local assembly for valid solutions that can help the people within areas that statistically need more support.

    The data provides strong insight into clusters of neighborhoods with high eviction rates, such as the South Shore, which had the most filings and the highest rate in 2019. The addition of the HUD voucher data also lets us test whether areas with many housing-voucher households have different eviction rates compared to areas with fewer housing-voucher households. We can also see trends over years of data to see if eviction filings changed the fastest throughout a period of time. 

    The data is also valuable in the aspects of different formats of data visualization. For example, the MIT Places365 dataset contains about 1.8 million labeled images across 365 types of scenes. Adding different styles of datasets such as court filings, census data, voucher counts, and images gives a broader representation, as it allows us to see all of the sources against each other in a clearer format. This also makes our data more accurate, as we are not biasing our data into one specific dataset that may trend towards one specific opinion. 


Section Five: Data Cleaning and Preparation


Graduate Student Matthew Horowitz' section:

Section Six: Methodology

Graduate Student Matthew Horowitz' section:

Section Seven: Databricks Environment and Distributed Computing Libraries

Section Eigth: Evaluation of Models

Graduate Student Matthew Horowitz' section:

Section Nine: Conclusion

The models



Errors, Outdated Info, & Biases
    Bias: Court records only capture formal filings and don't include informal evictions like lockouts or tenants leaving early. Data from 2020–2022 is also  skewed by COVID-19 and the Milwaukee dataset ends in 2022.
    Measurement & Errors: Health Atlas rates rely on Census ACS estimates that have margins of error, Places365 has web-scraping geographic biases, and handwritten court forms can have errors.






