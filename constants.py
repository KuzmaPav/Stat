from os import path

DATA_PATH_DOCTORS = path.join("data", "prakticke_lekarstvi_dospeli.csv")
DOCTORS_COLUMN_NAMES = [
    "MistoPoskytovaniId",
    "ZdravotnickeZarizeniId",
    "Kod",
    "NazevZarizeni",
    "DruhZarizeni",
    "Obec",
    "Psc",
    "Ulice",
    "CisloDomovniOrientacni",
    "Kraj",
    "KrajCode",
    "Okres",
    "OkresCode",
    "SpravniObvod",
    "PoskytovatelTelefon",
    "PoskytovatelFax",
    "PoskytovatelEmail",
    "PoskytovatelWeb",
    "Ico",
    "TypOsoby",
    "PravniFormaKod",
    "KrajCodeSidlo",
    "OkresCodeSidlo",
    "ObecSidlo",
    "PscSidlo",
    "UliceSidlo",
    "CisloDomovniOrientacniSidlo",
    "OborPece",
    "FormaPece",
    "DruhPece",
    "OdbornyZastupce",
    "Lat",
    "Lng"
]

DATA_PATH_POPULATION = path.join("data", "1300722503.xlsx")
POPULATION_COLUMN_NAMES = [
    "kód okresu",
    "kód obce",
    "název obce",
    "počet obyvatel - celkem",
    "počet obyvatel - muži",
    "počet obyvatel - ženy",
    "průměrný věk - celkem",
    "průměrný věk - muži",
    "průměrný věk - ženy"
]


POSTGRES_USER = "admin"
POSTGRES_PASSWORD = "admin"
POSTGRES_PORT = "52000"
POSTGRES_DB = "postgres"
