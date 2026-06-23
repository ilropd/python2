import pandas as pd


def _validate_path(path: str) -> bool:
    """
    Validate CSV file path and ensure it can be safely loaded.

    This function performs multiple checks:
        - Verifies that input is a string
        - Checks that file extension is .csv
        - Ensures file exists and is readable
        - Ensures file is not empty
        - Ensures file contains valid parsable CSV data
        - Ensures dataset contains at least one data row

    Parameters:
        path (str): Path to the CSV file

    Dependencies:
        - pandas

    Returns:
        bool: True if file is valid and can be loaded,
              False otherwise

    Prints:
        Clear error message describing validation failure
    """

    if not isinstance(path, str):
        print(f"Error: path must be a string; your path <{path}>")
        return False

    if not path.lower().endswith(".csv"):
        print(f"Error: unsupported file format; your path <{path}>")
        return False

    try:
        df = pd.read_csv(path)

    except FileNotFoundError:
        print(f"Error: file not found; your path <{path}>")
        return False

    except pd.errors.EmptyDataError:
        print(f"Error: CSV file is empty; your path <{path}>")
        return False

    except pd.errors.ParserError:
        print(f"Error: corrupted or malformed CSV; your path <{path}>")
        return False

    except Exception as e:
        print(f"Error: {e}")
        return False

    if df.empty:
        print(f"Error: dataset contains no rows; your path <{path}>")
        return False

    return True


def load(path: str) -> pd.DataFrame:
    """
    Load a CSV dataset into a pandas DataFrame.

    This function:
        - Validates the input path using _validate_path
        - Reads the CSV file using pandas
        - Displays dataset dimensions

    Parameters:
        path (str): Path to a valid CSV file

    Dependencies:
        - pandas
        - _validate_path()

    Returns:
        pd.DataFrame or None:
            Loaded dataset if successful,
            None if validation fails
    """

    if not _validate_path(path):
        return None

    df = pd.read_csv(path, sep=',', header=0)

    print(f"Loading dataset of dimensions {df.shape}\n")

    return df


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

    print("Test ---> Good data")
    df = load('life_expectancy_years.csv')

    print(f"{df.head()}\n")

    print("Test ---> Bad data")
    load(2)
    load('wrong_format.txt')
    load('_years.csv')
    load('empty.csv')
    load('broken.csv')
    load('no_row.csv')


if __name__ == "__main__":
    main()
