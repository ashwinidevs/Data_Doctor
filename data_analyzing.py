import pandas as pd
def analyze(file):
    df=pd.read_csv(file)
    rows,cols=df.shape
    missing_val = df.isna().sum().to_dict()
    duplicate=df.duplicated().sum()
    data_type = df.dtypes.astype(str).to_dict()

    column_health = df.describe(include="all").to_dict()
   
   

    return {
        "rows": rows,
        "cols": cols,
        "missing_values": missing_val,
        "duplicates": duplicate,
        "data_types": data_type,
        "column_health": column_health
    }
