
import sys
import os

# Add the current directory to sys.path to ensure imports work correctly
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.view.console import get_examples

if __name__ == "__main__":
    try:
        menu = get_examples()
        menu.show()
    except Exception as e:
        print(f"Application Error: {e}")
