from play_game_function import play_game
from judge_dish_func import judge_dish

playing = True

while playing:
    selected = play_game()

    # If user entered invalid ingredient, stop game 
    if selected is None:
        print("\nYour dish was so bad it somehow exploded. GAME OVER.")
        break   # (no play again prompt - found this in one of github's tutorial pages)

    # Otherwise judge 
    judge_dish(selected)

    # Ask to play again
    again = input("\nDo you want to play again? (yes/no): ").lower()

    if again != "yes":
        playing = False
        print("\nThanks for playing CrzyChef.exe!")
