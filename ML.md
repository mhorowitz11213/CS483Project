Matthew Horowitz Rana Aslam Ramon Vazquez Nick Laird

ML Report--Team One: Midwest Evictions

Section One: Research Topic and Questions

Foreclosures remain a major issue for the American housing market. The loss of home introduces housing instability, potential homelessness, loss of credit worthiness, and financial hardship. As a result, all attempts must be made to understand what causes foreclosures, so that policy makers can work to diminish the potential for foreclosures, bringing greater housing and financial stability to the American populace.

This report aims to uncover the apex attributes that can best predict a foreclosure. 

In particular, this report is namely interested in answering the following Questions:

1. What causes a foreclosure? What are the key features or aspects of the housing market that best predict if a foreclosure will occur?

2. What are the eviction rates in Chicago or midwest?


In addition to the above research question, graduate student Matthew Horowitz built onto the research by looking at the following two questions:

1. What features best determine which home sales price? Given that those in financial hardship can always sell a home, if they can get a sufficient price and stave off a short sale, they can avoid a foreclosure and financial ruin.

2. Can the features that best explain the variation in housing price also help to better understand what causes a foreclosure?

The goal in answering these questions is to a) understand the anticendents that lead to a foreclosure and b) potentially proffer solutions to mitigate foreclosures.

Section Two: Datasets

To answer these questions, the following datasets were examined:

1. The Law Center for Better Housing Chicago Eviction Data: http://eviction.lcbh.org. To access the data simply click the download section.
    This data set is provided by the Law Center for Better Housing, a free legal aid society helping to stop foreclosures and evictions, and has been ranked as extremely reputable by Charity Navigator.
2. Chicago Health Atlas: https://chicagohealthatlas.org/indicators/EVC.
    The Chicago Health Atlas website hosted by the City of Chicago, UIC Public Health, OSA Sprague Memorial Institute, Metopio, Schreiber Philanthropy, and Michael Reese has a variety of data on maps and tables that show evictions throughout the city, these will need to be scraped from the website. These is a well regarded cite supported by official city and civic institutions.
3. Princeton Eviction Lab: https://data-downloads.evictionlab.org
    This dataset contains longitudinal census-tract eviction records from 2000 through 2018 standardized to 2020 Census Tract boundaries (geoid), including eviction filing counts, court-ordered eviction judgments, eviction and filing rates per 100 renter-occupied households, and matched socioeconomic and demographic indicators such as poverty rate, median household income, median gross rent, rent burden, renter-occupied household counts, and racial/ethnic composition. Filtered to Cook County (17031, ~25,042 tract-year rows across ~1,318 census tracts) and Chicago (~15,276 tract-year rows across 804 census tracts)
4. Cook County Foreclosures (2012): https://datacatalog.cookcountyil.gov/Property-Taxation/Cook-County-Recorder-of-Deeds-Foreclosures-2012-Ja/9br9-dhca/about_data. This dataset contains 45,400 foreclosure related records from January 1 through November 29, 2012, including property identification numbers (PINs), document types, recorded dates, execution dates, consideration amounts, and property location information. Provided through the Cook County open data catalog, it offers an official source of foreclosure filing records that can be used to examine geographic and temporal patterns in foreclosure activity and explore relationships between property characteristics, housing instability, and financial hardship. 

In addition, graduate student Matthew Horowitz explored the following two datasets:

1. The Milwaukee Foreclosure GitHub repository: https://github.com/jdjohn215/milwaukee-foreclosures. To download just click on each file. 
    This repository is maintained by John D Johnson, a research fellow at Marquette University Law School's Lubar Center, who specializes in housing research[^3]. Sources for where he acquired specific data including the images, tabular data, and JSON files are documented in his README.
2. City of Milwaukee Real Estate Sales Dataset: https://data.milwaukee.gov/dataset/property-sales-data/resource/9047305c-fb7d-43b4-8f5b-9475a5a74ac5?inner_span=True 
    This dataset is mainatined by the City of Milwaukee and shows all homes sold in a given period, their features, and sales price. Years 2010 and 2020 were selected from the available years as the Milwaukee Foreclosure GitHub repository contained census data from 2010 and 2020 years, and thus it was decided to restrict the data to these years to ensure continuity.

Section Three: Dataset Types

To fully capture the research question at hand, a variety of datasets were utilized and analyzed each with varying structures. These included:
    1. Tabular (Structured)
    2. JSON File (Semi-structured)

Tabular:
The tabular data for this project comes from:
    1. The Law Center for Better Housing. This dataset consists of the following:
    -Eviction data: 4 CSVs, with each row per year for each corresponding year, tract, community area and ward, with the largest files containing over 8000 obs.
    -Census data: 7 CSVs, with census data at each geographic unity--city, community area, ward, tract--for Chicago.

    2. The Milwaukee Foreclosure GitHub repository. This repository contains five CSV files on Milwaukee foreclosures at each census level plus a geocoded foreclosure list with over 36,000 observations.

    3. City of Milwaukee provided dataset. The two datasets used are for years 2010 and 2020 covering the two periods that best match the data from the Milwaukee foreclosure dataset. This dataset is comprised of 21 columns of different features of a home, plus geographic info and tax id (which will allow for a join on the GitHub provided data), with 1922 records for 2010 and 6355 records for 2020.

    4. The Chicago Health Atlas and Princeton Eviction Lab data are both CSV's. They where combined to include date ranging from 2018-2022 that include census tracts and socioeconomic factors, as-well as eviction fillings and judgements.


JSON:
The Cook County Foreclosures (2012) dataset was downloaded in JSON format from the Cook County Open Data Portal and contains 45,400 foreclosure related records covering January 1 through November 29, 2012. The JSON data was loaded and processed using PySpark in Databricks, where fields were cleaned, standardized, and transformed for exploratory data analysis.

Webscrape:
Initial attempts at webscrapping were made for the Chicago Health Atlas and Princeton Eviction Lab. However, these datasets are now support by CSV files, and thus CSV files were downloaded and included in Tabular Data.'

Geocoded Data:
The Marquette University Milwaukee Foreclosure GitHub repository Dataset included Geocoded data that was plotted on an interactive map, see Section Five.


Note: While all attempts were made to aquire data outside of tabular CSV format, the group began to realize that in the domain of foreclosures, evictions, and legal data, most datasets are tabular. This is most likely an aspect of the domain itself, and what researchers in the field demand. The group notes that when possible, JSON and Web Scrapped data were examined to add richness to datasources studied. 

Section Four: The 5 V's

1. Volume:
In order to best understand foreclosures, data sources need to be large enough and contain enough observations to gain a true fully developed understanding of foreclosures and their causes. As such the group employed the following dataset-sizes (descriptions of the columns and contents can be found in the volume section):


Ramon Vazquez Dataset:
For this research Ramon used the following three datasets: Princeton Eviction Lab, Chicago Health Atlas, and Law Center for Better Housing.

