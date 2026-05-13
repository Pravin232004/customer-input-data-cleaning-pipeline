import pandas as pd

from tqdm import tqdm

from src.cleaner import clean_text
from src.config import (
    INPUT_FILE,
    OUTPUT_CSV,
    OUTPUT_EXCEL
)

from src.utils import (
    save_csv,
    save_excel
)


def main():

    print("Loading dataset...")

    df = pd.read_excel(INPUT_FILE)

    tqdm.pandas()

    print("Cleaning comments...")

    df['Cleaned_Comment'] = df['Comment'].progress_apply(clean_text)

    print("Saving outputs...")

    save_csv(df, OUTPUT_CSV)

    save_excel(df, OUTPUT_EXCEL)

    print("Pipeline completed successfully.")


if __name__ == "__main__":

    main()