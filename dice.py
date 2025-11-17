import random
import time

HISTORY_FILE = "dice_history.txt"

def roll_die(sides=6):
    return random.randint(1, sides)

def roll_multiple_dice(num_dice, sides):
    return [roll_die(sides) for _ in range(num_dice)]

def roll_advantage(sides):
    """Roll twice, take the higher value."""
    r1 = roll_die(sides)
    r2 = roll_die(sides)
    return max(r1, r2), (r1, r2)

def roll_disadvantage(sides):
    """Roll twice, take the lower value."""
    r1 = roll_die(sides)
    r2 = roll_die(sides)
    return min(r1, r2), (r1, r2)

def save_history(entry):
    with open(HISTORY_FILE, "a") as f:
        f.write(entry + "\n")

def show_history():
    try:
        with open(HISTORY_FILE, "r") as f:
            content = f.read()
            if not content.strip():
                print("\nNo history yet.\n")
            else:
                print("\n=== Dice Roll History ===")
                print(content)
    except FileNotFoundError:
        print("\nNo history found.\n")

def main():
    print("🎲 ADVANCED PYTHON DICE ROLLER 🎲")

    while True:
        print("\nMenu:")
        print("1. Roll a single die")
        print("2. Roll multiple dice")
        print("3. Roll with Advantage")
        print("4. Roll with Disadvantage")
        print("5. Roll until a target number")
        print("6. Show history")
        print("7. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            sides = int(input("How many sides? (e.g. 6): "))
            result = roll_die(sides)
            print(f"\nYou rolled: {result}")
            save_history(f"Single Roll: d{sides} → {result}")

        elif choice == "2":
            num = int(input("How many dice? "))
            sides = int(input("How many sides per die? "))
            rolls = roll_multiple_dice(num, sides)
            print(f"\nResults: {rolls}  Total: {sum(rolls)}")
            save_history(f"Multiple Roll: {num}d{sides} → {rolls} (Total {sum(rolls)})")

        elif choice == "3":
            sides = int(input("How many sides? "))
            result, (r1, r2) = roll_advantage(sides)
            print(f"\nAdvantage Roll: {r1}, {r2} → {result}")
            save_history(f"Advantage Roll: d{sides} → ({r1}, {r2}) → {result}")

        elif choice == "4":
            sides = int(input("How many sides? "))
            result, (r1, r2) = roll_disadvantage(sides)
            print(f"\nDisadvantage Roll: {r1}, {r2} → {result}")
            save_history(f"Disadvantage Roll: d{sides} → ({r1}, {r2}) → {result}")

        elif choice == "5":
            sides = int(input("How many sides? "))
            target = int(input("Target number (e.g. 6): "))

            print("\nRolling until target is reached...\n")
            rolls = 0
            while True:
                rolls += 1
                result = roll_die(sides)
                print(f"Roll {rolls}: {result}")
                time.sleep(0.3)
                if result == target:
                    print("\n🎉 Target reached!")
                    save_history(f"Target Roll: d{sides} → reached {target} in {rolls} rolls")
                    break

        elif choice == "6":
            show_history()

        elif choice == "7":
            print("\nGoodbye!")
            break

        else:
            print("\nInvalid choice.\n")

if __name__ == "__main__":
    main()
