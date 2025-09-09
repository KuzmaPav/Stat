from sqlalchemy import (
    String, Integer, DECIMAL, CHAR, Float, ForeignKey, Table, CheckConstraint, Column
)
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship


# Základní třída pro práci s SQLAlchemy ORM
class Base(DeclarativeBase):
    pass


# Model okresů
class District(Base):
    __tablename__ = "districts"

    code: Mapped[str] = mapped_column(CHAR(6), primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)

    municipalities: Mapped[list["Municipality"]] = relationship(back_populates="district")


# Model obcí
class Municipality(Base):
    __tablename__ = "municipalities"

    code: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False)
    district_code: Mapped[str] = mapped_column(CHAR(6), ForeignKey("districts.code"), nullable=False)

    population_total: Mapped[int] = mapped_column(Integer, nullable=False)
    population_men: Mapped[int] = mapped_column(Integer, nullable=False)
    population_women: Mapped[int] = mapped_column(Integer, nullable=False)
    average_age_total: Mapped[float] = mapped_column(DECIMAL(5, 2), nullable=False)
    average_age_men: Mapped[float] = mapped_column(DECIMAL(5, 2), nullable=False)
    average_age_women: Mapped[float] = mapped_column(DECIMAL(5, 2), nullable=False)

    district: Mapped["District"] = relationship(back_populates="municipalities")
    doctors: Mapped[list["Doctor"]] = relationship(back_populates="municipality")
    facilities: Mapped[list["Facility"]] = relationship(back_populates="municipality")


# Model typů zařízení
class FacilityType(Base):
    __tablename__ = "facility_types"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200), nullable=False)

    facilities: Mapped[list["Facility"]] = relationship(
        "Facility",
        secondary="facility_facility_types",
        back_populates="types",
    )

# Model zařízení
class Facility(Base):
    __tablename__ = "facilities"
    __table_args__ = (
        CheckConstraint("lat BETWEEN -90 AND 90"),
        CheckConstraint("lng BETWEEN -180 AND 180"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    code: Mapped[str] = mapped_column(String(20), unique=True, nullable=False)
    name: Mapped[str] = mapped_column(String(255), nullable=False)

    municipality_code: Mapped[int] = mapped_column(Integer, ForeignKey("municipalities.code"), nullable=True)
    municipality: Mapped["Municipality"] = relationship(back_populates="facilities")
    lat: Mapped[float] = mapped_column(Float, nullable=True)
    lng: Mapped[float] = mapped_column(Float, nullable=True)

    provider_ico: Mapped[str] = mapped_column(CHAR(8), ForeignKey("doctors.ico"))
    doctor: Mapped["Doctor"] = relationship(back_populates="facilities")



    types: Mapped[list["FacilityType"]] = relationship(
        "FacilityType",
        secondary="facility_facility_types",
        back_populates="facilities",
    )

    care_fields: Mapped[list["CareField"]] = relationship(
        "CareField", secondary="facility_care_fields", back_populates="facilities"
    )
    care_types: Mapped[list["CareType"]] = relationship(
        "CareType", secondary="facility_care_types", back_populates="facilities"
    )
    care_forms: Mapped[list["CareForm"]] = relationship(
        "CareForm", secondary="facility_care_forms", back_populates="facilities"
    )


# Spojovací tabulka mezi zařízeními a typy zařízení
facility_facility_types = Table(
    "facility_facility_types",
    Base.metadata,
    Column("facility_id", ForeignKey("facilities.id"), primary_key=True),
    Column("type_id", ForeignKey("facility_types.id"), primary_key=True),
)


# Model doktorů
class Doctor(Base):
    __tablename__ = "doctors"

    ico: Mapped[str] = mapped_column(CHAR(8), primary_key=True)
    municipality_code: Mapped[int] = mapped_column(Integer, ForeignKey("municipalities.code"), nullable=True)

    municipality: Mapped["Municipality"] = relationship(back_populates="doctors")
    facilities: Mapped[list["Facility"]] = relationship(back_populates="doctor")





# Model oborů péče
class CareField(Base):
    __tablename__ = "care_fields"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200))

    facilities: Mapped[list["Facility"]] = relationship(
        "Facility", secondary="facility_care_fields", back_populates="care_fields"
    )


# Model typů péče
class CareType(Base):
    __tablename__ = "care_types"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200))

    facilities: Mapped[list["Facility"]] = relationship(
        "Facility", secondary="facility_care_types", back_populates="care_types"
    )


# Model forem péče
class CareForm(Base):
    __tablename__ = "care_forms"

    id: Mapped[int] = mapped_column(Integer, primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(200))

    facilities: Mapped[list["Facility"]] = relationship(
        "Facility", secondary="facility_care_forms", back_populates="care_forms"
    )


# Spojovací tabulky mezi ordinacemi a obory, typy a formami péče
facility_care_fields = Table(
    "facility_care_fields",
    Base.metadata,
    Column("facility_id", ForeignKey("facilities.id"), primary_key=True),
    Column("care_field_id", ForeignKey("care_fields.id"), primary_key=True),
)

facility_care_types = Table(
    "facility_care_types",
    Base.metadata,
    Column("facility_id", ForeignKey("facilities.id"), primary_key=True),
    Column("care_type_id", ForeignKey("care_types.id"), primary_key=True),
)

facility_care_forms = Table(
    "facility_care_forms",
    Base.metadata,
    Column("facility_id", ForeignKey("facilities.id"), primary_key=True),
    Column("care_form_id", ForeignKey("care_forms.id"), primary_key=True),
)



MODELS_LIST = [
    District,
    Municipality,
    FacilityType,
    Facility,
    Doctor,
    CareField,
    CareType,
    CareForm,
]