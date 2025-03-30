from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

story = ""

client_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Проверка на практике"), KeyboardButton(text="История Проверок")],
    [KeyboardButton(text="READ.ME"), KeyboardButton(text="Теория")],
])