import pandas as pd

def rising_temperature(weather: pd.DataFrame) -> pd.DataFrame:
    yesterday = weather.copy()

    # Shift dates by 1 day
    yesterday["recordDate"] = yesterday["recordDate"] + pd.Timedelta(days=1)

    merged = pd.merge(
        weather,
        yesterday,
        on="recordDate",
        suffixes=("", "_prev")
    )

    return merged[merged["temperature"] > merged["temperature_prev"]][["id"]]