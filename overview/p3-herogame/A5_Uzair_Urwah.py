# FILE HEADER
# =========================================================
# ITSS 3311 - Assignment 5: Hero Builder Toolkit
# Student Name: [Urwah Uzair]
# Date: [10/05/2026]
# File: hero_builder.py
#
# Description:
# A menu-driven RPG toolkit: create a hero, roll for damage,
# and level up. No recursion anywhere in this program.
# Uses: functions, parameters, default parameters, return values
# =========================================================
import random
# TODO: Define create_hero with a name parameter and a role
# parameter that defaults to "Warrior"
def create_hero(name, role="Warrior"):
# TODO: return a string like "Zara the Warrior"
    return f"{name} the {role} started playing!"
# TODO: Define roll_damage with a weapon parameter and a bonus
# parameter that defaults to 0
def roll_damage(weapon, bonus=0):
    # TODO: roll a random base damage from 1 to 10
    base = random.randint(1,10)
    # TODO: return the total damage AND a message describing it
    # Example message: "Sword deals 10 + 5 bonus = 15 damage!"
    total = base + bonus
    outcome = f"{weapon} deals {base} + {bonus} = {total} damage"
    return total, outcome

# TODO: Define level_up with a current_level parameter and an
# xp_earned parameter that defaults to 50
def level_up(current_level, xp_earned=50):
    # TODO: figure out how much XP is needed (current_level * 100)
    xp_needed = current_level * 100
    # TODO: if xp_earned is enough, return current_level + 1
    # otherwise, return current_level unchanged
    if xp_earned>=xp_needed:
        return current_level + 1
    else:
        return current_level

# TODO: Loop until the player quits
playing = True
while playing:
    print("1) Create a Hero")
    print("2) Roll for Damage")
    print("3) Level Up")
    print("Q) Quit")
    choice = input("Choose an option: ")
    if choice == "1":
        name = input("What is your name? ")
        ask_role = input("Use default role? (Y/N) ").lower()
        if ask_role == "y":
            print(create_hero(name))
        else:
            role = input("Create your own role: ")
            print(create_hero(name,role))
    # TODO: ask for a name, ask Y/N for default role,
    # call create_hero(), and print the result
    elif choice == "2":
        weapon = input("Type in your weapon: ")
        ask_bonus = input("Do you want the default bonus? (Y/N) ").lower()
        if ask_bonus== "y":
            total, outcome = roll_damage(weapon)
            print(outcome)
        else:
            bonus = int(input("Input the number you want as a bonus: "))
            total, outcome = roll_damage(weapon,bonus)
            print(outcome)
    # TODO: ask for a weapon, ask Y/N for default bonus,
    # call roll_damage(), and print the result
    elif choice == "3":
        current_level = int(input("What is your current level? "))
        ask_level= input("Do you want the default XP gain (50)? (Y/N) ").lower()
        if ask_level == "y":
            new_level = level_up(current_level)
        else:
            xp_earned= int(input("How much xp do you want? "))
            new_level = level_up(current_level,xp_earned)

        if new_level > current_level:
            print(f"Good job! you leveled up to {new_level}")
        else:
            print(f"Unable to level up. Still level {current_level}")
    # TODO: ask for current level, ask Y/N for default XP,
    # call level_up(), and print the result
    elif choice.upper() == "Q":
        print("Farewell, adventurer!")
        playing = False