import pandas as pd

def test_clean_file():
    df = pd.read_csv("data/enrolment_clean.csv")
    assert df.duplicated().sum() == 0
    assert df["program"].str.istitle().all()
    assert df["credits"].dtype.kind == "f"
    assert len(df) > 2900