cook_county_evictions_combined_2000_2018.csv (Merged panel combining Princeton Eviction Lab (2000–2018) and Chicago Health Atlas)
19786 rows
4.249MB, 4,249kb

eviction_data_tract.csv (Tract-level eviction file from the Law Center for Better Housing (LCBH))
8041 rows
294kb

census_data_tract.csv (paired with LCBH as well)
1609 rows
141kb

Nicholas Laird Dataset:
For this research, I used the Cook County Foreclosures 2012 dataset.

cook_county_foreclosures_2012.json
45,400 rows
13.8 MB


Graduate Student Matthew Horowitz' Dataset:
For this research Matthew Horowitz used the following two datasets:
    1. Milwaukee Foreclosure GitHub Repository Files--
    ForeclosuresGeocoded(1).csv--36901 observations, size: 8255KB
    ForeclosuresGeocoded(2).csv--450 observations, size: 16 KB
    ForeclosuresGeocoded(3).csv--5634 observations, size: 209 KB
    ForeclosuresGeocoded(4).csv--5223 observations, size: 213 KB
    ForeclosuresGeocoded(5).csv--5223 observations, size: 212 KB
    2. City of Milwaukee Homesales Files-- (these require renaming)
    milwaukee_2010.csv--1922 observations, size: 221 KB
    milwaukee_2020.csv--6355 observations, size: 872 KB
For this section the  Milwaukee Foreclosure datasets and the city of Milwaukee homesales datasets are intended to be combined, creating two datasets of 36901 and 8277 observations respectively (see Section 5).


2. Velocity:
The research uses datasets from several sources, whose data are collected and are updated at different periods. As such, the following must be accounted for:
    1. The LCBH runs one of the most comprehensive eviction datasets, with over 8,000 records and 36 columns. But the data is not updated in frequently, or on a recurring schedule. The legal center updates in infrequent time periods, especially since COVID. Prior to COVID, the LCBH updated the dataset approximately every quarter.
    While this is not ideal, the quality of LCBH data--given they are one of the largest legal groups dedicated to foreclosures and evictions--means that this is data that cannot be ignored. Also, since the data was updated quite frequently prior to COVID, the team will focus on pre-covid datasets.
    2. Chicago Health Atlas, contains eviction data and its relationship to health indicators. Much of its evication data comes in yearly from the Cook County Sheriff's Office with supplemental informaton coming in monthly--or when available--from the Eviction Lab at Princeton University. The data acquired from the Chicago Health Atlas is some of the most up to date.
    3. Cook County Evictions, updated on a rolling basis.

    Graduate Student Matthew Horowitz

    1. Milwaukee Foreclosure GitHub repository. The dataset acquired from this respository was last updated in 2024. While the data isn't the newest, it was last updated almost two years ago, it does represent one of the most comprehensive datasets on foreclosures in a midwestern city, with strong documentation. During his research process, researcher John D Johnson frequently updated datasets--as evidenced by his GitHub repository--, and thus any concerns about the "newness" of data had to be weighed against the strength of this dataset. Given that the data is just under two years of age, and given the strength of the dataset and the data it captured, it was decided that it was best to included it.

    2. City of Milwaukee Home Sales Dataset. This dataset is updated frequently, with a final year end codification--the last fully completed dataset is for 2025--. For this research, Matthew selected data from years 2010 and 2020. While they are not the newest, the Milwaukee Foreclosures GitHub repository dataset included specific data from census years 2010 and 2020. Because the newest finalized dataset, 2025, was conducted after the 2020 census, careful consideration of what years to include were undertaken by both the group and by Matthew himself. In order to ensure consistency with the Milwaukee Foreclosure GitHub project, years 2010 and 2020 were selected both to match the census data and also to potentially see the effects of the 2008 recession itself. While this does mean that the data provided by the Milwaukee Home Sales Data is slightly out of date, that was an unfortuate but necessary tradeoff to ensure that the best data integration and cross-examination could be made.   

Overall Comments on Velocity:

The data is updated at different frequencies. This means some information may be more recent than others. This can make it difficult to compare datasets for the same year or identify immediate changes. To address these limitations, the group considered the publication dates and time periods of the datasets when analyzing them. Data was selected that was both the most recent, but also that could be aligned with as much of the other data, by year, as possible. We will identify gaps between lastest data. Finally, our data includes recent data and some historical data, which added richness to the research.
The datasets selected also include a mix of static and real time data. Groups like LCBH, the City of Chicago, Cook County, and the Health Atlas update regularly. Much of the research provided herein can be replicated with newer data added. Ideally, this research would include up to date live data. Unfortunately, after scouring high quality datasets related to both foreclosures and evictions, it became obvious that the best quality data comes from static datasets, that if updated, are done on a delay.

3. Variety
In terms of variety, the datasets selected come in both different formats and contain a wide range of data.
    1. LCBH
    2. Chicago Health Atlas and Princeton EvictionLab
        The Chicago Health Atlast dataset covers 806 tracts and includes socioeconomic and housing disparities. These include Median  Household Income, Poverty Rate, Housing Cost Burden, Social Vulnerability Index, judgements, avg judgement rate, filings, and avg filing rate. Merging that snapshot with Princeton Eviction Lab's 2000–2018 historical panel expands the dataset from a single year into a 19-year sereies standardized to 2020 tract boundaries, adding year-by-year eviction filings, judgment counts, filing and eviction rates, and matched historical Census including renter-occupied household counts, rent burden, median gross rent, property values, and racial/ethnic demographics. 

    Combined Dataset:

   cook_county_evictions_combined_2000_2018.csv 


    -geoid: 11-digit zero-padded 2020 Census Tract FIPS code 
    -year: observation year (2000–2018)
    -name: census tract name/number
    -parent-location: county and state name (Cook County, Illinois)
    -population: total tract population for the given year
    -poverty-rate: percentage of population living below the poverty line (%)
    -renter-occupied-households: total count of renter-occupied housing units
    -pct-renter-occupied: percentage of occupied housing units that are renter-occupied (%)
    -median-gross-rent: median monthly gross rent ($)
    -median-household-income: median household income for the given year ($)
    -median-property-value: median residential property value ($)
    -rent-burden: median percentage of household income spent on rent (%)
    -pct-white: percentage of White residents (%)
    -pct-af-am: percentage of Black or African American residents (%)
    -pct-hispanic: percentage of Hispanic or Latino residents (%)
    -pct-am-ind: percentage of American Indian and Alaska Native residents (%)
    -pct-asian: percentage of Asian residents (%)
    -pct-nh-pi: percentage of Native Hawaiian and Pacific Islander residents (%)
    -pct-multiple: percentage of residents identifying with two or more races (%)
    -pct-other: percentage of residents identifying with another race (%)
    -eviction-filings: total count of eviction court filings in the tract-year
    -evictions: total count of court-ordered eviction judgments in the tract-year
    -eviction-rate: eviction judgments per 100 renter-occupied households (%)
    -eviction-filing-rate: eviction filings per 100 renter-occupied households (%)
    -low-flag: binary indicator flagging tracts with low/underestimated court coverage
    -imputed: binary indicator flagging whether eviction counts were imputed
    -subbed: binary indicator flagging substituted state/county estimates
    -cha_tract_name: census tract label from Chicago Health Atlas (e.g., Tract 101)
    -cha_EVC_2018: total count of evictions in 2018
    -cha_EVF_2018: eviction filing rate per 100 renter-occupied households in 2018 (%)
    -cha_UMP_2020-2024: unemployment rate, 2020–2024 (%)
    -cha_INC_2020-2024: median household income, 2020–2024 ($)
    -cha_POV_2020-2024: poverty rate, 2020–2024 (% of residents)
    -cha_POP_2020-2024: total resident population, 2020–2024
    -cha_HBU_2020-2024: housing cost burden, 2020–2024 (% of occupied housing units)
    -cha_HUO_2020-2024: owner-occupied housing units, 2020–2024 (% of occupied housing units)
    -cha_VAC_2020-2024: vacant housing units, 2020–2024 (% of housing units)
    -cha_HDX_2020-2024: Hardship Index composite score, 2020–2024 (0–100)
    -cha_SVI_2022: Social Vulnerability Index percentile, 2022 (0–100)
    -cha_FOR_2020-2024: foreign-born residents, 2020–2024 (% of residents)
    -cha_MCD_2020-2024: Medicaid coverage, 2020–2024 (% of residents)
   
    3. Cook County Foreclosures
   This dataset adds variety by providing property-level foreclosure-related records, including property identification numbers (PINs), document numbers, document types, recorded dates, execution dates, consideration amounts, and geographic location information. Unlike the socioeconomic, eviction, and home sales datasets, it provides information about actual foreclosure-related legal filings. This allows us to examine foreclosure activity over time and across geographic areas while comparing it with housing instability and community-level characteristics.

