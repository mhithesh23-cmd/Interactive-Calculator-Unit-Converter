"""Interactive Calculator & Unit Converter - command-line entry point."""
from calculator import run_calculator
from currency_converter import run_currency_converter
from unit_converter import run_unit_converter


def main():
    while True:
        print("\n" + "=" * 44)
        print("  INTERACTIVE CALCULATOR & UNIT CONVERTER")
        print("=" * 44)
        print("1. Arithmetic calculator")
        print("2. Currency converter (live rates)")
        print("3. Unit converter")
        print("4. Exit")

        choice = input("\nEnter your choice (1-4): ").strip()
        if choice == "1":
            run_calculator()
        elif choice == "2":
            run_currency_converter()
        elif choice == "3":
            run_unit_converter()
        elif choice == "4":
            print("Thank you for using the calculator. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 4.")


if __name__ == "__main__":
    main()
