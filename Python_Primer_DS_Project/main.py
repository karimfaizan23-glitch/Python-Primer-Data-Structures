"""
Data Structures / Python Primer Project
Exercises P1.29 to P1.36

Run: python main.py
No external libraries are required.
"""

from itertools import permutations
from collections import Counter
from decimal import Decimal, InvalidOperation
import random


def p129():
    """Print all permutations of c, a, t, d, o, g exactly once."""
    letters = ["c", "a", "t", "d", "o", "g"]
    print("\nP1.29 - All possible strings")
    for item in permutations(letters):
        print("".join(item))
    print("Total strings:", 720)


def p130():
    """Count repeated divisions by 2 until the value becomes less than 2."""
    print("\nP1.30 - Repeated division by 2")
    try:
        number = int(input("Enter a positive integer greater than 2: "))
        if number <= 2:
            print("Please enter an integer greater than 2.")
            return
        count = 0
        value = number
        while value >= 2:
            value = value / 2
            count += 1
        print("Number of divisions:", count)
        print("Final value:", value)
    except ValueError:
        print("Invalid input. Please enter a whole number.")


def p131():
    """Calculate change using a greedy set of dollar and cent denominations."""
    print("\nP1.31 - Make Change")
    try:
        charged = Decimal(input("Amount charged (e.g. 12.35): "))
        given = Decimal(input("Amount given (e.g. 20.00): "))
        if charged < 0 or given < 0:
            print("Amounts cannot be negative.")
            return
        if given < charged:
            print("The amount given is less than the amount charged.")
            return

        change_cents = int(((given - charged) * 100).quantize(Decimal("1")))
        denominations = [
            (10000, "$100 bill"), (5000, "$50 bill"), (2000, "$20 bill"),
            (1000, "$10 bill"), (500, "$5 bill"), (100, "$1 bill"),
            (25, "25-cent coin"), (10, "10-cent coin"),
            (5, "5-cent coin"), (1, "1-cent coin")
        ]
        print(f"Change: ${change_cents / 100:.2f}")
        total_items = 0
        for value, name in denominations:
            quantity, change_cents = divmod(change_cents, value)
            if quantity:
                print(f"{name}: {quantity}")
                total_items += quantity
        print("Total bills and coins:", total_items)
    except (InvalidOperation, ValueError):
        print("Invalid amount. Example input: 12.35")


def p132():
    """Console calculator that accepts one number/operator per line."""
    print("\nP1.32 - Simple console calculator")
    print("Enter a number, then an operator (+, -, *, /), then another number.")
    print("Type q to quit.")
    result = None
    pending_operator = None

    while True:
        token = input("Input: ").strip()
        if token.lower() == "q":
            break
        if token in {"+", "-", "*", "/"}:
            if result is None or pending_operator is not None:
                print("Enter a number before an operator.")
            else:
                pending_operator = token
                print("Display:", result, pending_operator)
            continue
        try:
            number = float(token)
        except ValueError:
            print("Please enter a valid number or operator.")
            continue

        if result is None:
            result = number
        elif pending_operator:
            if pending_operator == "+":
                result += number
            elif pending_operator == "-":
                result -= number
            elif pending_operator == "*":
                result *= number
            elif pending_operator == "/":
                if number == 0:
                    print("Cannot divide by zero.")
                    pending_operator = None
                    continue
                result /= number
            pending_operator = None
        else:
            result = number
        print("Display:", result)