Graduate Student Matthew Horowitz:

    1. Milwaukee Foreclosure GitHub Dataset:
    This dataset was of CSV structure. It contains the following columns:
        File1: ForeclosuresGeocoded (1).csv
            -taxkey: unique key
            -home_type: single family, condo, etc
            -legal_doc: id for legal document
            -foreclose_date: date of foreclosure
            -forclose_year: year of foreclosure
            -deed_type: sheriffs deed, city, etc.
            -grantee_name: name of bank or institution indebted
            -x: crs geocoordinates
            -y: crs geocoordinates
            -address: address
            -year: year
            -neighborhood: neighborhood of Milwaukee
            -tract_2010: census tract for 2010
            -tract_2020: census tract for 2020
            -aldermanic_2022: aldermanic district in 2022
        File2: ForeclosuresGeocoded (2).csv
            -start_year: year of record
            -aldermanic_2022: aldermanic district 2022
            -foreclosures: foreclosures per aldermanic district
            -foreclosures_per_1k: foreclosures per aldermanic district per 1k population
        File3: ForeclosuresGeocoded (3).csv
            -start_year: year of record
            -neighborhood: neighborhood of Milwaukee
            -privately_owned_parcels: number of privately owned parcels in neighborhood
            -foreclosures: number of foreclosures per neighborhood
            -foreclosures_per_1k: number of foreclosures per neighborhood per 1k
        File4: ForeclosuresGeocoded (4).csv
            -start_year: year of record
            -tract_2010: 2010 census tract code
            -privately_owned_parcels: number of privately owned parcels in census tract
            -foreclosures: number of foreclosures in census tract
            -foreclosures_per_1k: number of foreclosures in census tract per 1K
        File5: ForeclosuresGeocoded (5).csv
            -start_year: year of record
            -tract_2020: 2020 census tract code
            -privately_owned_parcels: number of privately owned parcels in census tract
            -foreclosures: number of foreclosures in census tract
            -foreclosures_per_1k: number of foreclosures in census tract per 1K

    2. City of Milwaukee Home Sales Dataset:
    This datset was of CSV structure. It contains the following columns:
        (note from the Milwaukee repository, the csv's are for year 2010 and 2020, you may be required to rename. For this report they were renamed milwaukee_2010.csv and milwaukee_2020.csv)
        File1: milwaukee_2010.csv
            -_id: identification number (1-1922)
            -prop_type: type of property (ie residential)
            -taxkey: taxpayer id number unique key
            -address: address of property
            -condoproject: name of condo development if named
            -district: district of Milwaukee
            -nbhd: neighborhood code
            -style: style of home (ie Cape Cod)
            -extwall: material of external wall
            -stories: number of stories of unit
            -year_built: year built
            -nr_of_rms: number of rooms
            -fin_sqft: finished square feet
            -units: number of units in dwelling
            -bdrms: number of bedrooms
            -fbath: number of full baths
            -hbath: number of half baths
            -lotsize: size of lot
            -sale_date: date of sale
            -sale_price: price home sold for
        File2: milwaukee_2020.csv
            -_id: identification number (1-6355)
            -propertyid: property id code
            -proptype: type of property (ie residential)
            -taxkey: taxpayer id number unique key
            -address: address of property
            -condoproject: name of condo development if named
            -district: district of Milwaukee
            -nbhd: neighborhood code
            -style: style of home (ie Cape Cod)
            -extwall: material of external wall
            -stories: number of stories of unit
            -year_built: year built
            -rooms: number of rooms
            -finishedsqft: finished square feet
            -units: number of units in dwelling
            -bdrms: number of bedrooms
            -fbath: number of full baths
            -hbath: number of half baths
            -lotsize: size of lot
            -saled_date: date of sale
            -sale_price: price home sold for
    The data used in this research contains a varied number of columns that capture all import aspects about a home in foreclosure, and homes sold. These datasets were selected for this very reason. Key to all good datasets is the variety of data attributes and data structures. Both data sets contained all of the important features necessary for determining factors that have an effect on sale price, with the intertion of connecting these features towards determining the likelihood of a foreclosure.

    
Data Structure Variety:

The data variety used in this report allowed for research of the greatest breadth. Combining structured, semi-structured, and unstructured information, as was done, allowed for the development of a better understanding of eviction patterns. For this reason the above mentioned data sources were selected.

4. Veracity:
Our data comes from reliable academic, government, and legal institutions. These datasets were created by official authories who have been given the mandate to create and retain official documents, and thus these datasets can be seen to be of the highest caliber. Short of collecting data in the fields by ourselves, data collected by official governmental organizations and legal groups who rely on data they create for legal filings is of the highest quality. For this reason, these data sets were selected by the group for research. 

That is not to say that the data is perfect. Null values, extreme outliers, and errors including coding errors exist. In the next section, the group will discuss how these errors were handled, to the best of our ability, noting the limited domain knowledge members of the team possess.

Nicholas Laird:

The Cook County Foreclosure dataset provides official records of foreclosure-related legal filings, offering a reliable source for examining foreclosure activity.

Graduate Student Matthew Horowitz:

The two datasets from Milwaukee Foreclosure GitHub repository and City of Milwaukee Homesales were specifically selected because they come from reputable sources. The first comes from academic research put forth by Marquette University a leading academic institution, while the second comes from official filings then put out by the City of Milwaukee, an official government source. These two sources were selected due to their trustworthiness and expertise in the field.

5. Value
The data is valuable because it shows where evictions happen, which demographics they affect, and what might help prevent them. It includes a rich set of features, as discussed earlier that the group feels truely capture the most important determinants of what causes a foreclosure.

This data is not only valuable to this project but to many other research goals as well. Legal groups can use this data to see where foreclosures are happening allowing said them decide which neighborhoods to focus on first, such as where to offer free legal help, rental assistance, or tenant education. The LCBH data also breaks down data by ward, which allows for local members of the City Council of Chicago to visually see eviction rates in the areas they represent and push towards the local assembly for valid solutions that can help the people within areas that statistically need more support.

Graduate Student Matthew Horowitz:
In addition to the value of data discussed by the group as a whole, the Milwaukee data sets also add deep richness to understanding homesales and foreclosures in Milwaukee, another midwestern city. Realtors and policy makers may want to know where homes are selling, and for how much. Realtors can use this either to sell homes and make money, or use this to help the city figure out which neighborhoods or homes may soon experience foreclosures. Policy makers may find homesales information helpful, not only to stave off foreclosures, but home sales and values also contribute to future tax base, knowledge that policy makers might find useful outside the boundaries of this research.


Section Five: Data Cleaning, Descriptive Statistics, and Preparation

Rana:
1. Inside the cs483eviction catalog, the raw schema and health_atlas volume were configured to store raw CSV extraction, with final merged  tables written out to the default schema
2. Chicago Health Atlas dataset was initially explored at the Community Area level (77 rows), but was expanded to the Census Tract level (806 tracts, 16 columns) to provide more data for the model. Row 0 which contained text indicator descriptions was removed, and all 13 eviction and socioeconomic columns were cast from strings to numeric types.
Columns were prefixed with cha_ to prevent naming collisions during joins and mapped to full descriptive labels for clarity. Two DuPage County O'Hare Airport tracts with zero population were excluded when aligning to Cook County.
Princeton Eviction Lab: 
Because Chicago Health Atlas only contained 2018 eviction data, Princeton Eviction Lab’s nationwide 2000–2018 census tract dataset was ingested in chunks and filtered prefix 17031 to isolate Cook County ~1,318 tracts; ~25,000 tract-year rows and Chicago ~804 tracts; ~15,200 tract-year rows.
3. Descriptive statistics showed socioeconomic and housing disparity across Chicago census tracts. 2018 eviction counts ranged from 0 to 94 with a median of 4, eviction filing rates ranged from 0.09% to 16.67% with a median 2.09%, median household income ranged from $13,948 to $256,674 with median $75,671, poverty rates ranged from 0% to 74.51% with median 14.95%, and housing cost burden ranged from 10.40% to 76.03% with median 37.41%.
4. Several charts where also generated
Annual Time-Series Line Charts showed
Plotting yearly eviction filings and judgment counts across Cook County revealed two patters.
A sharp, sudden upward jump in eviction judgment counts starting in 2006 and Eviction filings and judgment rates climbed to their highest levels between 2008 and 2010 during the housing and financial crisis before gradually trending downward through 2015–2018.
Distribution Histograms & Box Plots confirmed heavy positive skewness and long upper tails across census tracts
Chicago vs. Suburban Cook County Rate Intensity Charts showed several south and west suburban Cook County tracts experienced equal or higher eviction filing rates per 100 renter-occupied households.
Feature Correlation Heatmap showed a pairwise correlation matrix across the mapped Chicago Health Atlas variables

Figures:
![Eviction Data Plots](images/DAG/Eviction_data_plots.png)

Ramon:
We firstly started with the LCBH tract-level eviction file and the tract-level census file. We made every tract ID 11 digits so the files would join without breaking and removed duplicate names as well. We then matched years 2010–2012 to the 2006–201 0 ACS and 2013–2019 to the 2014–2018 ACS. After this, we filled the missing rental counts with a median between each count and filled the missing piece of data with the median in between. We then calculated the eviction rate as the filings per 100 rental units and saved everything. 

As a result, our filings fell 25%, from 24,390 in 2010 to 18,220 in 2019. The citywide rate also fell from 4.08 to 2.88 filings per 100 rental units. The 15 community areas with the highest rates were all on the South and West Sides, and we used Spearman correlations to look at all of the columns alongside the filing rate. The rate rises with the share of Black residents (+0.72) and the poverty rate (+0.63), and falls with the share of White residents (−0.81) and median rent (−0.53). We also took out any sections such as court orders where they are only known after the filing happens, as it could have changed our final data. 

As for the Cook County foreclosures, we firstly made the columns similar to one another and made all the dates into years. We also took out any impossible dates that were made by errors, such as some dates being before 1900. We also took our features we didn’t need, such as the latitude and longitude, out of the location and took out any records with a missing location. 

We split the original location field into latitude and longitude so we could place each foreclosure in its neighborhood area. We also fixed any duplicate pieces of data as well. For descriptive statistics, we looked at filings by month, by document type and by the day of the week. We also used IQR to find outliers for the sale amount, saving everything as cook_foreclosures_2012.

To combine our datasets together, we matched each foreclosure that had a location to its 2010 census tract and counted foreclosures per tract. We then joined these counts, the LCBH data, and the Eviction Lab and Health Atlas panel on tract ID and year into one table. Lastly, we checked for duplicates and proper formatting before saving. We put all of our raw files in the cs483eviction.raw volumes, and we also saved the cleaned tables back to the catalog.



Nicholas Laird:
1. Data Acquisition and Databricks Configuration: The Cook County Foreclosures dataset was downloaded from the Cook County Open Data Portal in JSON format and loaded into Databricks using Apache Spark (PySpark). The original dataset contained 45,400 records and 7 columns, covering January 1 through November 29, 2012. The data was processed within the cs483eviction catalog, using the raw schema and cook_county_foreclosures volume to organize the source data and EDA outputs. The cleaned dataset was saved in the default schema for subsequent analysis.
2. Data Cleaning and Feature Engineering: Data cleaning and transformation were performed using PySpark. Original column names were standardized, recorded and execution dates were converted into timestamp formats, and property identification numbers (PINs) were normalized by removing hyphens and standardizing their length. Additional features were created, including recorded year, recorded month, month start, latitude, longitude, and indicators for missing values. Geographic coordinates were extracted from the original property location field to support spatial analysis. Consideration amounts were converted into numeric values, with blank or malformed entries treated as NULL. The cleaned DataFrame contained 16 columns. Data quality checks identified 1,678 missing or invalid execution dates, 7,827 missing property locations, and 45,275 missing consideration amounts. No exact duplicate records were identified, and no records were intentionally removed during cleaning.
3. Descriptive Statistics and Data Quality Analysis: Exploratory data analysis was conducted to examine foreclosure filing patterns, document types, geographic coverage, and data quality. Of the 45,400 records, 37,513 (82.63%) contained usable geographic coordinates. Document type analysis showed that 44,093 records (97.12%) were standard Lis Pendens Foreclosure filings, while 1,219 (2.69%) were amended filings and 88 (0.19%) were corrected filings. Monthly analysis identified July 2012 as the busiest month, with 5,091 recorded filings. Friday had the highest number of filings by weekday, with 9,775 records. Additional checks identified 6,548 repeated document number occurrences and 1,787 repeated PIN occurrences beyond their first appearances. These were not automatically treated as duplicates because properties may have multiple legitimate foreclosure-related filings. Outlier analysis identified eight potential outliers in consideration amounts; however, these values were retained for further investigation rather than automatically removed.
4. Data Visualization and Findings: Four visualizations were generated using Python and Matplotlib to communicate the results of the exploratory analysis. Monthly filing visualizations illustrated changes in foreclosure-related activity throughout the available 2012 period, with July recording the highest number of filings. A geographic distribution visualization displayed the spatial coverage of the 37,513 records with usable coordinates. Missing-value analysis highlighted limitations in the dataset, particularly the fact that approximately 99.72% of consideration amounts were unavailable. Finally, a consideration amount distribution chart examined the 125 records with numeric values, demonstrating the limited availability of financial transaction information. These visualizations helped identify patterns and limitations that should be considered in subsequent modeling and analysis.

![Image1](/images/Nick_Images/consideration_amount_distribution.png)
![Image2](/images/Nick_Images/foreclosure_geographic_distribution.png)
![Image3](/images/Nick_Images/missing_values.png)
![Image4](/images/Nick_Images/monthly_foreclosure_filings.png)


Graduate Student Matthew Horowitz' section:

For the section of the research prepared by Matthew, the following data cleaning and descriptive statistics steps were taken inside the Databricks environment using a serverless environment.
    1. Catalog cs483eviction, schema: raw volumes: milwaukee_foreclosure and milwaukee_non_foreclosure were created 
    2. File: DataMergingMilwaukee.ipynb
        A. Data files ForeclosureGeocoded(1).csv, ForeclosureGeocoded(2).csv, ForeclosureGeocoded(3).csv, ForeclosureGeocoded(4).csv, ForeclosureGeocoded(5).csv were read in from the raw schema and converted to an SQL tables
        B. They were inspected and a count of rows was run in SQL
        C. Next, ForeclosureGeocoded(1).csv, ForeclosureGeocoded(2).csv were merged using a inner join on aldermanic_2022 to create temp1 which was written out to a new schema called cleaned
        D. Next, temp1 was merged with ForeclosureGeocoded(3).csv with an inner join on neighborhood to create temp2 and was written out to cleaned
        E. Next, temp2 was merged with ForeclosureGeocoded(4).csv and merged using an inner join on tract_2010 to create temp3 and written out to cleaned
        F. Finally, temp3 was merged with ForeclosureGeocoded(5).csv with an inner join on tract_2020 and was written out as merged_df to cleaned.
    3. File: DataMergingNewMilwaukee.ipynb
        A. Data files milwaukee_2010.csv and milwaukee_2020.csv were inspected for potential inner joins, but none were found. They will instead be merged on axis=0 (see later in section). They were then written out to the cleaned schema using the names milwaukee_2010 and milwaukee_2020.
    4. File: DescriptiveStats.ipynb
        A. Files merged_df, milwaukee_2010, and milwauke_2020 were read in from schema: cleaned
        B. merged_df-
            a. Since taxkey was the primary key, a count distinct was run to see if there were any duplicates. There were 7216. But a house could fall into foreclosure multiple times, so not all 7126 could be removed. Instead, the data was grouped by taxkey and date. If a taxkey fell in the same date, it could be assumed that there were multiple filings regarding same foreclosure, and thus these duplicates, 216 were removed.
            b. Next, records with missing values were calculated, per column which ranged from 0-4980. Removing all 4980 records (7 percent) of overall data is not ideal, but was done given limited domain knowledge and lack of knowledge on what could ideally be imputed.
            c. Next, data types were inspected. Foreclose_date, was converted to date time, x was converted to float64 and tract_2020 was converted to string to ensure data consistency.
            d. Next, basic descriptive statistics were conducted. These descriptive statistics were run to both better understand the distribution of data and to detect outliers or other issues.
                1. First counts of home_types were generated:
                     home_type  count
                        single family  19972
                        duplex         9431
                        condo          1688
                        triplex+        562
                    And, given this data is categorical a bar chart was created:
                    ![Figure1](/images/Figure1.png)
                    ![Figure1a](/images/Figure1a.png)
                    This distribution showed that triplex+ had few to no observations in proportion to the other three categories, which could affect models (see next section). Thus observations related to this category were removed.
                2. Next, counts for legal documents were run, just to see distribution, but otherwise this is an uniteresting feature.
                3. Next, foreclosure years were inspected. Dates were not inspected because they were too granular. The counts were printed and again because this data was categorical distribution of years were created as a bar chart:
                ![Figure2](/images/Figure2.png)
                Since the City of Milwaukee data came from 2010, during the financial crisis which started in housing in 2005, and due to the heavy tail in data distribution, it was decided to only include from years 2005 on, and other observations were dropped creating a more normal like distribution:
                ![Figure3](/images/Figure3.png)
                4. Next deed types were looked at, with counts by type and bar charts created. This showed that there were 166 types, though most were of type sheriffs deed (which is the deed issued when a court orders a foreclosure). Note: this type of deed, which if one is likely to fall into foreclosure, guarantees a foreclosure as it is a court order, relative to other deeds listed where negotiation is still possible, like 'judgements' (Google Gemini search).
                After printing out, the top 6 were then again inspected via bar chart to see a more detailed view of the data amongst the top 5 frequencies. Since there were too few deed types all others were removed, as they could affect models due to skew and because at this time, no knowledge was known about what to impute these with.
                ![Figure4](/images/Figure4.png)
                ![Figure5](/images/Figure5.png)
                5. Similarly, grantee names were also inspected, and found to be heterogenous. They were plotted, and given categorical, as bar charts and then the top 10 were inspected though no data removed.
                ![Figure6](/images/Figure6.png)
                ![Figure7](/images/Figure7.png)
                6. Next foreclosures were converted from CRS to geoencodings and then plotted in an interactive map using Transformer. The data showed that much of the foreclosures happened further away from the lake. A quick cross check with Zillow showed that homes where foreclosures tended to take place have lower home sales prices, which is what one would expect.
                7. Comparisons were made between status of homeownership before and after foreclosure to see if any time series analysis could be warranted. As the data is categorical bar charts were created.
                ![Figure8](/images/Figure8.png)
                ![Figure9](/images/Figure9.png)
                Before Foreclosure:
                status_before_foreclosure	    count
                owner occupied	                14565
                City of Milwaukee landlord	    4968
                suburbs landlord	            1612
                outside WI landlord	            962
                rest of Wisconsin landlord	    313
                no parcel record	            124
                bank	                        67
                City of Milwaukee	            30

                After Foreclosure:
                status_2022	                 count
                owner occupied	             10493
                City of Milwaukee landlord	 5133
                suburbs landlord	         2691
                outside WI landlord	         2662
                rest of Wisconsin landlord	 747
                no parcel record	         422
                City of Milwaukee	         202
                bank	                     70
                
              8. Next, neighborhood counts were inspected both all neighborhoods and the top 10, showing a heavy skew towards:
              
![Figure10](/images/Figure10.png)
![Figure10a](/images/Figure10a.png)
                neighborhood	       count
                OLD NORTH MILWAUKEE	   932
                SILVER SPRING	       763
                FRANKLIN HEIGHTS	   718
                SHERMAN PARK	       697
                HAMPTON HEIGHTS	       656
                SAINT JOSEPH	       586
                LINCOLN CREEK	       570
                UPTOWN	               477
                AMANI	               455
                ROOSEVELT GROVE	       430

                9. Finally, foreclosures by tract were examined with box plots to see if census tracts experienced a decrease in the median number of foreclosures between 2010 during the global financial crisis and 2020. The data shows that in 2020 the median count of foreclosures by tract was 17, while in 2020 it was 2. This may be useful in time series tests.
![Figure11](/images/Figure11.png)

        c. milwaukee_2010 and milwaukee_2020 datasets
            1. Columns and datatypes were inspected so that the datasets could be merged on axis=0. Propertyid was dropped as it does not in milwaukee_2010 dataset. Number of rooms and finished square feet were renamed to match the milwaukee_2010 dataset.
            2. Year 2010 and 2020 were added to the datasets respectively so that it could be easier to track which set the data came from once merged.
            3. extwall was dropped due to the large number of missing observations and the fact that data values could not be imputed, as its too difficult to guess what type of exterior wall a house has.
            4. Condoproject is a variable that stores the name of a condo. But if there is no condo, then it is null. Because this data could be useful, null values were imputed with "not a condo".
            5. Missing values were again checked, and none were found.
            6. Data types were checked so that types in milwaukee_2010 matched with  the columns in milwaukee_2020 which is necessary for a merge.
            7. The data was then merged and 8243 observations were recorded.
            8. Next duplicate taxkeys were checked in a similar method to merged_df. Duplicates on the same date were dropped leaving 8055 records.
            9. The distribution of year built was plotted as a bar chart. While not necessarily interesting, wanted to see if it followed a fairly normal distribution.
![Figure12](/images/Figure12.png)
            10. Condo vs non-condo was counted and plotted as a bar chart
![Figure14](/images/Figure14.png)
            11. Districts were plotted to see if there were any outliers in districts of home sales. Data showed districts 5 and 11 had more sales then other districts but the data wasn't too skewed.
![Figure15](/images/Figure15.png)
            12. Bedrooms were plotted using a bar chart, which showed few homes with more than 6 bedrooms, and as such these homes were removed.
![Figure16](/images/Figure16.png)
![Figure17](/images/Figure17.png)
            13. The process was repeated with full and half bathrooms, with only 1 and 2 full bathrooms retained due to skew and 0,1,2 half bathrooms retained also due to skew.
![Figure18](/images/Figure18.png)
![Figure19](/images/Figure19.png)
![Figure20](/images/Figure20.png)
![Figure21](/images/Figure21.png)
            14. Similarly, stories were plotted using a bar chart and only 1, 1.5, and 2 stories were retained, due to skew.
![Figure22](/images/Figure22.png)
![Figure23](/images/Figure23.png)
            15. Next sales price was inspected. This is expected to be a target variable for an Ordinary Least Squares Regression (Section 6). A boxplot was created showing an IQR from $0-$500,000, but with a cluster of sales up to $1,000,000. However before removing any sales records above, more data was explored.
![Figure24](/images/Figure24.png)
            13. Box plots were created to show distribution of home price by neighborhood. The data looked fairly heterogenous with a few neighborhoods with distributions of data exceeding other neighborhoods. These neighborhoods were inspected, and via Google search showed to be neighbhorhoods by the water.
![Figure25](/images/Figure25.png)
            14. Using neighborhood code, the highest and lowest IQR, median, and sale prices were examined. This showed that:
            Priciest subselection (by neighborhood):
            -IQR (high)- $591,250 median $1,625,000, and max price $2,200,000
            Lowest subselection (by priced neighborhood):
            -IQR (low)-$0 median $25,500 min price $0
![Figure26](/images/Figure26.png)
            15. Boxplots were created for price by number of bedrooms, full bathrooms, and half bathrooms. All three showed data clustered up to    $1,000,000 range, with some tightly held sales points up to the         $1,500,000 range after which everything else is an outlier. Above        $1,500,000 all observations were removed as outliers.
![Figure27](/images/Figure27.png)
![Figure28](/images/Figure28.png)

        d. The foreclosure dataset was called foreclosures_milwaukee and the sales set was called sales_2010_2020 and both were written out to cleaned.

Section Six: Methodology

Ramon:
We start firstly by making a Chicago dataset where each row is a census tract per year. We then combined the Eviction Lab and Chicago Health Atlas panel (2000–2018), the LCBH eviction data and the geocoded 2012 Cook County foreclosures by tract. We also ran our modeling through Spark with pyspark.ml in Databricks.

We then made the target the eviction filing rate per 100 renter households. Since our rate is skewed to the right, we also made it logarithmic as well. We also took out any tracts with less than 50 households, as it causes our data to be heavily inaccurate.

We then selected features from the Health Atlas indicators. We took out the 2018 eviction measures to avoid target leakage and kept only indicators with at least 50% coverage. We also removed one feature from any pair correlated above 0.8, as two features that are correlated above 0.8 carry almost the same information about each other. 

After this, we then split the data by time, using the earliest years for training, the next years for validation and the most recent years for testing. This allows our group to see if each model can predict the later years instead of just checking the earlier ones. As for our training data, we only used median and standardization fits.

After we cleaned our data, we began training our two baselines for the training mean and each tract's own past average. We compared them together with OLS, Lasso and Ridge regression and scored the best model once on the test set using RMSE and R². We also combined the target into quintiles using points from the training data, and trained Decision Tree and Random Forest classifiers. 

Matthew also added his section to the analysis with the Milwaukee dataset as well. He first made OLS regressions to predict home sale prices and chose between four models using R² and AIC. He then used home type and neighborhood to predict whether a foreclosure would end in a sheriff’s deed, and he balanced the training data with cases without sheriff’s deed outcomes. He lastly tested his model using recall and F1 as well.


Graduate Student Matthew Horowitz' section:

Matthew was in charge of the two data questions regarding factors that affect home sale prices, and in turn if those factors also affect foreclosures, specifically a Sheriffs Deed. Home prices were interesting, since if one can sell a home at a sufficient price, then they can avoid a foreclosure, and thus there may be a connection between factors that affect home prices, and factors that predict a sheriffs deed.

For this research, Matthew conducted two models that were deemed best for understanding the interplays:
a) an OLS regression to predict home prices
b) a logistic regression to predict a sheriffs deed (the log odds).

