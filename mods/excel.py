from pathlib import Path

def save_dataframe_to_excel(df, output_path: Path):
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_excel(output_path, index=False)
