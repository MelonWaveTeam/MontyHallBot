from aiogram.types import KeyboardButton, ReplyKeyboardMarkup


game_start_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Начать')],
    [KeyboardButton(text='🔙Назад')]
])

game_door_choice_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Дверь 1')],
    [KeyboardButton(text='Дверь 2')],
    [KeyboardButton(text='Дверь 3')]
])

game_change_door_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Да')],
    [KeyboardButton(text='Нет')]
])
