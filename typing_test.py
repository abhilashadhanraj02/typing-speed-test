import random
import time
import csv
import os
from datetime import datetime
from text_samples import EASY_SAMPLES, MEDIUM_SAMPLES, HARD_SAMPLES

def choose_difficulty():
    print("\nChoose difficulty level:")
    print("1. Easy")
    print("2. Medium")
    print("3. Hard")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        return EASY_SAMPLES, "Easy"
    elif choice == "2":
        return MEDIUM_SAMPLES, "Medium"
    elif choice == "3":
        return HARD_SAMPLES, "Hard"
    else:
        print("Invalid choice. Defaulting to Medium.")
        return MEDIUM_SAMPLES, "Medium"

def get_random_text(samples):
    return random.choice(samples)

def calculate_wpm(start_time, end_time, typed_text):
    elapsed_minutes = (end_time - start_time) / 60
    word_count = len(typed_text.split())
    if elapsed_minutes == 0:
        return 0
    return round(word_count / elapsed_minutes)

def calculate_accuracy(original, typed):
    correct_chars = 0
    total_chars = len(original)

    for o_char, t_char in zip(original, typed):
        if o_char == t_char:
            correct_chars += 1

    if total_chars == 0:
        return 0.0

    accuracy = (correct_chars / total_chars) * 100
    return round(accuracy, 2)

def save_typing_history(difficulty, wpm, accuracy, elapsed_time):
    file_name = "typing_history.csv"
    current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(file_name, mode="a", newline="") as file:
        writer = csv.writer(file)

        # If file is empty, write header
        if file.tell() == 0:
            writer.writerow([
                "DateTime",
                "Difficulty",
                "WPM",
                "Accuracy",
                "TimeTaken(seconds)"
            ])

        writer.writerow([
            current_time,
            difficulty,
            wpm,
            accuracy,
            elapsed_time
        ])

def show_typing_history():
    file_name = "typing_history.csv"

    if not os.path.exists(file_name):
        print("\nNo typing history found. Try taking a test first.\n")
        return

    print("\n--- Typing History ---\n")

    with open(file_name, mode="r") as file:
        reader = csv.reader(file)
        for row in reader:
            print(" | ".join(row))

    print()

def show_best_wpm():
    file_name = "typing_history.csv"

    if not os.path.exists(file_name):
        print("\nNo typing history found yet.\n")
        return

    best_wpm = {}

    with open(file_name, mode="r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            difficulty = row["Difficulty"]
            wpm = int(row["WPM"])

            if difficulty not in best_wpm or wpm > best_wpm[difficulty]:
                best_wpm[difficulty] = wpm

    print("\n--- Best WPM by Difficulty ---")
    for difficulty, wpm in best_wpm.items():
        print(f"{difficulty}: {wpm} WPM")
    print()


def main():
    print("\nWelcome to the Python Typing Speed Test!\n")

    samples, difficulty = choose_difficulty()

    input("\nPress Enter to start...")
    test_text = get_random_text(samples)

    print(f"\nDifficulty: {difficulty}")
    print("\nType the following text as fast and accurately as you can:\n")
    print(f"\033[1;34m{test_text}\033[0m\n")

    input("Press Enter when you are ready to start typing...")
    print("\nStart typing below:\n")

    start_time = time.time()
    typed_text = input()
    end_time = time.time()

    wpm = calculate_wpm(start_time, end_time, typed_text)
    accuracy = calculate_accuracy(test_text, typed_text)
    elapsed = round(end_time - start_time, 2)

    save_typing_history(difficulty, wpm, accuracy, elapsed)

    print("\n--- Results ---")
    print(f"Difficulty: {difficulty}")
    print(f"Time taken: {elapsed} seconds")
    print(f"Words per minute (WPM): {wpm}")
    print(f"Accuracy: {accuracy}%")

show_history = input("\nDo you want to view typing history? (y/n): ").lower()

if show_history == "y":
    show_typing_history()

show_best = input("Do you want to see your best WPM? (y/n): ").lower()

if show_best == "y":
    show_best_wpm()

    print("\nThank you for using the Typing Speed Test! Keep practicing!\n")

if __name__ == "__main__":
    main()