def judge_dish(selected):
    import random
    
    print("\nThe judges are tasting your dish...")

    # Random base score 
    base_score = random.randint(1, 5)

    if "garlic" in selected:
        base_score += 3
    elif "cheese" in selected:
        base_score += 2
    else:
        base_score += 1



    # Judge reactions 
    if base_score <= 4:
        print("Judge: This tastes... questionable.")
    elif base_score <= 7:
        print("Judge: Not bad! You might survive this round.")
    else:
        print("Judge: Incredible! A masterpiece!")

    print("Your Score: " + str(base_score))

    return base_score