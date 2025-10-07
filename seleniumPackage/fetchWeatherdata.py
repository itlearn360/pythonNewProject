import pandas as pd


def extract_top_cities(url):
    # Attempt to read all tables from the webpage
    try:
        tables = pd.read_html(url, header=0)
    except Exception as e:
        print(f"Error reading HTML tables: {e}")
        return None

    # Select the table that contains the list of cities by population
    # This step might need adjustment if the structure of the page changes
    for table in tables:
        # The table of interest has the column 'City' or similar variations
        if 'City' in table.columns:
            cities_table = table
            break
    else:
        print("No suitable table found.")
        return None

    # Extract top 50 cities based on the table structure
    # Assuming the cities are already sorted by population in descending order
    top_50_cities = cities_table.head(50)

    # Print and return the top 50 cities
    print(top_50_cities)
    return top_50_cities


# URL of the Wikipedia page
url = 'https://en.wikipedia.org/wiki/List_of_United_States_cities_by_population'

# Call the function with the URL
top_50_cities = extract_top_cities(url)