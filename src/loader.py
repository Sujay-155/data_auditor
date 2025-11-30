import pandas as pd

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_csv(path)
    return df

def standardize_schema(df: pd.DataFrame) -> pd.DataFrame:
    # Convert PatientId & AppointmentID to string
    df["PatientId"] = df["PatientId"].astype("int64").astype("string")
    df["AppointmentID"] = df["AppointmentID"].astype("int64").astype("string")

    # Parse datetime columns
    df["ScheduledDay"] = pd.to_datetime(df["ScheduledDay"])
    df["AppointmentDay"] = pd.to_datetime(df["AppointmentDay"])

    # Optional: ensure column names are consistent
    df.columns = [c.strip() for c in df.columns]

    return df
