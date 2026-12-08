# Bank customer churn prediction

A machine learning pipeline (scikit-learn) that predicts which bank customers are likely to leave. The project runs inside Docker, so the Python version and library versions are the same on every computer.

## Results

Tuned Random Forest, evaluated on 2,000 unseen customers:

| Recall | Precision | F1 | ROC AUC |
|---|---|---|---|
| 0.67 | 0.58 | 0.62 | 0.862 |

The model catches 275 of the 409 customers who left.

## Files

| File | What it is |
|---|---|
| `Bank_churn_pipeline.ipynb` | The notebook: data, pipeline, model comparison, tuning, evaluation |
| `requirements.txt` | Library versions, pinned for reproducible results |
| `Dockerfile` | Recipe for the image: Python 3.12 + the libraries |
| `docker-compose.yml` | Starts Jupyter Lab with this folder mounted |
| `.dockerignore` | Files Docker should not copy into the image |

## Run it

1. Install Docker Desktop and start it (wait for "Engine running").
2. Open a terminal in this folder and run:

```bash
docker compose up --build
```

3. Open <http://localhost:8888> and run `Bank_churn_pipeline.ipynb`.

Stop with `Ctrl + C`, then `docker compose down`.

## Notes

- The notebook downloads the data from Hugging Face (`An24/Churn_Modelling`), so the container needs internet access the first time.
- `--build` is only needed the first time, or after changing `requirements.txt` or the `Dockerfile`.
- Jupyter runs without a password, so it is only reachable from your own computer (`127.0.0.1`).
