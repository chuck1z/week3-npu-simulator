import os
import json

TEMPLATE_PLUS = [[0,1,0],[1,1,1],[0,1,0]]
TEMPLATE_X = [[1,0,1],[0,1,0],[1,0,1]]

def parse_row(text):
    values = text.split()
    if len(values) != 3:
        raise ValueError("Enter exactly 3 numbers")
    if any(value not in ("0", "1") for value in values):
        raise ValueError("Enter only 0 or 1")
    return [int(value) for value in values]

def input_grid():
    grid = []
    while len(grid) < 3:
        try:
            grid.append(parse_row(input(f"Row {len(grid) + 1}: ")))
        except ValueError as error:
            print(f" Invalid input: {error}. Please try again.")
    return grid

def validate_grid(grid):
    if not isinstance(grid, list) or len(grid) != 3 or any(not isinstance(row, list) or len(row) != 3 for row in grid):
        raise ValueError("Not a 3x3 array")
    for row in grid:
        for value in row:
            if type(value) is not int or value not in (0, 1):
                raise ValueError("Values must be 0 or 1")

def load_patterns(path):
    with open(path, "r", encoding="utf-8") as file:
        patterns = json.load(file)["patterns"]
    if not isinstance(patterns, list):
        raise ValueError("patterns is not a list")
    return patterns

def save_json(path, data):
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2, ensure_ascii=False)

def mac_score(grid, template):
    score = 0
    for i in range(3):
        for j in range(3):
            score += grid[i][j] * template[i][j]
    return score

def classify(grid):
    score_x = mac_score(grid, TEMPLATE_X)
    score_p = mac_score(grid, TEMPLATE_PLUS)

    if score_p > score_x:
        label = "+"
    elif score_x > score_p:
        label = "X"
    else:
        label = "UNKNOWN"
    return label, {"X": score_x, "+": score_p}

def menu():
    print("=== Mini NPU Simulator ===")
    print()
    print("[Select Mode]")
    print("1. User input (3x3)")
    print("2. Analyze data.json")
    print("0. Exit")
    return input("Select: ").strip()

def mode_user_input():
    print()
    print("Enter the 3x3 array, 3 values per row (0 or 1, separated by spaces)")
    grid = input_grid()

    label, scores = classify(grid)
    print()
    print(f"[MAC score] X={scores['X']}, +={scores['+']}")
    print(f"[Result] {label}")

    save = input("Save to data.json? (y/n): ").strip().lower()
    if save != "y":
        return

    name = ""
    while name == "":
        name = input("Name to save (id): ").strip()

    try:
        patterns = load_patterns("data.json")
    except FileNotFoundError:
        patterns = []
    except (ValueError, KeyError, TypeError):
        print("data.json format is invalid. Not saved.")
        return

    patterns.append({
        "id": name,
        "grid": grid
    })

    save_json("data.json", {"patterns": patterns})
    print(f"Saved to data.json. ({len(patterns)} total)")

def mode_analyze():
    try:
        patterns = load_patterns("data.json")
    except FileNotFoundError:
        print("data.json not found.")
        return
    except (ValueError, KeyError, TypeError):
        print("data.json format is invalid.")
        return

    print()
    print(f"[Analyze data.json] {len(patterns)} arrays")
    results = []
    for pattern in patterns:
        if not isinstance(pattern, dict):
            pattern = {}
        pattern_id = pattern.get("id", "?")

        try:
            validate_grid(pattern.get("grid"))
        except ValueError as error:
            print(f"{pattern_id}: INVALID ({error})")
            results.append({
                "id": pattern_id,
                "label": "INVALID",
                "error": str(error)
            })
            continue

        label, scores = classify(pattern["grid"])
        print(f"{pattern_id}: {label} (X={scores['X']}, +={scores['+']})")
        results.append({
            "id": pattern_id,
            "label": label,
            "scores": scores
        })

    save_json("result.json", {"results": results})
    print("Results saved to result.json.")

def main():
    while True:
        menu_choice = menu()
        if menu_choice == "1":
            mode_user_input()
        elif menu_choice == "2":
            mode_analyze()
        elif menu_choice == "0":
            print("Exiting the program.")
            break
        else:
            print("Please choose 0, 1, or 2.")
        print()

if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
        print("Exiting the program.")
