"""
Module for loading data into memory.
"""
import pandas as pd
from constants import DATA_PATH_DOCTORS, DOCTORS_COLUMN_NAMES, DATA_PATH_POPULATION, POPULATION_COLUMN_NAMES

# Načte data z csv souboru do DataFramu
def load_data_csv(file_path, skiprows = 0, column_names = None) -> pd.DataFrame:
    df = pd.read_csv(file_path, skiprows=skiprows, names=column_names)
    return df


# Načte data z excel souboru do DataFramu
def load_data_excel(file_path, skiprows = 0, column_names = None) -> pd.DataFrame:
    df = pd.read_excel(file_path, skiprows=skiprows, names=column_names)
    return df


# Hlavní funkce pro načtení dat
def get_data() -> tuple[pd.DataFrame, pd.DataFrame]:
    data_doctors = load_data_csv(DATA_PATH_DOCTORS, skiprows=1, column_names=DOCTORS_COLUMN_NAMES)
    data_population = load_data_excel(DATA_PATH_POPULATION, skiprows=5, column_names=POPULATION_COLUMN_NAMES)
    return data_doctors, data_population