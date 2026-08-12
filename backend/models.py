from sqlalchemy import Column, Integer, String
from backend.database import Base


class MissingPerson(Base):

    __tablename__ = "missing_persons"

    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    name = Column(
        String
    )

    age = Column(
        Integer
    )

    gender = Column(
        String
    )

    city = Column(
        String
    )

    image_path = Column(
        String
    )

    status = Column(
        String,
        default="Missing"
    )