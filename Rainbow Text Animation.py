import time
import os
import random
from colorama import init 

init()

# Get the message from the user
text = input("Enter a message: ")

# ANSI color codes for various colors
colors = [
    "\033[91m",  # Red
    "\033[92m",  # Green
    "\033[93m",  # Yellow
    "\033[94m",  # Blue
    "\033[95m",  # Magenta
    "\033[96m"   # Cyan
]

# Loop 10 times to create the animation
for _ in range(10):
    # Clear the console screen
    # 'cls' is for Windows, 'clear' is for other operating systems (like macOS/Linux)
    os.system("cls" if os.name == "nt" else "clear")

    # Create the colored text string
    # It assigns a random color to each character in the message
    colored_text = "".join(random.choice(colors) + c for c in text)

    # Print the colored text and reset the color
    print(colored_text + "\033[0m")

    # Pause for a short duration to make the animation visible
    time.sleep(0.2)

# Print a final message after the animation finishes
print("\n✅ Animation finished!")

input()