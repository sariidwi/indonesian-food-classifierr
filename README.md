# 🍛 Indonesian Food Classifier

Aplikasi web interaktif berbasis *Deep Learning* yang memprediksi dan mengklasifikasikan jenis makanan tradisional khas Indonesia dari unggahan foto secara *real-time*.

---

## 📋 Problem Statement & Case Study

* **Situasi:** Indonesia kaya akan keanekaragaman kuliner Nusantara. Namun, masyarakat umum maupun wisatawan sering kali kesulitan mengidentifikasi nama makanan tradisional hanya dari tampilan visual fisiknya.
* **Tantangan:** Makanan Indonesia memiliki variasi visual yang sangat beragam dan terkadang mirip satu sama lain (misalnya Rendang vs Semur). Diperlukan sistem pengenalan *computer vision* yang cepat, akurat, dan ringan tanpa beban infrastruktur yang berat.
* **Solusi:** Membangun antarmuka web berbasis Flask yang terintegrasi dengan model Machine Learning berbasis PyTorch (ResNet50) untuk proses klasifikasi makanan secara instan.

---

## ✨ Features

- 📷 **Upload Gambar / Drag & Drop:** Menerima unggahan foto makanan dalam format JPG, PNG, atau WEBP.
- ⚡ **Real-Time Classification:** Memproses dan mengklasifikasikan gambar secara langsung.
- 🎯 **Top-K Predictions:** Menampilkan hasil prediksi utama beserta skor tingkat keyakinannya (*confidence score*).
- 📱 **Responsive UI:** Antarmuka yang bersih, modern, dan ramah pengguna.

---

## 🛠️ Tech Stack & Tools

* **Front-End:** HTML5, CSS3, JavaScript (Vanilla), Jinja2 Template Engine.
* **Back-End:** Python 3, Flask (RESTful API & Web Server).
* **AI / Machine Learning:** PyTorch, Torchvision, Transfer Learning (ResNet50).
* **Data Processing & Augmentation:** OpenCV, Pillow (PIL), Albumentations.

---

## 📂 Project Structure

```text
indonesian-food-classifierr/
├── model/
│   └── indonesian_food_classifier_final.pth  # Bobot model PyTorch (ResNet50)
├── static/
│   ├── css/
│   │   └── style.css                          # Styling antarmuka web
│   └── uploads/                               # Folder penyimpanan sementara gambar
├── templates/
│   └── index.html                             # Template antarmuka web utama
├── app.py                                     # Server Flask & logika prediksi model
├── Indonesian_Food_Classifier_.ipynb         # Notebook pelatihan/experiments model
├── requirements.txt                           # Daftar dependensi Python
└── README.md                                  # Dokumentasi proyek

## 🚀 How to Run Locally
1. Clone Repository
Bash
git clone [https://github.com/sariidwi/indonesian-food-classifierr.git](https://github.com/sariidwi/indonesian-food-classifierr.git)
cd indonesian-food-classifierr
2. Set Up Virtual Environment (Optional tapi Disarankan)
Bash
python -m venv .venv
source .venv/bin/activate  # Untuk Linux/macOS
# .venv\Scripts\activate   # Untuk 

3. Install Dependencies
Bash
pip install -r requirements.txt
4. Run Application
Bash
python app.py
Akses aplikasi melalui browser di http://127.0.0.1:5000.

🎓 Key Learnings & Impact
Computer Vision & Transfer Learning: Menerapkan teknik fine-tuning pada arsitektur ResNet50 untuk pengenalan pola gambar spesifik makanan Nusantara.

End-to-End Integration: Menghubungkan pipeline model PyTorch (.pth) ke dalam server Flask secara efisien.

Resource Optimization: Mengoptimalkan alur pemrosesan tanpa database permanen demi menjaga performa aplikasi tetap cepat dan responsif.

👨‍💻 Author
Dwi Ramadhaniasari

Aspiring Data Scientist & Machine Learning Engineer Enthusiast

GitHub: @sariidwi


---

### 💡 Cara Memperbaruinya di GitHub / Codespaces:
1. Buka berkas `README.md` di proyek kamu.
2. Hapus teks lama, lalu tempel (*paste*) seluruh teks Markdown di atas.
3. *Commit* dan *Push* perubahan tersebut ke r
