from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
from io import BytesIO

app = FastAPI(title="RK AI Runner 3D Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "message": "RK AI Runner 3D Backend is running!"
    }

@app.post("/upload-photo")
async def upload_photo(photo: UploadFile = File(...)):
    allowed_types = ["image/jpeg", "image/png", "image/webp"]

    if photo.content_type not in allowed_types:
        return {"error": "Please upload JPG, PNG or WEBP image"}

    image_data = await photo.read()

    if len(image_data) > 10 * 1024 * 1024:
        return {"error": "Image must be under 10 MB"}

    try:
        image = Image.open(BytesIO(image_data))
        image.verify()
    except Exception:
        return {"error": "Invalid image file"}

    return {
        "success": True,
        "message": "Photo uploaded successfully!",
        "filename": photo.filename,
        "next_step": "AI 3D character generation"
    }