Given Matt's elementary knowledge of pyspark.ml other models such as random forrests for predicting a sheriffs deed was run in R first, given background knowledge of R, and was unable to get model to converge. Thus the above two models, which are suitable for a) predicting a target value--sales price, or type of deed--and ) seeing individual features' contributions to the variation in target value (greater variation the greater the contribution), are suitable for this research.


Section Seven: Databricks Environment and Distributed Computing Libraries

Each team member used their own free version of Databricks and replicated the:
Catalog--cs483eviction
Schema--raw and cleaned
The same raw data.
However each team member, with the approval of Professor Diazh maintained different schema--cleaned due to the limiations of a free account.

All models were conducted using pyspark.ml libary in Databricks serverless environment to ensure distributed computing of models.

Note, in accordance with Professor Diazh's policies, Google Gemini was used to help with coding.

![Image1](/images/DAG/DAG_Cell13.jpg)
![Image2](/images/DAG/DAG_regression.jpg)
![Image3](/images/DAG/descstats_delta_writes.png)
![Image4](/images/DAG/EDA_Regression.png)
![Image5](/images/DAG/ml_logistic_rebalance_dag.png)


Section Eight: Evaluation of Models
Team Model: Chicago Eviction Filing Rates (Ramon, Rana, Nick)

First, we loaded the tract-year panel into Spark and kept Chicago tracts with at least 50 renter households. This left us with 11,756 tract-years across 789 tracts from 2001 to 2015. The target was log(1 + eviction filing rate). Next, we kept the 11 Chicago Health Atlas indicators with at least 50% coverage. We took out the 2018 eviction measures to avoid leakage, and left the three feature pairs that were correlated above 0.8 because all four of those features were almost fully covered, so none were dropped.

