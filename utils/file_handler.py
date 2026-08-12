import os
import shutil
import uuid

ALLOWED_EXTENSIONS = [".jpg", ".jpeg", ".png"]

UPLOAD_FOLDER = "uploads"


def save_uploaded_file(file):

    extension = os.path.splitext(file.filename)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        return None

    filename = f"{uuid.uuid4()}{extension}"

    file_path = os.path.join(
        UPLOAD_FOLDER,
        filename
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    return file_path