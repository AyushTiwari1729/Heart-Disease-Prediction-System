# 🫀 Heart Disease Prediction App

A machine learning web application built with Streamlit that predicts the likelihood of heart disease based on a patient's medical attributes. 

This project explores multiple classification algorithms, trains them on clinical data, and deploys the best-performing models into an interactive web interface. Users can input various clinical parameters and evaluate them across four distinct models to get a comprehensive prediction.

## ✨ Features
* **Interactive UI:** Clean, intuitive interface built with Streamlit.
* **Multi-Model Prediction:** Compares results simultaneously across four trained algorithms:
  * Decision Tree
  * Logistic Regression
  * Random Forest
  * Support Vector Machine (SVM)
* **Clinical Inputs:** Accepts 11 key medical parameters including Age, Resting Blood Pressure, Cholesterol, Fasting Blood Sugar, and Resting ECG results.
* **Tabbed Navigation:** Designed to support single predictions, bulk dataset predictions, and model evaluation metrics.

## 📊 Model Performance & Quantitative Metrics

| Model | Accuracy |
| :--- | :--- |
| **Random Forest** | `0.81` |
| **Logistic Regression** | `0.86` |
| **Support Vector Machine** | `0.84` |
| **Decision Tree** | `0.85` |

## 🛠️ Tech Stack
* **Language:** Python
* **Frontend/Framework:** Streamlit
* **Model Training & EDA:** Jupyter Notebook
* **Data Manipulation:** Pandas, NumPy
* **Machine Learning:** Scikit-Learn
* **Model Serialization:** Pickle

## 🚀 How to Run Locally

1. **Clone the repository**
   ```bash
   git clone [https://github.com/your-username/heart-disease-predictor.git](https://github.com/your-username/heart-disease-predictor.git)
   cd heart-disease-predictor
