# install dependencies: pip install pandas openpyxl
import pandas as pd

def clean_excel(file_path):
    df = pd.read_excel(file_path)
    df = df.dropna()
    df.columns = [col.strip().lower().replace(" ", "_") for col in df.columns]
    df.to_excel("cleaned_data.xlsx", index=False)
    print("Plik cleaned_data.xlsx został zapisany!")

clean_excel("data.xlsx")