import pandas as pd
from os import path
import openpyxl # for pandas to read .xlsx files
from sqlalchemy import create_engine, inspect
from sqlalchemy.orm import sessionmaker, Session
from constants import *
from models import *
from typing import Callable, Dict
from load_data import get_data


def connect_to_db(with_reset:bool=True) -> Session:
    engine = create_engine(f"postgresql://{POSTGRES_USER}:{POSTGRES_PASSWORD}@localhost:{POSTGRES_PORT}/{POSTGRES_DB}")
    if with_reset:
        with engine.begin() as conn:
            conn.exec_driver_sql("DROP SCHEMA public CASCADE; CREATE SCHEMA public;")
    Base.metadata.create_all(engine)
    Session = sessionmaker(bind=engine)
    if inspect(engine).has_table("doktori"):
        print("Tables exist in the database.")
    return Session()


def insert_districts(df: pd.DataFrame, session: Session):
    districts_list = list()
    districts_list.append(("CZ0100", "Praha"))

    for idx in df[df["kód okresu"].str.contains("Okres")].index:
        districts_list.append((df["kód okresu"][idx+1], df["kód okresu"][idx]))

    df.drop(index=df[df["kód okresu"].str.contains("Okres")].index, inplace=True)

    for code, name in districts_list:
        code = str(code).strip()
        if not session.get(District, code):
            session.add(District(code=code, name=str(name).strip()))


def insert_municipalities(population_df: pd.DataFrame, session: Session):
    for _, row in population_df.iterrows():
        code = int(row["kód obce"])
        if not session.get(Municipality, code):
            municipality = Municipality(
                code=code,
                name=str(row["název obce"]).strip(),
                district_code=str(row["kód okresu"]).strip(),
                population_total=int(row["počet obyvatel - celkem"]),
                population_men=int(row["počet obyvatel - muži"]),
                population_women=int(row["počet obyvatel - ženy"]),
                average_age_total=float(row["průměrný věk - celkem"]),
                average_age_men=float(row["průměrný věk - muži"]),
                average_age_women=float(row["průměrný věk - ženy"]),
            )
            session.add(municipality)


CachedModels = Dict[type[Base], list[Base]]


def iterate_over_doctors(df: pd.DataFrame, session: Session, application_funcs: list[Callable]):

    cached_tables:CachedModels = dict()
    for model in MODELS_LIST:
        cached_tables[model] = []

    for _, row in df.iterrows():
        for func in application_funcs:
            func(row, session, cached_tables)

    session.commit()


def insert_facility_type(row: pd.Series, session: Session, cached_tables: CachedModels):
    seen = [d.name for d in cached_tables[FacilityType]]

    for part in str(row["DruhZarizeni"]).split(","):
        name = part.strip()
        if name:
            if not name in seen:
                d = FacilityType(name=name)
                session.add(d)
                session.flush()
                cached_tables[FacilityType].append(d)
                seen.append(name)


def insert_cares(row: pd.Series, session: Session, cached_tables: CachedModels):

    seen_fields = [d.name for d in cached_tables[CareField]]
    seen_types = [d.name for d in cached_tables[CareType]]
    seen_forms = [d.name for d in cached_tables[CareForm]]

    if not pd.isna(row["OborPece"]):
        for val in row["OborPece"].split(","):
            name = val.strip()
            if name and not name in seen_fields:
                d = CareField(name=name)
                session.add(d)
                session.flush()
                cached_tables[CareField].append(d)
                seen_fields.append(name)

    if not pd.isna(row["DruhPece"]):
        for val in row["DruhPece"].split(","):
            name = val.strip()
            if name and not name in seen_types:
                d = CareType(name=name)
                session.add(d)
                session.flush()
                cached_tables[CareType].append(d)
                seen_types.append(name)

    if not pd.isna(row["FormaPece"]):
        for val in row["FormaPece"].split(","):
            name = val.strip()
            if name and not name in seen_forms:
                d = CareForm(name=name)
                session.add(d)
                session.flush()
                cached_tables[CareForm].append(d)
                seen_forms.append(name)





def insert_doctor(row: pd.Series, session: Session, cached_tables: CachedModels):
    if pd.isna(row["Ico"]):
        return

    ico = str(int(row["Ico"])).zfill(8)

    if not session.get(Doctor, ico):
        municipality = session.query(Municipality).filter_by(name=str(row["Obec"]).strip()).first()
        municipality_code = municipality.code if municipality else None

        d = Doctor(
            ico=ico,
            municipality_code=municipality_code,
        )
        session.add(d)



def insert_facility(row: pd.Series, session: Session, cached_tables: CachedModels):
    if pd.isna(row["ZdravotnickeZarizeniId"]):
        return

    facility_id = int(row["ZdravotnickeZarizeniId"])

    if not session.get(Facility, facility_id):
        name = str(row["NazevZarizeni"]).strip()

        ico = None
        if pd.notna(row["Ico"]):
            try:
                ico = str(int(row["Ico"])).zfill(8)
            except Exception:
                ico = str(row["Ico"]).strip().zfill(8)

        municipality = session.query(Municipality).filter_by(
            name=str(row["Obec"]).strip()
        ).first()

        lat = float(row["Lat"]) if pd.notna(row["Lat"]) else None
        lng = float(row["Lng"]) if pd.notna(row["Lng"]) else None

        f = Facility(
            id=facility_id,
            code=str(facility_id),
            name=name,
            provider_ico=ico,
            municipality_code=municipality.code if municipality else None,
            lat=lat,
            lng=lng,
        )
        session.add(f)
        session.flush()
        cached_tables[Facility].append(f)




