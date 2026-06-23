import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker


def _validate_params(df: pd.DataFrame, country: str) -> bool:
    """
    Validate parameters required for life expectancy visualization.

    This function performs multiple checks:
        - Verifies that input is a pandas DataFrame
        - Ensures dataset is not empty
        - Ensures 'country' column exists
        - Verifies that country is a string
        - Ensures country name is not empty
        - Ensures requested country exists in dataset

    Parameters:
        df (pd.DataFrame): Dataset containing life expectancy data
        country (str): Country to display on the graph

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

    return True


def aff_life(df: pd.DataFrame, country: str):
    """
    Display life expectancy projections for a selected country.

    This function:
        - Validates input parameters using _validate_params()
        - Extracts life expectancy data for the selected country
        - Creates a line plot of life expectancy over time
        - Configures graph title, axis labels and tick intervals
        - Displays the resulting graph

    Parameters:
        df (pd.DataFrame): Dataset containing life expectancy data
        country (str): Country to display on the graph

    Dependencies:
        - pandas
        - matplotlib.pyplot
        - matplotlib.ticker
        - _validate_params()

    Returns:
        None
    """

    if not _validate_params(df, country):
        return None

    df = df.set_index("country")
    series = df.loc[country]

    fig, ax = plt.subplots()

    ax.plot(series.index, series.values)

    ax.set_title(f"{country} Life expectancy Projections")
    ax.set_xlabel("Year")
    ax.xaxis.set_major_locator(ticker.MultipleLocator(40))

    ax.set_ylabel("Life expectancy")
    ax.yaxis.set_major_locator(ticker.MultipleLocator(10))

    plt.show()
