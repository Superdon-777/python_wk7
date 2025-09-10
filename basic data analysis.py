import matplotlib
matplotlib.use('Qt5Agg')  # interactive backend for plots

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from zipfile import ZipFile

sns.set()  # prettier plots

def load_data_from_zip(zip_path, csv_inside):
    try:
        with ZipFile(zip_path) as z:
            with z.open(csv_inside) as f:
                df = pd.read_csv(f)
        df.columns = df.columns.str.strip()
        print("Columns:", list(df.columns))
        print(df.head())
        df.fillna(df.select_dtypes(include=['number']).mean(), inplace=True)
        df.dropna(inplace=True)
        return df
    except FileNotFoundError:
        print("File not found.")
    except Exception as e:
        print("Error loading file:", e)
    return None

def basic_analysis(df, cat_col, num_col):
    print("\nBasic stats:\n", df.describe())
    if cat_col in df.columns and num_col in df.columns:
        print(f"\nMean of {num_col} by {cat_col}:\n", df.groupby(cat_col)[num_col].mean())
    else:
        print(f"Warning: Columns '{cat_col}' or '{num_col}' missing.")

def show_or_save_plot(name=None):
    try:
        plt.show()
    except Exception as e:
        if name:
            plt.savefig(name)
            print(f"Plot saved as {name} due to error: {e}")
        else:
            print(f"Plot could not be shown or saved: {e}")

def create_plots(df, time_col, cat_col, num1, num2):
    if time_col in df.columns and num1 in df.columns:
        plt.figure(figsize=(10,6))
        plt.plot(df[time_col], df[num1], marker='o', linestyle='-')
        plt.title('Line Chart')
        plt.xlabel(time_col)
        plt.ylabel(num1)
        plt.grid(True)
        show_or_save_plot('line_chart.png')
    if cat_col in df.columns and num1 in df.columns:
        plt.figure(figsize=(10,6))
        df.groupby(cat_col)[num1].mean().plot(kind='bar', color='skyblue')
        plt.title(f'Bar Chart: Average {num1} per {cat_col}')
        plt.xlabel(cat_col)
        plt.ylabel(f'Average {num1}')
        show_or_save_plot('bar_chart.png')
    if num1 in df.columns:
        plt.figure(figsize=(10,6))
        sns.histplot(df[num1], kde=True, color='green')
        plt.title(f'Histogram of {num1}')
        plt.xlabel(num1)
        plt.ylabel('Frequency')
        show_or_save_plot('histogram.png')
    if num1 in df.columns and num2 in df.columns:
        plt.figure(figsize=(10,6))
        plt.scatter(df[num1], df[num2], alpha=0.6, color='red')
        plt.title(f'Scatter Plot: {num1} vs {num2}')
        plt.xlabel(num1)
        plt.ylabel(num2)
        plt.grid(True)
        show_or_save_plot('scatter_plot.png')

def main():
    zip_path = input("Enter the path to your zipped CSV file: ").strip()
    csv_name = input("Enter the CSV filename inside the ZIP (e.g. data.csv): ").strip()
    df = load_data_from_zip(zip_path, csv_name)
    if df is None:
        return

    print("\nAvailable columns:", list(df.columns))
    cat_col = input("Enter categorical column name for grouping: ").strip()
    num_col1 = input("Enter numerical column name for analysis/plotting: ").strip()
    num_col2 = input("Enter another numerical column for scatter plot: ").strip()

    basic_analysis(df, cat_col, num_col1)

    # auto-detect time/date column if any
    time_col = None
    for col in df.columns:
        if 'time' in col.lower() or 'date' in col.lower():
            time_col = col
            break

    create_plots(df, time_col, cat_col, num_col1, num_col2)

    print("\nAnalysis and visualization complete.")

if __name__ == '__main__':
    main()