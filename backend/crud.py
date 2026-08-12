from sqlalchemy.orm import Session
from backend import models, schemas


def create_missing_person(
    db: Session,
    person: schemas.MissingPersonCreate
):

    new_person = models.MissingPerson(
        name=person.name,
        age=person.age,
        gender=person.gender,
        city=person.city,
        image_path=person.image_path
    )

    db.add(new_person)

    db.commit()

    db.refresh(new_person)

    return new_person


def get_all_missing_persons(db: Session):

    return db.query(models.MissingPerson).all()


def get_person_by_id(db: Session, person_id: int):

    return db.query(models.MissingPerson).filter(
        models.MissingPerson.id == person_id
    ).first()

def get_person_by_name(db: Session, name: str):

    return db.query(models.MissingPerson).filter(
        models.MissingPerson.name.ilike(f"%{name}%")
    ).all()

def get_person_by_city(db: Session, city: str):

    return db.query(models.MissingPerson).filter(
        models.MissingPerson.city.ilike(city)
    ).all()

def get_person_by_gender(db: Session, gender: str):

    return db.query(models.MissingPerson).filter(
        models.MissingPerson.gender.ilike(gender)
    ).all()

def update_person(
    db: Session,
    person_id: int,
    updated_person: schemas.MissingPersonUpdate
):

    person = db.query(models.MissingPerson).filter(
        models.MissingPerson.id == person_id
    ).first()

    if person:

        person.name = updated_person.name
        person.age = updated_person.age
        person.gender = updated_person.gender
        person.city = updated_person.city
        person.image_path = updated_person.image_path
        person.status = updated_person.status

        db.commit()
        db.refresh(person)

    return person

def update_status(
    db: Session,
    person_id: int,
    status: str
):

    person = db.query(models.MissingPerson).filter(
        models.MissingPerson.id == person_id
    ).first()

    if person:

        person.status = status

        db.commit()

        db.refresh(person)

    return person


def delete_person(
    db: Session,
    person_id: int
):

    person = db.query(models.MissingPerson).filter(
        models.MissingPerson.id == person_id
    ).first()

    if person:

        db.delete(person)

        db.commit()

    return person