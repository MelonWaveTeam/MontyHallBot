from aiogram.dispatcher.filters.state import State, StatesGroup

class GameFSM(StatesGroup):
    waiting_for_choice = State()
    waiting_for_switch = State()