import random

def choose_secret_word(words: list[str]) -> str:
    word = words[random.randint(0,len(words)-1)]
    return word


def init_state(secret: str, max_tries: int) -> dict:

    game_mode = {
        "secret" :secret,
        "display": ["_"] * len(secret),
        "guessed": set(),
        "wrong_guesses":0,
        "max_tries": max_tries
    }
    
    return game_mode

def validate_guess(ch: str, guessed: set[str]) -> tuple[bool, str]:
    if not ch.isalpha():
        print("Please type a specific letter")
        return False, ch

    elif len(ch) > 1:
        print("Please type a single letter")
        return False, ch
    
    elif ch in guessed:
        print("Have you already checked this letter")
        return False, ch
    else:
        print("תקין")
        return True, ch
    


def apply_guess(state: dict, ch: str) -> bool:
    for i in state["secret"]:
        if i == ch:
            state["guessed"].add(ch)
            return True
        else:
            state["wrong_guesses"] +=1
            state["guessed"].add(ch)
            return False
    

def is_won(state: dict) -> bool:
    if "_" not in state["display"]:
        return True
    return False

def is_lost(state: dict) -> bool:
    if state["wrong_guesses"] >= state["max_tries"]:
        return True
    return False

def render_display(state: dict) -> str:
    for i,z in enumerate(state["secret"]):
        for x in (state["guessed"]):
            if x == z:
                state["display"][i] = x
        
    return state["display"] 


def render_summary(state: dict) -> str:
    return state["display"],state["guessed"] 


def prompt_guess() -> str:
    guess = input("נחש אות אחת: ")
    return guess


def print_status(state: dict) -> None:
    print(
        f"""
        display {state["display"]}
        guessed {state["guessed"]}
        wrong_guesses {state["wrong_guesses"]}
        max_tries {state["max_tries"]}
          """)

def print_result(state: dict) -> None:
     if "_" not in state["display"]:
        print(
           f"""
           ניצחת
        secret {state["secret"]}
        display {state["display"]}
        guessed {state["guessed"]}
        wrong_guesses" {state["wrong_guesses"]}
        max_tries {state["max_tries"]}
          """)
     else:
         print(
           f"""
           הפסדת
        secret {state["secret"]}
        display {state["display"]}
        guessed {state["guessed"]}
        wrong_guesses {state["wrong_guesses"]}
        max_tries {state["max_tries"]}
          """)

