Matthew Horowitz Rana Aslam Ramon Vazquez Nick Laird

ML Report

Section One: Research Topic and Questions

Foreclosures remain a major issue for the American housing market. The loss of home introduces housing instability, potential homelessness, loss of credit worthiness, and financial hardship. As a result, all attempts must be made to understand what causes foreclosures, so that policy makers can work to diminish the potential for foreclosures, bringing greater housing and financial stability to the American populace.

This report aims to uncover the apex attributes that can best predict a foreclosure. 

In particular, this report is namely interested in answering the following Questions:

1. What causes a foreclosure? What are the key features or aspects of the housing market that best predict if a foreclosure will occur?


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



Web Scrapped:

Section Four: The 5 V's

1. Veracity:
Our data comes from reliable academic, government, and legal institutions. However, the housing and court sources rely on municipal clerk entries and legal templates built for administration rather than statistical analysis. 
Missing Values, Duplicates, & Inconsistencies
    LCBH, Milwaukee, Health Atlas: Contain duplicate filings, unstandardized addresses and landlord LLC names, and not much data in low-population areas
    Places365: Contains near duplicate images, corrupted files, and very similar  labels such as apartment_building vs. residential_neighborhood for the same house
    Illinois Court Forms: dates contain unstructured text and checkboxes

Errors, Outdated Info, & Biases
    Bias: Court records only capture formal filings and don't include informal evictions like lockouts or tenants leaving early. Data from 2020–2022 is also  skewed by COVID-19 and the Milwaukee dataset ends in 2022.
    Measurement & Errors: Health Atlas rates rely on Census ACS estimates that have margins of error, Places365 has web-scraping geographic biases, and handwritten court forms can have errors.
Cleaning & Preprocessing Plan
    Normalize addresses and combine multi defendant cases by (Case_ID, Address, Date)
    Filter out commercial properties and add time indicators to separate COVID-19  years from baseline trends
    Clean Images & Forms: Drop corrupted/duplicate images using perceptual hashing and resize tensors to 224×224. Use PDF parsers with strict validation to normalize dates to YYYY-MM-DD
    
2. Velocity:
Our research uses datasets from several sources. Velocity is the speed at which data is collected, updated, and made available. These sources are not updated at the same rate which can affect how quickly we identify and analyze changes in trends.
    The datasets used in this research are all fairly large:
    1. LCBH datasets contain multiple files over over 8,000 records and 36 columns.
    2. For LCBH and Milwaukee Eviction dataset, they are not updated in real time and are added as eviction cases are filed and         processed. This means that there may be delays when an eviction occurs and when the information becomes available.
    3. Health Atlas: This data is updated periodically. American Community Survey estimates are released annually which means that      recent changes may not be seen immediately. 
    4. MIT: This MIT dataset has a static image dataset containing approximately millions of labeled images across categories. It       does not continuously receive new information, so its images may not represent recent neighborhood changes.
    4. Illinois Courts: This website periodically updates its eviction forms. We will track approval dates and make sure we use         the appropriate versions when extracting information.

Our data is updated at different frequencies. This means some information may be more recent than others. This can make it difficult to compare datasets for the same year or identify immediate changes. To address these limitations, we shall consider the publication dates and time periods of the datasets when analyzing them. We will align the datasets by year whenever possible. We will identify gaps between lastest data. Although our datasets are not updated in realtime, we have enough historical data.

3. Variety
For variety, there are different types, formats, and structures of data. Our project combines education, government, and legal sources to identify eviction patterns, neighborhood demographics, housing conditions, and more.
    1. LCBH and Milwaukee: These datasets primarily contain structured tabular data. These records are generally organized in CSV         or spreadsheet formulas making them suitable for statistical analysis and data visualization.
    2. Health Atlas: These are structured demographic and socioeconomic information like population estimates and household               characteristics. This allows us to compare eviction activity with characteristics of different communities.
    3. MIT: There is unstructured visual data. It has visual information that can't be shown by numbers alone.
    4. Illinois Courts: These sources contain semi-structured legal documents in PDF formatting.

Our data variety allows us to combine structured, semi-structured, and unstructured information to develop a better understanding of eviction patterns. We can also explore data through textual characteristics and visual through the images.

4. Veracity
For veracity, we are looking at the quality, accuracy, consistency, and reliability of our data. These sources provide valuable information, but we need to take advantage of it through our case for statistical analysis. We must identify information that is most important to us.
    1. LCBH, Milwaukee, and Health Atlas: These datasets may contain duplicate eviction filings and variations in landlord names          due to different LLC or property management companies. Some geographic areas may also have limited information like                neighborhoods with small populations.
    2. MIT: This dataset may contain duplicate images, corrupted files, and inconsistent scene labels. Image classification may be        less consistent depending on how images are labelled and what is being analyzed.
    3. Illinois Courts: Extracting information from PDF files may introduce errors that we need to consider.

To improve reliability, we will need to make sure our data is clean. We will need to normalize data and identify duplicates. Cleaning, Standardizing, and validating the data to reduce errors and ensure data reliability is important.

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










