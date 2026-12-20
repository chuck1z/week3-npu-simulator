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
        return None
    if len(template) != 3:
        print("Error: Template must be 3x3.")
        print("Template provided:", template)
        return None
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

    if score_p is None or score_x is None:
        print("Invalid input grid. Please enter a 3x3 array")
    elif score_p > score_x:
        print("+")
    elif score_x > score_p:
        print("x")
    else:
        print("unknown pattern")

    print("Save to data.json? (y/n): ")
    save = input().strip().lower()

    if save == "y":
        print("Name to save: ")
        name = input()

        patterns = load_patterns()
        patterns.append({
            "id": name,
            "grid": input_grid
        })

        save_json_file("data.json", {"patterns": patterns})
        print(f"Saved to data.json. ({len(patterns)} total)")

if menu_choice == "2":
    results = []
    for pattern in load_patterns():
        grid = pattern["grid"]
        score_p = mac_score(grid, TEMPLATE_PLUS)
        score_x = mac_score(grid, TEMPLATE_X)

        if score_p is None or score_x is None:
            print(f"Pattern {pattern['id']} is INVALID")
            results.append({
                "id": pattern["id"],
                "label": "INVALID",
                "error": "Not a 3x3 array"
            })
            continue
        if score_p > score_x:
            label = "+"
        elif score_x > score_p:
            label = "x"
        else:
            label = "unknown"

        results.append({
            "id": pattern["id"],
            "label": label,
            "scores": {"X": score_x, "+": score_p}
        })

    save_json_file("result.json", {"results": results})