import os
import json

import os
import json

TEMPLATE_PLUS = [[0,1,0],[1,1,1],[0,1,0]]
TEMPLATE_X = [[1,0,1],[0,1,0],[1,0,1]]

def load_patterns():
    try:
        with open("data.json", "r") as file:
            patterns = json.load(file)["patterns"]
    except FileNotFoundError:
        print("data.json not found.")
        return []

    return patterns

def save_json_file(file_path, data):
    with open(file_path, 'w') as file:
        json.dump(data, file)

def mac_score(grid, template):
    score = 0
    if len(grid) != 3:
        print("Error: Grid must be 3x3.")
        print("Grid provided:", grid)
        return 0
    if len(template) != 3:
        print("Error: Template must be 3x3.")
        print("Template provided:", template)
        return 0
    for i in range(3):
        for j in range(3):
            score += grid[i][j] * template[i][j]
    return score

def menu():
    print("=== Mini NPU Simulator ===")
    print("[Select Mode]")
    print("1. User input (3x3)")
    print("2. Analyze data.json")
    print("0. Exit")

    choice = input("Enter your choice: ")
    if choice == "0":
        print("Exiting...")
        exit()
    return choice

menu_choice = menu()
if menu_choice == "1":
    print("first row")
    row1 = input()
    print("second row")
    row2 = input()
    print("third row")
    row3 = input()

    input_grid = [
        [int(x) for x in row1.split()],
        [int(x) for x in row2.split()],
        [int(x) for x in row3.split()]
    ]

    

    score_p = mac_score(input_grid, TEMPLATE_PLUS)
    score_x = mac_score(input_grid, TEMPLATE_X)

    if score_p > score_x:
        print("+")
    elif score_x > score_p:
        print("x")
    else:
        print("It's a tie!")

if menu_choice == "2":
    for pattern in load_patterns():
        grid = pattern["grid"]
        score_p = mac_score(grid, TEMPLATE_PLUS)
        score_x = mac_score(grid, TEMPLATE_X)

        if score_p > score_x:
            print(f"Pattern {pattern['id']} is a +")
        elif score_x > score_p:
            print(f"Pattern {pattern['id']} is an x")
        else:
            print(f"Pattern {pattern['id']} is a tie!")
