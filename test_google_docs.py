import requests
from bs4 import BeautifulSoup

def print_grid_from_google_doc(url):
    # Fetch the HTML content from the URL
    response = requests.get(url)
    response.raise_for_status()  # Raise an exception for HTTP errors
    
    # Parse the HTML content
    soup = BeautifulSoup(response.text, 'html.parser')
    
    # Find the table in the document
    table = soup.find('table')
    if table is None:
        print("No table found in the document.")
        return
    
    rows = table.find_all('tr')
    data = []
    
    # Skip the header row and process each data row
    for row in rows[1:]:
        cols = row.find_all('td')
        # print(cols)
        if len(cols) < 3:
            continue
        char = cols[1].text.strip()
        try:
            x = int(cols[0].text.strip())
            y = int(cols[2].text.strip())
        except ValueError:
            continue
        data.append((char, x, y))
    
    if not data:
        print("No data found.")
        return
    
    # Find the maximum x and y to determine grid size
    max_x = max(coord[1] for coord in data)
    max_y = max(coord[2] for coord in data)
    
    # Initialize the grid with spaces
    grid = [[' ' for _ in range(max_x + 1)] for _ in range(max_y + 1)]
    
    # Fill the grid with the characters
    for char, x, y in data:
        grid[y][x] = char
    
    # Print the grid
    for row in grid:
        print(''.join(row))

# Example usage:
url = "https://docs.google.com/document/d/e/2PACX-1vRPzbNQcx5UriHSbZ-9vmsTow_R6RRe7eyAU60xIF9Dlz-vaHiHNO2TKgDi7jy4ZpTpNqM7EvEcfr_p/pub"
print_grid_from_google_doc(url)