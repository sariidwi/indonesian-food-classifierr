# Indonesian Food Classifier 🍲

**Aplikasi Web untuk Mengklasifikasikan Makanan Tradisional Indonesia menggunakan Deep Learning**


## 📋 Problem Statement

Indonesia memiliki ribuan jenis makanan tradisional yang sangat beragam. Namun, banyak orang (terutama generasi muda dan wisatawan) kesulitan mengenali nama dan informasi dari makanan tradisional Indonesia hanya dari melihat foto. Selain itu, dokumentasi digital tentang makanan tradisional Indonesia masih sangat terbatas.

## 🎯 Objectives

- Membangun model Computer Vision yang mampu mengenali makanan tradisional Indonesia dengan akurasi yang baik.
- Mengembangkan aplikasi web interaktif (Streamlit) yang user-friendly sehingga siapa saja bisa mencoba.
- Mempromosikan kekayaan kuliner Indonesia melalui teknologi AI.
- Membuat project portfolio yang menunjukkan kemampuan di bidang **Computer Vision**, **Transfer Learning**, dan **Deployment**.

## ✨ Features

- Upload foto makanan → prediksi kelas makanan secara real-time
- Menampilkan Top 3 prediksi beserta persentase keyakinan
- Informasi singkat tentang makanan (nama, asal daerah, deskripsi)
- Dashboard analisis performa model
- Support gambar dari kamera HP atau galeri

## 🛠️ Technologies Used

- **Programming Language**: Python
- **Deep Learning**: PyTorch + Transfer Learning (EfficientNet / ResNet / MobileNet)
- **Data Processing**: OpenCV, Pillow, Albumentations
- **Web Framework**: Streamlit
- **Visualization**: Matplotlib, Seaborn, Plotly
- **Deployment**: Streamlit Community Cloud / Hugging Face Spaces

## 📊 Dataset

- **Indonesian Food Dataset** (13-35 kelas makanan tradisional)
- Total gambar: ± 5.000+ gambar
- Sumber: Kaggle + augmentasi data

## 🚀 How to Run (Local)

```bash
# 1. Clone repository
git clone https://github.com/sariidwi/indonesian-food-classifierr.git
cd indonesian-food-classifierr

# 2. Install dependencies
pip install -r requirements.txt

# 3. Run aplikasi
streamlit run app.py

📈 Model Results
(Will be updated after training)

Best Model: EfficientNetB3
Accuracy: XX.XX%
Other metrics: Precision, Recall, F1-Score, Confusion Matrix

🎥 Live Demo
Try the Demo Here (Add link after deployment)
🔮 Future Improvements

Expand to 50+ food classes
Add recipe recommendations
Integrate calorie & nutrition estimation
Convert model to lighter version (for mobile)
Add RAG + LLM for more detailed explanations

👨‍💻 Author
Dwi Ramadhaniasari
Aspiring Junior Data Scientist | ML Engineer Enthusiast