def p133():
    """Handheld calculator simulation using button-like input."""
    print("\nP1.33 - Handheld calculator")
    print("Buttons: digits, +, -, *, /, =, C (clear), q (quit)")
    display = "0"
    stored_value = None
    operator = None
    start_new_number = True

    while True:
        key = input(f"Screen [{display}] - Press button: ").strip()
        if key.lower() == "q":
            break
        if key.upper() == "C":
            display, stored_value, operator, start_new_number = "0", None, None, True
        elif key in "0123456789" and len(key) == 1:
            if start_new_number or display == "0":
                display = key
            else:
                display += key
            start_new_number = False
        elif key == ".":
            if start_new_number:
                display = "0."
                start_new_number = False
            elif "." not in display:
                display += "."
        elif key in {"+", "-", "*", "/"}:
            try:
                stored_value = float(display)
                operator = key
                start_new_number = True
            except ValueError:
                print("Invalid display.")
        elif key == "=":
            if operator is not None and stored_value is not None:
                current = float(display)
                if operator == "+":
                    answer = stored_value + current
                elif operator == "-":
                    answer = stored_value - current
                elif operator == "*":
                    answer = stored_value * current
                else:
                    if current == 0:
                        print("Cannot divide by zero.")
                        continue
                    answer = stored_value / current
                display = str(round(answer, 10))
                stored_value, operator = None, None
                start_new_number = True
        else:
            print("Unknown button.")
        print("Screen:", display)


def p134():
    """Print a sentence 100 times, with eight deterministic typo variations."""
    print("\nP1.34 - Sentence repetition")
    sentence = "I will never spam my friends again."
    typo_versions = [
        "I wil never spam my friends again.",
        "I will never sp am my friends again.",
        "I will never spam my freinds again.",
        "I will never spam my friend again.",
        "I will never spam my friends agian.",
        "I will never spam my friends again!",
        "I will never spam my friends again",
        "I will never spam my friends agian."
    ]
    typo_positions = {7: 0, 18: 1, 29: 2, 40: 3, 51: 4, 62: 5, 73: 6, 84: 7}
    for number in range(1, 101):
        line = typo_versions[typo_positions[number]] if number in typo_positions else sentence
        print(f"{number}. {line}")


def p135():
    """Run birthday-paradox experiments for group sizes 5 through 100."""
    print("\nP1.35 - Birthday paradox experiment")
    try:
        trials = int(input("Number of experiments for each group size (e.g. 1000): "))
        if trials <= 0:
            print("Trials must be greater than zero.")
            return
    except ValueError:
        print("Please enter a whole number.")
        return

    print("\nPeople | Probability of a shared birthday")
    print("-----------------------------------------")
    for people in range(5, 101, 5):
        matches = 0
        for _ in range(trials):
            birthdays = [random.randint(1, 365) for _ in range(people)]
            if len(set(birthdays)) < people:
                matches += 1
        probability = matches / trials
        print(f"{people:>6} | {probability:.3f}")
    print("Note: Results vary because birthdays are generated randomly.")


def p136():
    """Count the frequency of each word in a line of text."""
    print("\nP1.36 - Word frequency counter")
    sentence = input("Enter words separated by spaces: ")
    words = sentence.lower().split()
    counts = Counter(words)
    if not counts:
        print("No words were entered.")
        return
    print("Word frequencies:")
    for word, count in sorted(counts.items()):
        print(f"{word}: {count}")


def main():
    options = {
        "1": ("P1.29 - Permutations", p129),
        "2": ("P1.30 - Divide by 2", p130),
        "3": ("P1.31 - Make change", p131),
        "4": ("P1.32 - Console calculator", p132),
        "5": ("P1.33 - Handheld calculator", p133),
        "6": ("P1.34 - Sentence repetition", p134),
        "7": ("P1.35 - Birthday paradox", p135),
        "8": ("P1.36 - Word frequency", p136),
    }
    while True:
        print("\n========== PYTHON PRIMER PROJECT ==========")
        for key, (label, _) in options.items():
            print(f"{key}. {label}")
        print("0. Exit")
        choice = input("Choose an exercise: ").strip()
        if choice == "0":
            print("Project closed. Thank you!")
            break
        if choice in options:
            options[choice][1]()
        else:
            print("Invalid choice. Select 0 to 8.")


if __name__ == "__main__":
    main()
