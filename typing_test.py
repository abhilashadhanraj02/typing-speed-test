import random
import time
from text_samples import SAMPLES

def get_random_text():
    return random.choice(SAMPLES)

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

def main():
    print("\nWelcome to the Python Typing Speed Test!\n")
    input("Press Enter to start...")
    test_text = get_random_text()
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

    print("\n--- Results ---")
    print(f"Time taken: {elapsed} seconds")
    print(f"Words per minute (WPM): {wpm}")
    print(f"Accuracy: {accuracy}%")
    print("\nThank you for using the Typing Speed Test! Keep practicing!\n")

if __name__ == "__main__":
    main()