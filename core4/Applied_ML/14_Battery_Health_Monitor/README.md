# Battery Health Monitor

A web app that estimates how healthy a lithium-ion battery is from a single charging curve. It covers the whole path from raw NASA laboratory data to a tested Flask app in a Docker container.

**Python · pandas · scikit-learn · Flask · REST API · SQLite · pytest · Docker**

![Result page of the app](figures/app_result.png)

## Summary

| | |
|---|---|
| **Problem** | Batteries lose capacity with age. Measuring the capacity directly needs a full, slow discharge. |
| **Idea** | Estimate the health from the charging curve, which is recorded anyway. |
| **Data** | 4 lithium-ion cells from the NASA Prognostics Center of Excellence, 624 usable charging cycles |
| **Model** | Ridge regression with two physically meaningful features |
| **Result** | Mean error of **1.87 percentage points** on batteries the model has never seen |
| **Product** | Web page, JSON API, prediction history, 6 automated tests, Docker image |

## Contents

1. [How it works](#how-it-works)
2. [Data](#data)
3. [Features and the physics behind them](#features-and-the-physics-behind-them)
4. [Evaluation](#evaluation)
5. [Results](#results)
6. [What went wrong first: four rows of bad data](#what-went-wrong-first-four-rows-of-bad-data)
7. [The application](#the-application)
8. [Run it](#run-it)
9. [Rebuild the model](#rebuild-the-model)
10. [Project structure](#project-structure)
11. [Technologies](#technologies)
12. [Limitations](#limitations)
13. [Next steps](#next-steps)

## How it works

```mermaid
flowchart LR
    A[NASA battery data] --> B[Charging curves]
    B --> C[2 features per curve]
    C --> D[Ridge regression]
    D --> E[Saved model]
    F[Uploaded CSV] --> G[Flask app]
    E --> G
    G --> H[Web page]
    G --> I[JSON API]
    G --> J[(SQLite history)]
```

The app does not train anything. It loads the saved model, turns the uploaded curve into the same features and returns the health.

**Health** is the current capacity divided by the rated capacity of 2 Ah:

| Health | Status | Reason |
|---|---|---|
| 80% or more | good | Limit chosen for this project |
| 70% to 80% | ageing | |
| Below 70% | replace | NASA's end-of-life limit: 1.4 Ah, a loss of 30% |

## Data

- **Source:** B. Saha and K. Goebel (2007), *Battery Data Set*, NASA Prognostics Data Repository, NASA Ames Research Center, Moffett Field, CA. See [NASA PCoE Datasets](https://www.nasa.gov/ames/intelligent-systems/pcoe/datasets/), number 5.
- **Download:** the NASA link was not reachable during this project, so `src/download_data.py` uses a [copy on Kaggle](https://www.kaggle.com/datasets/utsavk02/battery-data-set). The number of cycles and the first and last capacity of B0005 were compared with published values.
- **Cells used:** B0005, B0006, B0007 and B0018.
- **Measurements:** voltage, current and temperature over time for every charge. Every discharge also gives the measured capacity.

![Capacity of the four batteries over time](figures/capacity.png)

The capacity falls with use, but not smoothly. The small jumps upwards are known as *capacity regeneration*: a battery recovers a little after a rest.

**Preparation**

1. Match each charge with the discharge that follows it. The charge gives the input, the discharge gives the true health.
2. Calculate the features.
3. Remove charges that are incomplete or did not start with an empty battery. This leaves 624 of 633 rows.

The raw NASA files are not part of this repository. The two files in `examples/` are single charging curves from cell B0005.

## Features and the physics behind them

The cells are charged in two phases: first with constant current until 4.2 V, then with constant voltage while the current falls.

| Feature | Meaning | Correlation with health |
|---|---|---|
| `time_to_4_2V` | Length of the constant-current phase | **0.98** |
| `time_current_falls` | Time from 4.2 V until the current drops to 0.5 A | -0.75 |

![Charging curves of a new and an old battery](figures/charging_curves.png)

An aged cell has less capacity and a higher internal resistance, so its voltage reaches the 4.2 V limit earlier. In the example, the older cell needs about 27 minutes and the newer one about 54 minutes.

Maximum and mean temperature were tested too, but they did not improve the result.

**No information leak:** only charging data is used as input. The capacity is measured during discharge, so discharge data would almost give the answer away.

## Evaluation

The model is tested with **leave-one-battery-out cross-validation**: train on three batteries, test on the fourth, and repeat this for all four.

A random split would put neighbouring cycles of the same battery into both training and test data. The error would look small, but it would say little about a new battery.

## Results

Mean absolute error in percentage points of health. Each battery was unseen when it was tested:

| Model | B0005 | B0006 | B0007 | B0018 | Mean |
|---|---|---|---|---|---|
| Always guess the average | 8.53 | 11.27 | 7.38 | 6.98 | 8.54 |
| Ridge, 4 features | 1.19 | 3.94 | 2.24 | 2.51 | 2.47 |
| Random Forest, 4 features | 1.78 | 3.67 | 1.83 | 1.65 | 2.23 |
| Random Forest, 2 features | 1.70 | 3.62 | 2.05 | 1.54 | 2.23 |
| **Ridge, 2 features (used in the app)** | **1.25** | **3.34** | **1.95** | **0.96** | **1.87** |

For the chosen model, over all 624 test predictions:

| Measure | Value |
|---|---|
| R² | 0.94 |
| Root mean squared error | 2.33 points |
| Predictions within 5 points of the true health | 98% |
| Cycles below 70% health that were recognised as "replace" | 115 of 131 (88%) |
| Cycles at or above 70% that were wrongly marked "replace" | 35 of 493 (7%) |

![True and predicted health for each unseen battery](figures/model_comparison.png)

**Why Ridge and not Random Forest?**

- It has the lowest mean error.
- It is small and easy to explain.
- It can follow the trend outside the training range. A Random Forest cannot: for B0006 its prediction stays at about 65%, while the true health falls to 58%.

**B0006 is the hardest battery.** It starts higher (101%) and falls lower (58%) than the other three. At the same health, it also reaches 4.2 V earlier than they do, so the model estimates its health about 3 points too low.

## What went wrong first: four rows of bad data

In the first version, Ridge had an error of **11.32 points** on B0006, no better than guessing the average (11.36).

The prediction charts showed a sharp drop at cycle 1 of every battery. The first charge of each cell had not started with an empty battery and took only 9 to 12 minutes, although the health was above 90%. The first cleaning rule (at least 500 seconds) let these four rows through.

All other charges take at least 940 seconds, so the limit was raised to 800 seconds:

| Ridge, 4 features | Error on B0006 | Mean error |
|---|---|---|
| With the 4 incomplete charges | 11.32 | 4.57 |
| Without them | **3.94** | **2.47** |

Four of 628 rows caused most of the error. Looking at the predictions per battery revealed it; one average number would have hidden it. The app now also rejects such charges, and a test checks this.

## The application

| Address | Method | What it does |
|---|---|---|
| `/` | GET | Upload page |
| `/check` | POST | Shows health, status and the charging curve |
| `/history` | GET | Lists all earlier results |
| `/api/predict` | POST | Returns the result as JSON |

**Input:** a CSV file with one complete charge and the columns `time` (seconds), `voltage` (V), `current` (A) and `temperature` (°C). Wrong or incomplete files give a clear message.

**API example**

```bash
curl -F "battery_data=@examples/old_battery.csv" http://127.0.0.1:5000/api/predict
```

```json
{"health": 65.0, "status": "replace"}
```

The measured health of this example is 65.2%. It comes from a battery used for training, so it shows how the app works, not how accurate it is.

## Run it

**With Docker**

```bash
docker build -t battery-health .
docker run --rm -p 5000:5000 battery-health
```

Open <http://127.0.0.1:5000> and upload a file from `examples/`.

**Without Docker** (Python 3.12)

```bash
python -m venv venv
venv\Scripts\activate          # Linux and macOS: source venv/bin/activate
pip install -r requirements.txt
python -m flask --app app.app run
```

**Tests**

```bash
pip install pytest
python -m pytest -v
```

The 6 tests check a new battery, an old battery, a wrong file, an incomplete charge, the start page and the API.

## Rebuild the model

The app works with the saved model. To repeat the whole analysis:

```bash
pip install kagglehub
mkdir data
python src/download_data.py          # download the four batteries
python src/load_data.py              # capacity table and chart
python src/features.py               # one row of features per charge
python src/train.py                  # first model against a simple baseline
python src/compare_models.py         # comparison of all models
python src/save_model.py             # train on all batteries and save
python src/plot_charging_curves.py   # new and old battery in one chart
```

## Project structure

```
14_Battery_Health_Monitor/
├── app/
│   ├── app.py                   Flask routes
│   ├── templates/               HTML pages
│   └── static/style.css         Design
├── src/
│   ├── download_data.py         Download the data
│   ├── look_at_battery.py       First look at one battery
│   ├── load_data.py             Capacity table and chart
│   ├── features.py              Charging curve to features
│   ├── train.py                 First model
│   ├── compare_models.py        Model comparison
│   ├── save_model.py            Final model and example files
│   ├── plot_charging_curves.py  Chart: new and old battery
│   ├── predict.py               Prediction used by the app and the API
│   ├── chart.py                 Chart on the result page
│   └── history.py               SQLite history
├── tests/                       6 tests
├── models/model.joblib          Saved model
├── examples/                    Two charging curves to try
├── figures/                     Charts for this README
├── Dockerfile
└── requirements.txt             Pinned versions
```

## Technologies

| Area | Tools |
|---|---|
| Data | pandas, NumPy, SciPy (MATLAB files) |
| Machine learning | scikit-learn: Ridge, Random Forest, pipelines, grouped cross-validation |
| Charts | Matplotlib |
| Web and API | Flask, HTML, CSS, gunicorn |
| Database | SQLite |
| Quality | pytest, pinned versions |
| Delivery | Docker, Git |

## Limitations

- **Small sample:** four cells of one type, tested in a laboratory at room temperature. Other batteries, charging currents or temperatures need new data.
- **Model choice:** the four models were compared on the same four batteries, so the error of the chosen one is probably slightly optimistic.
- **Complete charges only:** the battery must start empty. In daily life, people often charge a half-full battery.
- **Close to the limit:** 16 of the 131 cycles below 70% were not recognised as "replace".
- **Demo, not a safety tool:** the app must not decide alone whether a battery is safe. The history has no user accounts, so all users of one installation see the same list.

## Next steps

- Run the tests automatically with GitHub Actions
- Put a public demo online
- Estimate the remaining number of cycles
- Add more NASA cells with other temperatures and currents
- Show an uncertainty range with each prediction
