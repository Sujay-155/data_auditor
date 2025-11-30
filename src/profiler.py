import pandas as pd

def missing_value_summary(df: pd.DataFrame) -> pd.DataFrame:
    total_rows = len(df)
    summary = []

    for col in df.columns:
        missing_count = df[col].isna().sum()
        missing_percent = (missing_count / total_rows) * 100

        if missing_percent == 0:
            status = "OK"
        elif missing_percent <= 5:
            status = "LOW"
        elif missing_percent <= 20:
            status = "WARNING"
        else:
            status = "CRITICAL"

        summary.append({
            "column": col,
            "missing_count": missing_count,
            "missing_percent": round(missing_percent, 2),
            "status": status
        })

    return pd.DataFrame(summary)
