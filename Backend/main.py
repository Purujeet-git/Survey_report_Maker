import os
import re
import uuid
import cv2
import pytesseract

from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="Policy OCR API"
)

# Allow Next.js frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(__file__)

UPLOAD_DIR = os.path.join(
    BASE_DIR,
    "..",
    "uploads"
)

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


@app.get("/")
def root():
    return {
        "message": "Policy OCR API Running"
    }


def extract_fields(text):

    data = {}

    policy = re.search(
        r"Policy\s*No[:\s]+([\d ]{15,30})",
        text,
        re.IGNORECASE
    )

    name = re.search(
        r"Name\s*:\s*(.+)",
        text
    )

    if policy:
        data["policy_number"] = (
            policy.group(1)
            .replace(" ", "")
        )

    if name:
        data["owner_name"] = (
            name.group(1)
            .strip()
        )

    # -------------------------
    # Vehicle Details Extraction
    # -------------------------


    for line in text.splitlines():

        if re.search(
            r"[A-Z]{2}-\d{2}-[A-Z]{2}-\d{4}",
            line
        ):

            parts = line.split()

            if len(parts) >= 3:

                data["registration_number"] = parts[0]
                data["engine_number"] = parts[1]
                data["chassis_number"] = parts[2]

            break

    return data


def run_ocr(image_path):

    img = cv2.imread(image_path)
    
    h,w= img.shape[:2]

    cropped = img[
        int(h * 0.05):
        int(h * 0.60),
        :
    ]

    gray = cv2.cvtColor(
        cropped,
        cv2.COLOR_BGR2GRAY
    )

    gray = cv2.resize(
        gray,
        None,
        fx=4,
        fy=4,
        interpolation=cv2.INTER_CUBIC
    )

    gray = cv2.GaussianBlur(
        gray,
        (3,3),
        0
    )

    cv2.imwrite(
        os.path.join(
            UPLOAD_DIR,
            "processed_vehicle.jpg"
        ),
        gray
    )

    text = pytesseract.image_to_string(
        gray,
        config="--oem 3 --psm 6"
    )

    return text


@app.post("/extract")
async def extract_policy(
    file: UploadFile = File(...)
):

    extension = (
        file.filename
        .split(".")[-1]
        .lower()
    )

    if extension not in [
        "jpg",
        "jpeg",
        "png"
    ]:
        raise HTTPException(
            status_code=400,
            detail="Only images supported for now"
        )

    filename = (
        f"{uuid.uuid4()}.{extension}"
    )

    filepath = os.path.join(
        UPLOAD_DIR,
        filename
    )

    contents = await file.read()

    with open(
        filepath,
        "wb"
    ) as f:
        f.write(contents)

    text = run_ocr(filepath)

    extracted = extract_fields(text)

    return {
        "success": True,
        "ocr_text": text,
        "data": extracted
    }