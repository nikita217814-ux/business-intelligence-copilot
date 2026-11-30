# Forecast Model Evaluation

**Product Code:** 22423
**Model:** Random Forest Regressor
**Baseline:** Last week's demand (shift 7)

## Results
- **Baseline:** MAE = 27.31, RMSE = 46.52, WAPE = 81.95%
- **ML Model (RF):** MAE = 23.29, RMSE = 38.69, WAPE = 69.37%

## Limitations
- Model is trained on a single product.
- Sparse sales (many days with 0 sales) make forecasting difficult.
- Stockouts and returns are excluded from this dataset.