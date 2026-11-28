# Wafer Fault Detection: End-to-End ML Pipeline

Classifies semiconductor wafers as **good or faulty** from 590 sensor readings per wafer, packaged as a train-and-predict web service.

## What it does
- **Ingestion:** data stored in MongoDB Atlas, exported to pandas and split 85/15 (`src/components/ingection.py`).
- **Preprocessing:** `'na'` → NaN, constant imputation, `RobustScaler`, then **ADASYN** oversampling of the rare faulty class (`src/components/transform.py`).
- **Model selection:** nine classifiers (logistic regression, SVMs, decision tree, random forest, gradient boosting, XGBoost, LightGBM, k-NN) compared on a validation split by **macro-F1**; the best is saved with its preprocessor (`src/components/trainer.py`).
- **Serving:** Flask app. `GET /train` retrains; `/predict` takes a CSV upload and returns predictions.
- **Delivery:** Dockerfile and a GitHub Actions workflow that builds the image and pushes it to Amazon ECR. The CI lint/test steps are placeholders.

## Run locally
```bash
pip install -r requirements.txt
export MONGODB_URI="mongodb+srv://<user>:<password>@<cluster>/"   # never commit credentials
python upload.py      # one-off: load notebook/wafer.csv into MongoDB
python app.py         # http://localhost:5000/train  and  /predict
```

## Limitations
- The bundled dataset is tiny (100 wafers, 6 faulty), so any single score is noisy; cross-validation would give a fairer comparison.
- Built in 2023 as part of the PW Skills Data Science Masters programme.

**Stack:** Python · pandas · scikit-learn · XGBoost · LightGBM · CatBoost · imbalanced-learn · Flask · MongoDB · Docker · GitHub Actions · AWS ECR
