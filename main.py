import wordss 
import game


def play(words: list[str], max_tries: int = 10) -> None:
    word = game.choose_secret_word(words)
    init_state = game.init_state(word, max_tries)
    game.print_status(init_state)
    

    while True:
        prompt_guess = game.prompt_guess() 
        validate_guess = game.validate_guess(prompt_guess,init_state["guessed"])
        if validate_guess[0] == True:
            game.apply_guess(init_state,validate_guess[1])
            game.render_display(init_state)
            game.print_status(init_state)


            is_lost = game.is_lost(init_state)
            if is_lost == True:
                game.print_result(init_state)
                break
            is_won = game.is_won (init_state)
            if is_won == True:
                game.print_result(init_state)
                break
print(play(wordss.words))