We then organized the data by year so the models were always tested on different years. We then filled in missing values with the median, combined the features in one group and put them all on the same scale. We made sure also to use only the training data to set up these steps, then moved them to the testing data as well.

For regression, we checked every model with RMSE and R^2. First, we built the training mean and the tract’s average per year. Next, we trained OLS, then adjusted the Lasso and Ridge models to keep the regularization value with the lowest value. OLS was the best regression model, with an RMSE of 0.4422 and an R^2 of 0.5607. Lasso (0.5598) and Ridge (0.5480) scored about the same as well. We then checked the OLS test residuals, and we found that they were near 0 with a mean of −0.026 and a standard deviation of 0.442, so the errors were not systematically biased. Finally, we compared the standardized coefficients and saw that the filing rates rose with social vulnerability, Medicaid coverage, vacancy and housing cost burden, but they went down with income and the share of foreign residents.
Below are the model outputs and the features outputs from the Regressions:

model	                          tuned_param	  val_rmse	        val_r2	 test_rmse	test_r2
Baseline (tract past avg)		                  0.3603	        0.6994	 0.3529	    0.7202
OLS	                              regParam=0.0	  0.4375	        0.5568	 0.4422	    0.5607
L1 Lasso	                      regParam=0.001  0.4377	        0.5565	 0.4427	    0.5598
L2 Ridge	                      regParam=0.1	  0.4425	        0.5467	 0.4486	    0.548
Baseline (train mean)		                      0.6576	       -0.0014	 0.6684	   -0.003

