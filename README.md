# 🏠 Pakistan House Price Predictor

A machine learning system that estimates property prices across five major Pakistani cities: **Islamabad, Lahore, Karachi, Rawalpindi and Faisalabad**.

The trained model is served through a **FastAPI** REST API, and two separate clients use it: an interactive **console application** and a **web interface**. Training, inference and the user interface are kept apart, the way a real product would be built, instead of living in a single notebook.

---

## ✨ Features

- Predicts prices for **Houses, Flats, Penthouses, Farm Houses and Rooms**
- Covers **300+ locations** across 5 cities (e.g. DHA Defence, Bahria Town, F-7, Gulberg, Clifton)
- Compares **Linear Regression** and **Random Forest** and automatically saves the better model
- REST API with input validation through Pydantic
- Console client with step-by-step guided input, range validation and an area guide
- Prices shown in both PKR and **Crore / Lac** format
- Web interface that runs in the browser

---

## 🏗️ Architecture

```
┌──────────────────┐        ┌──────────────────────────┐
│  console_client  │──POST─▶│                          │
└──────────────────┘        │   FastAPI  (app.py)      │
                            │   /predict               │
┌──────────────────┐        │   encode → scale → model │
│   index.html     │──POST─▶│                          │
└──────────────────┘        └──────────────────────────┘
                                         ▲
                                         │ loads
                            model.pkl · scaler.pkl · encoders.pkl
                                         ▲
                                         │ created by
                                  PAKhouseML.py (training)
```

---

## 🛠️ Tech Stack

| Area | Tools |
|---|---|
| Machine Learning | scikit-learn (Random Forest, Linear Regression), pandas, NumPy |
| API | FastAPI, Uvicorn, Pydantic |
| Clients | Python console app (`requests`), HTML/CSS/JavaScript |

---

## 📁 Project Structure

```
├── PAKhouseML.py       # Data cleaning, preprocessing, model training and comparison
├── app.py              # FastAPI server exposing the /predict endpoint
├── console_client.py   # Interactive terminal client
├── index.html          # Web interface
├── PakHousee.csv       # Dataset
└── requirements.txt
```

---

## 🧹 Data Processing

- Removed duplicate rows and missing values
- Filtered outliers: 1–10 bedrooms and bathrooms, prices from PKR 5 lac to 20 crore, area up to 50,000 sq ft
- Label-encoded city, location and property type
- Standardised features with `StandardScaler`
- 80/20 train-test split

---

## 📊 Model Evaluation

Two models are trained on the same 80/20 split and compared using **R² score** and **RMSE**:
- **Linear Regression** as a simple baseline
- **Random Forest Regressor** with 100 trees

The training script prints both scores and automatically saves whichever model performs better, so the API always serves the best model.

---

## 🚀 How to Run

**1. Clone the repository and install the dependencies**
```bash
git clone https://github.com/ahmadcodes104/house-price-prediction.git
cd house-price-prediction
pip install -r requirements.txt
```

**2. Train the model** (creates `model.pkl`, `scaler.pkl` and `encoders.pkl`)
```bash
python PAKhouseML.py
```
> The trained model file is around 200 MB, which is over GitHub's file size limit, so it isn't included in the repo. Training takes a short while and creates it locally.

**3. Start the API**
```bash
python app.py
```
The API runs at `http://127.0.0.1:8000`. Interactive docs are at `http://127.0.0.1:8000/docs`.

**4. Use a client**
- Console: `python console_client.py`
- Web: open `index.html` in your browser

---

## 🔌 API Example

**POST** `/predict`
```json
{
  "property_type": "House",
  "location": "DHA Defence",
  "city": "Lahore",
  "baths": 3,
  "bedrooms": 4,
  "Total_Area": 2722
}
```

**Response**
```json
{
  "status": "success",
  "predicted_price": "45,000,000 PKR",
  "price_numeric": 45000000.0
}
```
*(Example values only.)*

---

## 🔮 Future Improvements

- Try gradient boosting models (XGBoost, LightGBM)
- Use target or one-hot encoding for locations instead of label encoding
- Deploy the API online so the web interface works without running anything locally

---

## 👤 Author

**Ahmad Mustafa Kiani**, BS Artificial Intelligence, Barani Institute of IT
[LinkedIn](https://www.linkedin.com/in/ahmad-mustafa-kiani-5787b9436) · [GitHub](https://github.com/ahmadcodes104)
