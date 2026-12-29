"""LeetCode 511: Game Play Analysis I"""
import pandas as pd


def game_analysis(activity: pd.DataFrame) -> pd.DataFrame:
    results = activity.groupby("player_id")["event_date"].min()
    return results.reset_index(name="first_login")


def game_analysis_transform(activity: pd.DataFrame) -> pd.DataFrame:
    """Second way: write the first login next to every row, then keep one row per player."""
    results = activity.copy()
    results["first_login"] = results.groupby("player_id")["event_date"].transform("min")
    results = results.drop_duplicates(subset="player_id", keep="first")
    return results[["player_id", "first_login"]]


if __name__ == "__main__":
    activity = pd.DataFrame({
        "player_id": [1, 1, 2, 3, 3],
        "event_date": pd.to_datetime(
            ["2016-03-01", "2016-05-02", "2017-06-25", "2016-03-02", "2018-07-03"]
        ),
    })
    print(game_analysis(activity))