feature	            ols_coef lasso_coef	ridge_coef
cha_ump_2020_2024	0.0291	 0.0291	    0.0421
cha_inc_2020_2024	-0.0542	-0.0537	    -0.0594
cha_pov_2020_2024	0.0102	0.0089	    0.025
cha_pop_2020_2024	0.0647	0.0631	    0.0502
cha_hbu_2020_2024	0.0645	0.0636	    0.0579
cha_huo_2020_2024	0.0284	0.0261	    0.0197
cha_vac_2020_2024	0.0734	0.0726	    0.0697
cha_hdx_2020_2024	0.0407	0.042	    0.0543
cha_svi_2022	    0.1369	0.1359	    0.0924
cha_for_2020_2024	-0.1796	-0.1784	   -0.1425
cha_mcd_2020_2024	0.0889	0.0892	   0.0818
year	           -0.0057	-0.0047	   -0.005





For classification, we split the log rate into quintiles by using the split sections from our training data section. Next, we tuned a Decision Tree and a Random Forest at depths of 3, 5 and 8. We scored them with weighted F1, accuracy, precision and recall. The Random Forest had the best validation, so we refit it on 2001–2014 and scored it once on 2015. Lastly, we built a confusion matrix and per-quintile counts. The model was most accurate on the lowest and highest quintiles in our case.

