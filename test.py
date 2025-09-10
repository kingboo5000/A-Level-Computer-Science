from colorama import init, Fore, Back, Style

# Initialize colorama. This is necessary for Windows.
init(autoreset=True)

# Define your 5-letter word
word = "PYTHON"  # The word can be 5 letters or longer

# If the word is longer than 5 letters, truncate it
display_word = word[:5]

# The grid dimensions (can be adjusted)
grid_size = 5

# Create a grid and fill it with characters
# For this example, we'll put the 5 letters and fill the rest with a placeholder
grid = [[' ' for _ in range(grid_size)] for _ in range(grid_size)]

# Place your 5 letters in the top-left corner
for i in range(len(display_word)):
    grid[0][i] = display_word[i]

# Print the grid with the black background applied to only the letters
for row in grid:
    for char in row:
        if char != ' ':  # Check for your letters or any non-placeholder character
            print(f"{Back.BLACK}{Fore.WHITE}{char}{Style.RESET_ALL} ", end="")
        else:
            print("  ", end="")  # Print two spaces for alignment
    print() # Newline after each row
