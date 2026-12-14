# AI-Driven Reservoir Production Forecasting

 > live app: https://reservoir--forecast.streamlit.app/

> **Educational project using synthetic data.** The results demonstrate
> a forecasting workflow and are not validated for real-field or
> operational decisions.

## Project Question

Can historical well production data and reservoir indicators be used to
predict the next month's oil production rate for individual wells?

## Dataset

-   Synthetic dataset containing 12 wells over 24 months.
-   288 records in the original dataset.
-   Target: next-month `Oil_rate_STBd` (STB/day).
-   Dates were converted and sorted, and duplicate well-month records
    were checked.
-   Five missing pressure readings were flagged using
    `Pressure_was_missing` and filled using the previous available
    reading for the same well through `Pressure_psi_ffill`.
-   Further data preparation details are documented in the notebooks and
    `data/data_dictionary.csv`.

## Methodology

1.  **Data preparation:** Audited, cleaned and prepared the production
    dataset.
2.  **Feature engineering:** Created next-month oil-rate targets and
    historical production features.
3.  **Baselines:** Established Persistence and Arps decline-curve
    forecasting methods.
4.  **Machine learning:** Trained Linear Regression and Random Forest
    models.
5.  **Evaluation:** Used rolling chronological evaluation over months
    13--24, ensuring that each forecast was based only on information
    available before its target month.
6.  **Success criteria:** Defined before modelling. A machine-learning
    model had to achieve an overall MAE at least 5% lower than both
    baselines and outperform both on at least 8 of the 12 wells.

## Model Results

MAE and RMSE are measured in STB/day. Lower values indicate better
performance.

  Method                          MAE       RMSE   Wells beating both baselines
  ------------------------ ---------- ---------- ------------------------------
  Persistence                   10.44      13.58                      Reference
  **Arps decline curve**     **7.12**   **9.19**                      Reference
  Linear Regression              7.24       9.96                        4 of 12
  Random Forest                  9.50      12.23                        2 of 12

**The machine-learning models did not meet the predefined success
criteria.**

Linear Regression performed 30.6% better than Persistence but 1.8% worse
than Arps. Random Forest performed 9.0% better than Persistence but
33.5% worse than Arps.

The Arps decline curve achieved the lowest overall MAE and was the
best-performing method.

## Additional Feature Experiment

Additional features were tested to investigate whether they could
improve the machine-learning models.

-   Adding water-rate, gas-rate and pressure changes increased Linear
    Regression MAE to 8.04 STB/day, compared with 7.32 STB/day for the
    original feature set in that experiment.
-   Adding a second production-rate lag reduced Linear Regression MAE to
    7.16 STB/day.
-   Neither experiment produced a machine-learning model that
    outperformed the Arps reference MAE of 7.12 STB/day.
-   Random Forest performance remained around 9.2 STB/day.

These were additional experiments using a common training window, so
their scores are separate from the original rolling evaluation results.

## January 2026 Forecast

The project generated a one-month-ahead oil production forecast for all
12 wells using the Arps decline curve, which achieved the lowest overall
backtest MAE.

The forecast is available in:

`data/forecast_next_month.csv`

The estimated 80% ranges are based on historical backtest relative
errors. They are approximate empirical ranges, not guaranteed
statistical prediction intervals.

## Limitations

-   The dataset is synthetic and contains only 12 wells over 24 months.
-   The rolling evaluation covers 12 forecast months per well.
-   The models have not been validated against real reservoir field
    data.
-   Feature importance and correlation results do not establish physical
    causation.
-   Forecast ranges are approximate and should not be interpreted as
    guaranteed outcomes.

The project is intended for learning, experimentation and portfolio
demonstration, not operational reservoir decisions.

## Project Structure

``` text
reservoir-production-forecasting/
│
├── README.md
├── requirements.txt
├── streamlit_app.py
│
├── data/
│   ├── reservoir_analysis_ready.csv
│   ├── reservoir_production_clean.csv
│   ├── data_dictionary.csv
│   ├── predictions.csv
│   ├── model_metrics.csv
│   ├── per_well_mae.csv
│   └── forecast_next_month.csv
│
├── notebooks/
│   ├── 01_main_project_notebook.ipynb
│   └── 02_Modelling_and_Evaluation.ipynb
│
└── figures/
    └── Project charts (if available)
```

## Tools and Technologies

-   Python
-   Google Colab
-   Pandas and NumPy
-   Matplotlib
-   Scikit-learn
-   SciPy
-   Streamlit

## How to Run

To explore the notebooks, open them in Google Colab and run the cells in
order.

To run the interactive application locally:

``` bash
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Future Improvements

-   Test the workflow on a larger real or open reservoir production
    dataset, subject to its licence.
-   Investigate more reliable prediction intervals.
-   Explore a hybrid Arps decline-curve and machine-learning approach.
-   Evaluate the approach across a wider range of production behaviours.

------------------------------------------------------------------------

**Author:** Promise Jeneka

*This project demonstrates the importance of establishing strong
baselines and evaluating machine-learning models honestly rather than
assuming that greater model complexity guarantees better performance.*