Below are the features outputs from the best performing Random Forest:

Top feature importances for Random Forest:
feature	            importance
cha_for_2020_2024	0.156
cha_inc_2020_2024	0.1328
cha_mcd_2020_2024	0.1318
cha_ump_2020_2024	0.1181
cha_svi_2022	    0.0805
cha_hdx_2020_2024	0.0763
year	            0.0614
cha_vac_2020_2024	0.0547
cha_pop_2020_2024	0.0546
cha_pov_2020_2024	0.0495
cha_huo_2020_2024	0.0452
cha_hbu_2020_2024	0.0391

![MODEL1](/images/ML1.png)
![MODEL2](/images/ML2.png)
![MODEL3](/images/ML3.png)
![MODEL4](/images/ML4.png)
![MODEL5](/images/ML5.png)




Graduate Student Matthew Horowitz' section:

Before the models could be run, (in File: MachineLearning Horowitz.ipynb), some final preprocessing and checks were conducted to ensure robust models.

    1. First, both the foreclosures_milwaukee and sales_2010_2020 datasets were read in from schema cleaned.
    2. Next, the sales_2010_2020 data was prepared for an Ordinary Least Squares regression to predict sales prices.
        A. Next, data types were inspected to make sure there were no issues with the datasets.
        B. Next, based on the descriptive statistics, the following identifiers, but non contributing variables were dropped:
        -_id
        -taxkey
        -address
        -condoproject
        -sale_price
        -year_of_data
        C. Style was cleaned up to remove one odd record
        D. Dummy variables were created to ensure the OLS regression would run, for property type and style.
        E. A correlation matrix was run to ensure that none of the predictor variables were correlated.
