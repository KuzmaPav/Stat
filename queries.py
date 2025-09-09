from sqlalchemy.orm import Session
from sqlalchemy import func
from main_script import connect_to_db
from models import (
    Municipality,
    District,
    Facility,
)

def get_facilities_per_municipality(session: Session) -> list[tuple[str, int]]:
    results = (
        session.query(
            Municipality.name.label("municipality"),
            func.count(Facility.id).label("facilities_count"),
        )
        .join(Facility, Facility.municipality_code == Municipality.code)
        .group_by(Municipality.name)
        .order_by(Municipality.name)
        .all()
    )
    return results


def get_facilities_per_municipality_per_capita(
    session: Session, *, per: int | float = 1000
) -> list[tuple[str, float]]:
    results = (
        session.query(
            Municipality.name.label("municipality"),
            (
                func.count(Facility.id) * float(per)
                / func.nullif(Municipality.population_total, 0)
            ).label(f"facilities_per_{int(per)}")
        )
        .join(Facility, Facility.municipality_code == Municipality.code)
        .group_by(Municipality.name, Municipality.population_total)
        .order_by(Municipality.name)
        .all()
    )
    return results


def get_facilities_per_district(session: Session) -> list[tuple[str, int]]:
    results = (
        session.query(
            District.name.label("district"),
            func.count(Facility.id).label("facilities_count"),
        )
        .join(Municipality, Municipality.district_code == District.code)
        .join(Facility, Facility.municipality_code == Municipality.code)
        .group_by(District.name)
        .order_by(District.name)
        .all()
    )
    return results





if __name__ == "__main__":
    session = connect_to_db(False)

    print("Zařízení na obec")
    for municipality, count in get_facilities_per_municipality(session):
        print(f"\tObec: {municipality}, Zařízení: {count}")

    print("\nZařízení na obec na 1000 obyvatel")
    for municipality, ratio in get_facilities_per_municipality_per_capita(session, per=1000):
        text = f"{ratio:.6f}" if ratio is not None else "N/A"
        print(f"\tObec: {municipality}, Zařízení na 1000: {text}")

    print("\nZařízení na okres")
    for district, count in get_facilities_per_district(session):
        print(f"\tOkres: {district}, Zařízení: {count}")

    session.close()
