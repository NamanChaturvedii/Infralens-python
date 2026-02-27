#  the core place of all etl 

import pandas as pd 
from sqlalchemy import create_engine

# 5 connection details

db_user = "postgres"
db_password = "Naman12%40"
db_host = "localhost"
db_port = "5432"
db_name = "infralens"

# 6 database engine

engine = create_engine(
    f"postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"
)


# 0 read 
deaths_df = pd.read_excel(
    "data/raw/CovidDeaths.xlsx"
)

vaccinations_df = pd.read_excel(
    "data/raw/CovidVaccinations.xlsx"
)

# 2 Selecting only the ones which we need in tab

deaths_df = deaths_df[[
    "location",
    "date",
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "population",
]]


vaccinations_df = vaccinations_df[[
    
    "location",
    "date",
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
    "new_vaccinations",
    
]]


# 1 FOR CHECKING THE PREVIEW AND COLMS
# print("Deaths data preview:")
# print(deaths_df.head())

# print("\nVaccinations data preview:")
# print(vaccinations_df.head())

# print("\nDeaths data columns:")
# print(deaths_df.columns)

# print("\nVaccinations data columns:")
# print(vaccinations_df.columns)


# 3 checking the null values as for loction and date the values should not be null otherwise drop them

deaths_df = deaths_df.dropna(subset=["location","date"])

deaths_df= deaths_df.fillna(0)

vaccinations_df = vaccinations_df.dropna(subset=["location", "date"])

vaccinations_df = vaccinations_df.fillna(0)

print("\nDeaths NULL check:")
print(deaths_df.isnull().sum())

print("\nVaccinations NULL check:")
print(vaccinations_df.isnull().sum())

# 4 before loading we are checking the types and making sure that the data types are as required

deaths_df["date"] = pd.to_datetime(deaths_df["date"])
vaccinations_df["date"]  = pd.to_datetime(vaccinations_df["date"])


numeric_deaths_cols = [
    "total_cases",
    "new_cases",
    "total_deaths",
    "new_deaths",
    "population",
]

deaths_df[numeric_deaths_cols] = deaths_df[numeric_deaths_cols].astype("int64")


numeric_vacc_cols = [
    "total_vaccinations",
    "people_vaccinated",
    "people_fully_vaccinated",
    "new_vaccinations",
]

vaccinations_df[numeric_vacc_cols] = vaccinations_df[numeric_vacc_cols].astype("int64")


print("\nDeaths data types:")
print(deaths_df.dtypes)

print("\nVaccinations data types:")
print(vaccinations_df.dtypes)


# 7 loading death data in  postgeres 

deaths_df.to_sql(
    name="covid_deaths",
    con=engine,
    if_exists="replace",
    index=False
)

# 8 loading vaccination data 

vaccinations_df.to_sql(
    name="covid_vaccinations",
    con=engine,
    if_exists="replace",
    index=False
)