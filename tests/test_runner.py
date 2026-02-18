
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from src.view.console import get_examples

def run_tests():
    print("Initializing Menu...")
    menu = get_examples()
    
    print("\n--- Running Example 1 ---")
    # int v; v=2; Print(v)
    try:
        menu.run_command("1")
    except Exception as e:
        print(f"Ex 1 Failed: {e}")
        
    print("\n--- Running Example 2 ---")
    # a=2+3*5; b=a+1; Print(b)
    try:
        menu.run_command("2")
    except Exception as e:
        print(f"Ex 2 Failed: {e}")

    print("\n--- Running Example 3 ---")
    # If Statement
    try:
        menu.run_command("3")
    except Exception as e:
        print(f"Ex 3 Failed: {e}")
        
    print("\n--- Running Example 4 (Fork) ---")
    # Fork
    try:
        menu.run_command("4")
    except Exception as e:
        print(f"Ex 4 Failed: {e}")

if __name__ == "__main__":
    run_tests()
