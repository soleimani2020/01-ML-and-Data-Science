import pandas as pd
import pytest

from src.predict import predict


def test_new_battery_is_good():
    curve = pd.read_csv("examples/new_battery.csv")
    result = predict(curve)
    assert result["status"] == "good"


def test_old_battery_must_be_replaced():
    curve = pd.read_csv("examples/old_battery.csv")
    result = predict(curve)
    assert result["status"] == "replace"


def test_wrong_file_gives_error():
    curve = pd.DataFrame({"name": ["Anna", "Ben"]})
    with pytest.raises(ValueError):
        predict(curve)


def test_partial_charge_gives_error():
    curve = pd.read_csv("examples/new_battery.csv")
    second_half = curve[curve["time"] > 2600]
    with pytest.raises(ValueError):
        predict(second_half)
