import random
import time
from game_data import game_data
from art import logo, vs
from colorama import Fore, init
import os


init(autoreset=True)


def slow_print(text, delay=0.02):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

def save_score(name, score):
    with open("high_scores.txt", "a") as f:
        f.write(f"{name}: {score}\n")

def get_unused_pair(used, data):
    all_pairs = [(a, b) for a in data for b in data if a != b]
    available = [pair for pair in all_pairs if pair not in used and (pair[1], pair[0]) not in used]
    if not available:
        return None
    chosen = random.choice(available)
    used.append(chosen)
    return chosen

def play_game(player_name):
    score = 0
    used_pairs = []

    while True:
        pair = get_unused_pair(used_pairs, game_data)
        if not pair:
            print("You've seen all combinations! Great memory!")
            break

        a, b = pair
        slow_print(f"\n Option 1: {a['name']} ({a['description']})")
        print(vs)
        slow_print(f" Option 2: {b['name']} ({b['description']})")
        print()

        choice = input("Do you think Option 2 is (h)igher or (l)ower than Option 1? ").lower()

        if choice not in ['h', 'l']:
            print("Invalid input. Type 'h' or 'l'.")
            continue

        if (choice == 'h' and b['value'] > a['value']) or (choice == 'l' and b['value'] < a['value']):
            score += 1
            slow_print(f"✅ Correct! Your score is now {score}.", 0.01)
        else:
            print(f"\n❌ Wrong!")
            print(f"The correct answer was {'higher' if b['value'] > a['value'] else 'lower'}.")
            print(f"\n🎯 Final Score: {score}")
            save_score(player_name, score)

            if score < 5:
                print("💩 You suck at this game mate!")
            elif 5 <= score < 10:
                print("😎 You're a surprising fella! Come back for more!")
            else:
                print("🏆 You are a pro at this game! Well done!")
            break

def main():
    os.system("cls" if os.name == "nt" else "clear")
    slow_print("🎮 Welcome to Higher or Lower!", 0.04)
    print(logo)
    slow_print("\nYou will be given two options. Decide whether the second one is higher or lower.", 0.03)
    print()

    name = input("Enter your name: ")

    while True:
        play_game(name)
        again = input("\n🔁 Play again? (y/n): ").lower()
        if again != 'y':
            slow_print("👋 Thanks for playing! Goodbye.")
            break


main()
