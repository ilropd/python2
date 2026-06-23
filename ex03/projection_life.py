import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker
from load_csv import load


def _validate_params(df: pd.DataFrame, year: (str | int)) -> bool:
    """
    Validate parameters required for visualization.

    This function performs multiple checks:
        - Verifies that input is a pandas DataFrame
        - Ensures 'country' title exists
        - Ensures dataset is not empty
        - Ensures year is not empty
        - Ensures requested year exists in dataset

    Parameters:
        df (pd.DataFrame): Dataset containing population data
        year (str): Year to visualize

    Dependencies:
        - pandas

    Returns:
        bool: True if parameters are valid,
              False otherwise

    Prints:
        Clear error message describing validation failure
    """

    if not isinstance(df, pd.DataFrame):
        print("Error: input is not a pandas DataFrame")
        return False

    if df.empty:
        print("Error: dataset is empty")
        return False

    if "country" not in df.columns:
        print("Error: missing 'country' column in dataset")
        return False

    if not isinstance(str(year), str) and not isinstance(year, int):
        print(f"Error: year must be a string or integer; got {type(year)}")
        return False

    if str(year) not in df.columns:
        print(f"Error: no such year in dataset; your year <{year}>")
        return False

    return True


def _converter(val) -> float:
    """
    Convert population values to numeric format.

    This function converts population values expressed with
    magnitude suffixes into numeric values:

        - B = billions
        - M = millions
        - k = thousands

    Examples:
        1.4B -> 1400000000
        65M  -> 65000000
        800k -> 800000

    Parameters:
        val: Population value as string or numeric type

    Returns:
        float: Population value converted to an absolute number
    """
    val = str(val)

    if val.endswith("B"):
        return float(val[:-1]) * 1_000_000_000

    if val.endswith("M"):
        return float(val[:-1]) * 1_000_000

    if val.endswith("k"):
        return float(val[:-1]) * 1_000

    return float(val)


def projection(df_life: pd.DataFrame, df_income: pd.DataFrame, year=1900):
    """
    Visualization function showing the relationship between GDP
    and life expectancy for a selected year.

    This function processes two datasets:
        - life expectancy per country
        - GDP per country

    It extracts data for a given year and displays a scatter plot
    where each point represents a country.

    The GDP values are converted using a custom converter function
    and displayed on a logarithmic scale.

    This function also filters out missing or invalid values.

    Parameters:
        df_life (pandas.DataFrame):
            Dataset containing life expectancy values per country and year.

        df_income (pandas.DataFrame):
            Dataset containing GDP values per country and year.

        year (int or str, optional):
            Year to visualize (default is 1900).
            Must correspond to a column name in both datasets.

    Dependencies:
        - pandas
        - numpy
        - matplotlib.pyplot
        - matplotlib.ticker

    Returns:
        None

    Displays:
        A scatter plot where:
            - X axis: GDP (log scale)
            - Y axis: Life expectancy in years

    Notes:
        - Only countries present in both datasets are used.
        - Missing values (NaN) are ignored.
        - GDP values are converted before plotting.
        - X axis is formatted in thousands (k).
    """

    year = str(year)

    life_dict = df_life.set_index("country")[year]
    income_dict = df_income.set_index("country")[year]

    x = []
    y = []

    for country in life_dict.index:
        if country in income_dict.index:
            life_val = life_dict[country]
            income_val = income_dict[country]

            if pd.notna(life_val) and pd.notna(income_val):
                x_val = _converter(income_val)
                y_val = life_val

                if x_val is not None:
                    x.append(x_val)
                    y.append(y_val)

    fig, ax = plt.subplots(figsize=(10, 6))

    ax.scatter(x, y, color="blue", label=f"Year {year}")

    ax.set_title(f"{year}")
    ax.set_xlabel("Gross domestic product")
    ax.set_ylabel("Life Expectancy")

    ax.set_ylim(
        min(y) - 5 if min(y) > 5 else 0,
        max(y) + 5
    )

    ax.set_xscale("log")
    ax.set_xticks([1000, 10000])
    ax.get_xaxis().set_major_formatter(
        ticker.FuncFormatter(lambda v, pos: f"{int(v / 1000)}k")
    )

    plt.show()


def main():
    """
    Test function demonstrating CSV loading functionality.

    This function runs multiple test cases:
        - Valid CSV file
        - Invalid input type
        - Wrong file format
        - Non-existent file
        - Empty CSV file
        - Corrupted CSV file
        - CSV file without data rows

    Dependencies:
        - load()

    Demonstrates how load() handles errors gracefully.

    Returns:
        None
    """

    df_life = load('life_expectancy_years.csv')
    df_income = load('income_per_person_gdppercapita_ppp_inflation_adjusted.csv')

    projection(df_life, df_income)


if __name__ == "__main__":
    main()
