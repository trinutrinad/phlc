import pandas as pd

sheets = pd.read_excel(
    r"/mnt/d/YANTRA/phlc_project/data/PhmCAT 2025_20250530.xlsx",
    sheet_name=None
)

for name, df in sheets.items():
    fn = f"/mnt/d/YANTRA/phlc_project/data/{name.replace(' ','_')}.csv"
    df.to_csv(fn, index=False)
    print("wrote", fn)
