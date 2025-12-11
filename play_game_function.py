def play_game():
    print("Welcome to CrzyChef.exe!")
    print("Create the best dish you can.\n")

    print("--- New Round ---")
    print("Available ingredients:")

    ingredients = ["tomato", "cheese", "chicken", "garlic", "rice", "onion"]

    for item in ingredients:
        print("-", item)

    # Player chooses ingredients
    choice = input("\nChoose your ingredients (comma-separated): ")
    selected = [x.strip() for x in choice.split(",")]

    # Invalid ingredient check
    for item in selected:
        if item not in ingredients:
            print(f"\nERROR: '{item}' is not a valid ingredient!")
            return None  # main.py will end the game

    return selected
