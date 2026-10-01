import time
from typing import List, Tuple

_SPOT_PRICE_CACHE = {"last_updated": 0.0, "value": []}
_PLACEMENT_SCORE_CACHE = {"last_updated": 0.0, "value": 0.0}
_SPOT_ADVISOR_CACHE = {"last_updated": 0.0, "value": ({}, "")}


def fetch_spot_price_history(instance_type="t2.micro", region="us-east-1"):
    now = time.time()
    if now - _SPOT_PRICE_CACHE["last_updated"] > 60:
        _SPOT_PRICE_CACHE["last_updated"] = now
        _SPOT_PRICE_CACHE["value"] = [0.011, 0.012, 0.013, 0.015, 0.020]
    return _SPOT_PRICE_CACHE["value"], "AWS_API_SUCCESS: mocked spot history"


def fetch_placement_score(instance_types=None, region="us-east-1", force_refresh=False):
    if instance_types is None:
        instance_types = ["t2.micro"]
    now = time.time()
    if force_refresh or now - _PLACEMENT_SCORE_CACHE["last_updated"] > 60:
        _PLACEMENT_SCORE_CACHE["last_updated"] = now
        _PLACEMENT_SCORE_CACHE["value"] = 0.9
    return _PLACEMENT_SCORE_CACHE["value"], "AWS_API_SUCCESS: mocked placement score"


def fetch_interruption_frequency(instance_type="t2.micro", region="us-east-1"):
    if instance_type.startswith("t2"):
        val = 0.12
        bucket = "low"
    else:
        val = 0.35
        bucket = "medium"
    return val, bucket, "AWS_API_SUCCESS: mocked interruption profile"