![Fig1](/images/Fig1.png)
    Top Correlations (either positive or negative):
    feature_1	      feature_2	              corr
    condo_y_n	      proptype_residential	  -0.9975836367990917
    rooms	          days_from_start	       0.7577214142005168
    finishedsqft	  bdrms	                   0.688253186161462
    stories	          finishedsqft	           0.6586503236006164
    finishedsqft	   units	               0.6199707326046059

        Using the general rule of not having feature set with correlations exceeding .8, either condo_y_n or proptype_residential had to be removed. After looking at skew of counts and Google searching which feature is really more important, condo_y_n was removed.
        F. Column names were cleaned up in accordance with pyspark.ml
        G. A train and test set were created
        H. An OLS regression was run with full features, trimmed features, top 20 univariate, and ridge regression (with L2 regularization). The best was selected based on test set R2 score and train Akaike Information Criterion (AIC), with coding help from Gemini (only previous experience doing this was with Scikit Learn and R both of which use built in packages).

    The output can be found below:
    model	                          n_features	train_aic	test_rmse	test_r2
    Full Features (OLS)	              49	         131108.96	 60338.17	0.5675
    Trimmed Features (OLS)	          47	         131134.24	 60114.71	0.5707
    Top 20 Univariate (OLS)	          20	         131426.9	 61622.16	0.5489
    All Features (Ridge regParam=10)  49	         131109.01	 60312.43	0.5679

    Using the best test R2, and the third lowest train AIC (all number were close), the trimmed features OLS regression was selected, an in effect it showed that the 47 selected features contributed to explaining around 57.07% of all varaition in home prices.

        I. Next, the feature coefficients were examined to see which features contributed the most, and also to see if any of these features could be found in the foreclosure dataset, thus implying a link between sales price predictors and sheriffs deed predictors.

    Features:
    feature	                              coefficient
    intercept                             -992,481.94
    style_unkwn	                           408581.3028316186
    style_condo_bi_tri_level	          -131917.11827915531
    style_condo_ranch	                  -123814.39218595256
    style_multiple_residential_bldgs	  -94101.08843604474
    style_low_rise_1_3_stories	          -93266.16220539159
    style_mixed_styles	                  -80229.61949711217
    style_warehouse	                       75978.02856638025
    style_condo_townhouse	              -75594.52182264328
    units	                              -70947.25836028051
    style_high_rise_12_stories	           70161.49464737669
    style_mid_rise_4_12_stories	           66514.66486718121
    style_triplex	                      -63540.19084999783
    style_duplex	                      -52363.88408195478
    style_duplex_cottage	              -48841.73893864839
    style_dplx_bungalow	                  -45986.80283846845
    proptype_exempt	                      -42057.02114515049
    style_rm_or_rooming_house	           38809.27854574811
    style_townhouse	                      -37288.96787263064
    fbath	                               33992.98365145894
    style_res_o_s_1_story	               31852.985561240675
    style_duplex_o_s	                  -30915.99180416989
    style_bi_level	                      -29615.574561442216
    stories	                              -24938.987069061997
    style_condo_duplex	                  -23380.540469049978
    style_cottage	                      -22833.017812949958
    style_tudor	                           22001.02095723293
    style_milwaukwee_bungalow	          -21161.953438038534
    style_apartment_mix	                  -20310.451596574345
    style_res_o_s_a_1_2	                  -19571.42713776896
    style_split_level	                  -17818.85008866466
    style_residence_o_s_2sty	           17237.37541859032
    hbath	                               13921.200116331727
    bdrms	                              -13466.267305188758
    style_hi_rise	                      -12977.830902784848
    style_colonial	                       12698.599275692806
    proptype_residential	               10891.543874968265
    style_ranch	                           8865.997698856856
    style_high_rise	                      -8282.853054475352
    style_duplex_n_s	                  -7395.568711327425
    style_residence_o_s	                  -6495.950957616673
    district	                          -1568.3675500258987
    year_built	                           505.32709908970185
    rooms	                              -193.19512881028544
    finishedsqft	                       128.30700935009114
    nbhd	                               22.89938840825407
    days_from_start	                       10.176621727691309
    lotsize	                               0.492600773959359

        In examination, home_type and neighborhood seemed to be important features in this OLS, and thus, their respective variables in foreclosure_milwaukee will be examined for a logistic regression.
    3. The foreclosure_milwaukee dataset was next prepared for the logitic regression for detecting the log-odds that a sheriffs deed will happen against other types of foreclosure deeds. As mentioned earlier in the report, this type of deed is court enforced thus once it occurs, a foreclosure will happen.
        A. Home_type and neighborhood were drawn out into their own feature dataframe.
        B. Dummy variables were created for both features and Sheriff sales which were coded 1 and all other sales coded 0.
        C. A correlation matrix was run, similar to above

        And the following chart was produced of the top five correlations:

![Fig2](/images/Fig2.png)
    feature_1	            feature_2	                         corr
    home_type_duplex	    home_type_single_family	             -0.880631657751086
    home_type_single_family	neighborhood_woodlands	             -0.1184961058452822
    home_type_single_family	neighborhood_bradley_estates         -0.10787580271595545
    home_type_single_family	neighborhood_menomonee_river_hills    0.09786663915470697
    home_type_duplex	    neighborhood_washington_park	      0.09013851701708607

        Similar to above, using .8 as a cut-off, duplex and single family were inspected, and duplex dropped, after looking at counts.
        D. Columns were renamed in accordance with pyspark.ml
        E. The logistic regression was run.

        Below is the ROC Curve, confusion matrix and metrics.

![Fig3](/images/Fig3.png)
![Fig4](/images/Fig4.png)

        Accuracy:                 0.6335
        Precision (Class 1.0):    0.8158
        Recall / Sensitivity (1): 0.6547
        F1 Score (Class 1.0):     0.7264

Concluding thoughts:

The models were able to predict the majority of the variation in the datasets, and both showed that there is an interplay between home sales sheriffs deeds with  home types and neighborhoods playing an outsized role in predicting each.

Neither model was perfect, and that was to be expected. As noted in the 5Vs section, while the data had volume, velocity, value, veracity, and variety, the best quality data is unfortunatly the data that one must send away for due to legal constraints. But given the data avaiable, this section of the report recommends policy makers look at neighborhoods and hometypes to see where foreclosures are likely to happen, so that they can be minimized.


Section Nine: Conclusion

Foreclosures and evicitons remain a major policy issue. They affect housing stability, security, and economic conditions of a city, and can lead to major negative consequences for both the resident--homelessness and credit burdens--as well a the city's vitality overall. Our research found that policy makers must pay attention to health, socio economic, and neighborhood conditions when crafting legislation. Further research is warranted, perhaps with more indicators like housing value and time series data. At this point, neighborhood indicators are the clear predictor for determining whether or not foreclosures will occur. 










