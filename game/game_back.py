import random

def start_game():
    win_door = random.randint(1, 3)
    return {
        'win_door': win_door,
        'player_choice': None,
        'open_door': None,
        'final_choice': None
    }

def do_player_choise(game_state, door_choice):
    game_state['player_choice'] = door_choice
    return game_state

def open_door(game_state):
    doors = [1, 2, 3]
    doors.remove(game_state['player_choice'])
    if game_state['win_door'] in doors:
        doors.remove(game_state['win_door'])
    opened = random.choice(doors)
    game_state['open_door'] = opened
    return game_state


def player_final_decision(game_state, switch: bool):
    if switch:
        remaining = [1, 2, 3]
        remaining.remove(game_state['player_choice'])
        remaining.remove(game_state['open_door'])
        game_state['final_choice'] = remaining[0]
    else:
        game_state['final_choice'] = game_state['player_choice']
    return game_state


def check_result(game_state):
    return game_state['final_choice'] == game_state['win_door']
