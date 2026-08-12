from ai.face_detection import detect_face
from fastapi import FastAPI, Depends, UploadFile, File
from sqlalchemy.orm import Session

from fastapi.staticfiles import StaticFiles

from backend.database import engine, Base, get_db
from backend import schemas, crud
from utils.file_handler import save_uploaded_file

Base.metadata.create_all(bind=engine)


app = FastAPI()

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads"
)

@app.get("/")
def home():

    return {
        "message": "Missing Person Prediction & Tracking System"
    }


@app.post("/persons")
def create_person(
    person: schemas.MissingPersonCreate,
    db: Session = Depends(get_db)
):

    return crud.create_missing_person(db, person)


@app.get("/persons")
def get_persons(
    db: Session = Depends(get_db)
):

    return crud.get_all_missing_persons(db)

@app.get("/persons/{person_id}")
def get_person(
    person_id: int,
    db: Session = Depends(get_db)
):
    return crud.get_person_by_id(db, person_id)

@app.get("/persons/name/{name}")
def search_name(
    name: str,
    db: Session = Depends(get_db)
):
    return crud.get_person_by_name(db, name)

@app.get("/persons/city/{city}")
def search_city(
    city: str,
    db: Session = Depends(get_db)
):
    return crud.get_person_by_city(db, city)

@app.get("/persons/gender/{gender}")
def search_gender(
    gender: str,
    db: Session = Depends(get_db)
):
    return crud.get_person_by_gender(db, gender)

@app.put("/persons/{person_id}")
def update_person(
    person_id: int,
    person: schemas.MissingPersonUpdate,
    db: Session = Depends(get_db)
):
    return crud.update_person(db, person_id, person)

@app.patch("/persons/{person_id}/status")
def update_status(
    person_id: int,
    status: str,
    db: Session = Depends(get_db)
):
    return crud.update_status(db, person_id, status)

@app.delete("/persons/{person_id}")
def delete_person(
    person_id: int,
    db: Session = Depends(get_db)
):
    return crud.delete_person(db, person_id)


@app.post("/upload-image")
def upload_image(file: UploadFile = File(...)):

    file_path = save_uploaded_file(file)

    if file_path is None:

        return {
            "message": "Only JPG, JPEG and PNG files are allowed."
        }

    return {
        "message": "Image uploaded successfully.",
        "image_path": file_path
    }

@app.post("/detect-face")
def detect_face_api(image_path: str):

    output_path, faces = detect_face(image_path)

    return {
        "message": "Face detection completed.",
        "faces_detected": faces,
        "processed_image": output_path
    }