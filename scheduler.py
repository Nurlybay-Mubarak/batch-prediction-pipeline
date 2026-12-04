"""Run the batch prediction job automatically every SCHEDULE_MINUTES minutes.

Usage:
    python scheduler.py              # every 5 minutes (from config.py)
    python scheduler.py --minutes 1  # custom interval, e.g. for a quick demo
Stop with Ctrl+C.
"""
import argparse
import time

import schedule

from batch_predict import log, run_batch
from config import SCHEDULE_MINUTES

parser = argparse.ArgumentParser()
parser.add_argument("--minutes", type=int, default=SCHEDULE_MINUTES, help="interval in minutes")
args = parser.parse_args()


def job():
    try:
        run_batch()
    except Exception:
        pass  # already logged; keep the scheduler alive for the next run


schedule.every(args.minutes).minutes.do(job)
log.info("Scheduler started: batch job runs every %d minute(s). Press Ctrl+C to stop.", args.minutes)

job()  # run once immediately at start
try:
    while True:
        schedule.run_pending()
        time.sleep(1)
except KeyboardInterrupt:
    log.info("Scheduler stopped")
