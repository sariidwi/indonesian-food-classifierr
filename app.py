"""
#Flask App - Indonesian Food Classifier
========================================
#Web sederhana untuk deploy model klasifikasi makanan Indonesia (PyTorch).

#Cara pakai:
#1. Taruh file model (.pth hasil training) di folder model/
  #-> model/indonesian_food_classifier_final.pth
#2. pip install -r requirements.txt
#3. python app.py
#4. Buka browser ke http://127.0.0.1:5000
"""

import os
import io

import torch
import torch.nn as nn
from torchvision import transforms, models
from PIL import Image

from flask import Flask, request, render_template, jsonify

# ------------------------------------------------------------------
# Konfigurasi
# ------------------------------------------------------------------
MODEL_PATH = os.path.join("model", "indonesian_food_classifier_final.pth")
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")
UPLOAD_FOLDER = os.path.join("static", "uploads")
ALLOWED_EXTENSIONS = {"png", "jpg", "jpeg", "webp", "jfif"}

os.makedirs(UPLOAD_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024  # maks 8 MB per upload


# ------------------------------------------------------------------
# Definisi arsitektur model (harus SAMA PERSIS dengan saat training)
# ------------------------------------------------------------------
def build_model(num_classes, freeze_backbone=False):
    model = models.resnet50(weights=None)  # weights=None -> arsitektur saja, bobot diisi dari checkpoint
    in_features = model.fc.in_features
    model.fc = nn.Sequential(
        nn.Linear(in_features, 512),
        nn.ReLU(),
        nn.Dropout(0.3),
        nn.Linear(512, num_classes)
    )
    return model


# ------------------------------------------------------------------
# Load model & metadata sekali saat server start
# ------------------------------------------------------------------
def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError(
            f"File model tidak ditemukan di '{MODEL_PATH}'. "
            f"Taruh file .pth hasil training di folder 'model/'."
        )

    checkpoint = torch.load(MODEL_PATH, map_location=DEVICE)
    classes = checkpoint["classes"]
    num_classes = checkpoint.get("num_classes", len(classes))

    model = build_model(num_classes)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.to(DEVICE)
    model.eval()

    return model, classes


print("Memuat model...")
model, CLASSES = load_model()
print(f"Model berhasil dimuat. Jumlah kelas: {len(CLASSES)}")
print(f"Device: {DEVICE}")

# ------------------------------------------------------------------
# Transform gambar (harus sama dengan test_transform saat training)
# ------------------------------------------------------------------
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize(mean=[0.485, 0.456, 0.406],
                          std=[0.229, 0.224, 0.225])
])


def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


def predict(image: Image.Image, topk=3):
    image = image.convert("RGB")
    input_tensor = transform(image).unsqueeze(0).to(DEVICE)

    with torch.no_grad():
        outputs = model(input_tensor)
        probs = torch.softmax(outputs, dim=1)[0]

    top_probs, top_idxs = torch.topk(probs, min(topk, len(CLASSES)))

    results = [
        {"label": CLASSES[idx.item()], "confidence": round(prob.item() * 100, 2)}
        for prob, idx in zip(top_probs, top_idxs)
    ]
    return results


# ------------------------------------------------------------------
# Routes
# ------------------------------------------------------------------
@app.route("/")
def index():
    return render_template("index.html")


@app.route("/predict", methods=["POST"])
def predict_route():
    if "file" not in request.files:
        return jsonify({"error": "Tidak ada file yang diupload."}), 400

    file = request.files["file"]

    if file.filename == "":
        return jsonify({"error": "Nama file kosong."}), 400

    if not allowed_file(file.filename):
        return jsonify({"error": "Format file tidak didukung. Gunakan PNG/JPG/JPEG/WEBP."}), 400

    try:
        image_bytes = file.read()
        image = Image.open(io.BytesIO(image_bytes))

        results = predict(image, topk=3)

        return jsonify({
            "success": True,
            "predictions": results
        })

    except Exception as e:
        return jsonify({"error": f"Terjadi kesalahan saat memproses gambar: {str(e)}"}), 500


@app.route("/health")
def health():
    return jsonify({"status": "ok", "num_classes": len(CLASSES), "device": str(DEVICE)})


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
