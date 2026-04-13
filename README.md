# Student Burnout Level Prediction

## Repository Outline

1. P1M2_Fajar_Rachman.ipynb - Notebook utama berisi EDA, feature engineering, modeling, evaluation, dan hyperparameter tuning.
2. P1M2_Fajar_Rachman_inf.ipynb - Notebook untuk model inference menggunakan data baru.
3. P1M2_Fajar_Rachman_conceptual.txt - Jawaban conceptual problems (Bagging, Random Forest vs Boosting, Cross Validation).
4. deployment/ - Folder berisi source code untuk model deployment menggunakan Streamlit.
   - app.py - File utama Streamlit app.
   - prediction.py - Logic untuk load model dan melakukan prediksi.
   - eda.py - Visualisasi ringkas untuk halaman EDA di web app.
   - requirements.txt - Library yang digunakan untuk deployment.
5. url.txt - Berisi URL dataset, model (Google Drive), dan deployment (HuggingFace Space).

---

## Problem Background

Burnout pada mahasiswa menjadi isu yang semakin relevan di era akademik modern. Tekanan akademik, tuntutan performa, gangguan tidur, serta faktor psikologis seperti kecemasan dan depresi berkontribusi terhadap meningkatnya risiko burnout.

Project ini bertujuan untuk membangun model machine learning yang dapat memprediksi tingkat burnout mahasiswa (Low, Medium, High) berdasarkan faktor akademik, psikologis, dan gaya hidup.

Dengan adanya model ini, institusi pendidikan dapat lebih aware terhadap faktor-faktor risiko yang berpotensi meningkatkan burnout, serta mempertimbangkan intervensi yang lebih tepat.

---

## Project Output

Output dari project ini meliputi:

- Model machine learning klasifikasi tingkat burnout.
- Evaluasi performa beberapa algoritma (KNN, SVM, Decision Tree, Random Forest, Boosting).
- Hyperparameter tuning pada model terbaik.
- Web application berbasis Streamlit untuk melakukan prediksi burnout.
- Deployment model ke HuggingFace Spaces.

---

## Data

Dataset yang digunakan:
Student Mental Health and Burnout Dataset  
Sumber: Kaggle

Dataset terdiri dari:
- 150.000 baris data
- 20 kolom
- Campuran fitur numerikal dan kategorikal
- Target variable: `burnout_level` (Low, Medium, High)

Karakteristik data:
- Tidak terdapat missing values.
- Distribusi kelas relatif seimbang.
- Fitur mencakup faktor demografis, akademik, psikologis, dan gaya hidup.

---

## Method

Project ini menggunakan pendekatan Supervised Learning (Classification).

Langkah yang dilakukan:
1. Exploratory Data Analysis (EDA)
2. Feature Engineering (train-test split, encoding, scaling menggunakan Pipeline)
3. Model Training menggunakan:
   - K-Nearest Neighbors (KNN)
   - Support Vector Machine (SVM)
   - Decision Tree
   - Random Forest
   - Gradient Boosting
4. Cross Validation untuk membandingkan performa model
5. Hyperparameter Tuning menggunakan GridSearchCV pada model terbaik
6. Model Inference pada data baru
7. Deployment menggunakan Streamlit

---

## Stacks

- Python
- Pandas
- Scikit-Learn
- Matplotlib
- Seaborn
- Streamlit
- HuggingFace Spaces
- Git & GitHub

---

## Reference

Dataset:
https://www.kaggle.com/datasets/sehaj1104/student-mental-health-and-burnout-dataset

Deployment:
https://huggingface.co/spaces/fajarrachman07/student-burnout-prediction

Scikit-Learn Documentation:
https://scikit-learn.org/

Streamlit Documentation:
https://docs.streamlit.io/

Best Model:
https://drive.google.com/drive/folders/1q-Lpjy8wj-tvkQGZLSerECb6n2X-tsJ9?usp=sharing