def _split_list_cell(val) -> list[str]:
    if val is None or (isinstance(val, float) and pd.isna(val)):
        return []
    return [part.strip() for part in str(val).split(",") if part.strip()]


def link_facility_types(doctors_df: pd.DataFrame, session: Session) -> None:

    all_names = set()
    for namestr in doctors_df["DruhZarizeni"].dropna().unique():
        all_names.update(_split_list_cell(namestr))

    existing_types = session.query(FacilityType).filter(FacilityType.name.in_(all_names)).all()
    type_by_name = {t.name: t for t in existing_types}

    for name in all_names:
        if name not in type_by_name:
            obj = FacilityType(name=name)
            session.add(obj)
            session.flush()
            type_by_name[name] = obj

    ids = doctors_df["ZdravotnickeZarizeniId"].dropna().astype("int64").unique().tolist()
    facilities = session.query(Facility).filter(Facility.id.in_(ids)).all()
    fac_by_id = {f.id: f for f in facilities}

    for _, row in doctors_df.iterrows():
        if pd.isna(row.get("ZdravotnickeZarizeniId")) or pd.isna(row.get("DruhZarizeni")):
            continue
        fid = int(row["ZdravotnickeZarizeniId"])
        f = fac_by_id.get(fid)
        if f is None:
            continue

        want = _split_list_cell(row["DruhZarizeni"])
        have = {t.id for t in f.types}
        for name in want:
            t = type_by_name.get(name)
            if t and t.id not in have:
                f.types.append(t)
                have.add(t.id)


def link_facility_care(doctors_df: pd.DataFrame, session: Session) -> None:
    names_fields = set()
    names_types  = set()
    names_forms  = set()

    if "OborPece" in doctors_df.columns:
        for v in doctors_df["OborPece"].dropna().unique():
            names_fields.update(_split_list_cell(v))
    if "DruhPece" in doctors_df.columns:
        for v in doctors_df["DruhPece"].dropna().unique():
            names_types.update(_split_list_cell(v))
    if "FormaPece" in doctors_df.columns:
        for v in doctors_df["FormaPece"].dropna().unique():
            names_forms.update(_split_list_cell(v))

    field_by_name = {c.name: c for c in session.query(CareField).filter(CareField.name.in_(names_fields)).all()}
    for name in names_fields:
        if name not in field_by_name:
            obj = CareField(name=name)
            session.add(obj)
            session.flush()
            field_by_name[name] = obj

    type_by_name = {c.name: c for c in session.query(CareType).filter(CareType.name.in_(names_types)).all()}
    for name in names_types:
        if name not in type_by_name:
            obj = CareType(name=name)
            session.add(obj)
            session.flush()
            type_by_name[name] = obj

    form_by_name = {c.name: c for c in session.query(CareForm).filter(CareForm.name.in_(names_forms)).all()}
    for name in names_forms:
        if name not in form_by_name:
            obj = CareForm(name=name)
            session.add(obj)
            session.flush()
            form_by_name[name] = obj

    ids = doctors_df["ZdravotnickeZarizeniId"].dropna().astype("int64").unique().tolist()
    facilities = session.query(Facility).filter(Facility.id.in_(ids)).all()
    fac_by_id = {f.id: f for f in facilities}

    for _, row in doctors_df.iterrows():
        if pd.isna(row.get("ZdravotnickeZarizeniId")):
            continue
        fid = int(row["ZdravotnickeZarizeniId"])
        f = fac_by_id.get(fid)
        if f is None:
            continue

        if pd.notna(row.get("OborPece")):
            have = {x.id for x in f.care_fields}
            for name in _split_list_cell(row["OborPece"]):
                obj = field_by_name.get(name)
                if obj and obj.id not in have:
                    f.care_fields.append(obj)
                    have.add(obj.id)

        if pd.notna(row.get("DruhPece")):
            have = {x.id for x in f.care_types}
            for name in _split_list_cell(row["DruhPece"]):
                obj = type_by_name.get(name)
                if obj and obj.id not in have:
                    f.care_types.append(obj)
                    have.add(obj.id)

        if pd.notna(row.get("FormaPece")):
            have = {x.id for x in f.care_forms}
            for name in _split_list_cell(row["FormaPece"]):
                obj = form_by_name.get(name)
                if obj and obj.id not in have:
                    f.care_forms.append(obj)
                    have.add(obj.id)




if __name__ == "__main__":
    doctors_df, population_df = get_data()

    print(doctors_df.head())
    print(doctors_df.info())
    print(population_df.head())
    print(population_df.info())

    session = connect_to_db(with_reset=True)

    doctors_df.drop(index=doctors_df[doctors_df["Obec"] == pd.isna].index, inplace=True)

    insert_districts(population_df, session)
    insert_municipalities(population_df, session)

    iterate_over_doctors(
        doctors_df,
        session,
        [
            insert_facility_type,
            insert_cares,
            insert_doctor,
            insert_facility,
        ],
    )

    link_facility_types(doctors_df, session)
    link_facility_care(doctors_df, session)

    session.commit()

    session.close()

