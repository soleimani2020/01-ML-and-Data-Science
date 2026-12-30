"""LeetCode 610: Triangle Judgement"""
import numpy as np
import pandas as pd


def triangle_judgement(triangle: pd.DataFrame) -> pd.DataFrame:
    condition = (
        (triangle["x"] + triangle["y"] > triangle["z"]) &
        (triangle["x"] + triangle["z"] > triangle["y"]) &
        (triangle["y"] + triangle["z"] > triangle["x"])
    )
    triangle["triangle"] = np.where(condition, "Yes", "No")
    return triangle


if __name__ == "__main__":
    triangle = pd.DataFrame({"x": [13, 10], "y": [15, 20], "z": [30, 15]})
    print(triangle_judgement(triangle))
