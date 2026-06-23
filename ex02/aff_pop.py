import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def _validate_params(df: pd.DataFrame, country: str,
                     default_country: str = 'Spain') -> bool:
    """
    Validate parameters required for population visualization.

    This function performs multiple checks:
        - Verifies that input is a pandas DataFrame
        - Ensures dataset is not empty
        - Ensures 'country' column exists
        - Verifies that country is a string
        - Ensures country name is not empty
        - Ensures requested country exists in dataset
        - Ensures default comparison country exists in dataset

    Parameters:
        df (pd.DataFrame): Dataset containing population data
        country (str): Country to compare against default_country
        default_country (str): Reference country used for comparison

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

    if not isinstance(country, str):
        print(f"Error: country must be a string; got {type(country)}")
        return False

    if country.strip() == "":
        print("Error: country is empty string")
        return False

    if country not in df['country'].values:
        print(f"Error: no such country in dataset; your country <{country}>")
        return False

    if default_country not in df['country'].values:
        print(f"Error: default country not in dataset; "
              f"default country <{country}>")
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


def aff_pop(df: pd.DataFrame, country: str):
    """
    Display population projections for two countries.

    This function:
        - Validates input parameters using _validate_params()
        - Extracts population data from 1800 to 2050
        - Converts population values into numeric format
        - Plots the population evolution of the selected country
          against a default reference country
        - Configures graph title, axis labels and legend
        - Formats the Y-axis in millions
        - Displays the resulting graph

    Parameters:
        df (pd.DataFrame): Dataset containing population data
        country (str): Country to compare with the default country

    Dependencies:
        - pandas
        - numpy
        - matplotlib.pyplot
        - matplotlib.ticker
        - _validate_params()
        - _converter()

    Returns:
        None
    """

    default_country = 'Belgium'
    min_year = 1800
    max_year = 2050
    interval = 40

    if not _validate_params(df, country, default_country):
        return None

    df = df.set_index("country")

    df = df.loc[:, "1800":"2050"]

    default_series = df.loc[default_country]
    compare_series = df.loc[country]

    default_series = default_series.map(_converter)
    compare_series = compare_series.map(_converter)

    years = default_series.index.astype(int)

    fig, ax = plt.subplots()

    ax.plot(
        years,
        default_series.values,
        color="green",
        label=default_country
    )

    ax.plot(
        years,
        compare_series.values,
        color="blue",
        label=country
    )

    ax.set_title("Population Projections")
    ax.set_xlabel("Year")
    ax.set_xlim(min_year - 10, max_year + 10)
    ax.set_xticks(np.arange(min_year, max_year, interval))

    ax.set_ylabel("Population")
    ax.yaxis.set_major_locator(
        ticker.MultipleLocator(20_000_000)
    )

    ax.yaxis.set_major_formatter(
        ticker.FuncFormatter(
            lambda x, pos: f"{int(x / 1_000_000)}M"
        )
    )

    max_pop = max(
        default_series.max(),
        compare_series.max()
    )

    upper_limit = ((max_pop // 20_000_000) + 1) * 20_000_000

    ax.set_ylim(0, upper_limit)

    ax.legend(loc='lower right')

    plt.show()







