# Batch Prediction Pipeline

A batch ML pipeline that simulates a real production system. It reads new data from a database, runs the trained model from Practical Task 6 (Logistic Regression on the **Iris** dataset), writes the predictions back to the database and repeats automatically on a schedule.

## How it works

```
┌──────────────┐   every 5 min   ┌──────────────────┐   load    ┌──────────────┐
│  scheduler   │ ──────────────► │ batch_predict.py │ ◄──────── │ model.joblib │
└──────────────┘                 └────────┬─────────┘           └──────────────┘
                                   read   │   write
                                          ▼
                          ┌───────────────────────────────┐
                          │ SQLite: pipeline.db           │
                          │  • input_data   (features)    │
                          │  • predictions  (results)     │
                          └───────────────────────────────┘
```

Each run predicts only the rows of `input_data` that have **no prediction yet**, so no row is predicted twice and new data is picked up by the next run.

## Database

SQLite (`pipeline.db`), two tables:

**input_data**

| column | type |
|---|---|
| id | INTEGER, primary key |
| sepal_length | REAL |
| sepal_width | REAL |
| petal_length | REAL |
| petal_width | REAL |

**predictions**

| column | type |
|---|---|
| id | INTEGER, primary key = `input_data.id` |
| prediction | TEXT (`setosa` / `versicolor` / `virginica`) |
| prediction_timestamp | TEXT (ISO date-time) |

## Project structure

```
├── config.py          # paths, feature names, schedule interval
├── train.py           # trains the model and saves model.joblib
├── init_db.py         # creates the database and tables, inserts 20 sample rows
├── batch_predict.py   # the batch job: read → load model → predict → write
├── scheduler.py       # runs batch_predict every 5 minutes (Python scheduler)
├── add_new_data.py    # simulates new incoming data
├── show_results.py    # prints input data with predictions
└── requirements.txt
```

## How to run

```bash
pip install -r requirements.txt

python train.py            # 1. train and save the model
python init_db.py          # 2. create the database with 20 rows
python scheduler.py        # 3. start the scheduler (runs now, then every 5 minutes)
```

In a second terminal, while the scheduler is running:

```bash
python add_new_data.py 5   # new data arrives
python show_results.py     # check what has been predicted
```

The next scheduled run predicts the new rows. For a quick demo use a 1-minute interval: `python scheduler.py --minutes 1`.

The batch job can also be run once by hand: `python batch_predict.py`.

## Example run

```
INFO | Scheduler started: batch job runs every 1 minute(s). Press Ctrl+C to stop.
INFO | Batch started
INFO | Read 5 new rows from input_data
INFO | Wrote 5 predictions (ids 21-25)
INFO | Batch started
INFO | Read 3 new rows from input_data
INFO | Wrote 3 predictions (ids 26-28)
```

```
id  sepal_length  sepal_width  petal_length  petal_width  prediction  prediction_timestamp
26           5.6          3.9           1.4          0.2      setosa  2026-12-04T19:56:23
27           7.5          2.9           5.9          1.8   virginica  2026-12-04T19:56:23
28           6.5          3.2           5.5          1.9   virginica  2026-12-04T19:56:23
```

Every run is also written to `batch.log`.

## Alternative scheduling with the operating system

Instead of `scheduler.py`, the job can be scheduled by the OS.

**Linux / macOS (cron), every 5 minutes:**

```
*/5 * * * * cd /path/to/batch-prediction-pipeline && python3 batch_predict.py
```

**Windows (Task Scheduler), every 5 minutes:**

```
schtasks /create /sc minute /mo 5 /tn "IrisBatchPrediction" /tr "python C:\path\to\batch-prediction-pipeline\batch_predict.py"
```
