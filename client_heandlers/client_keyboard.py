from aiogram.types import KeyboardButton, ReplyKeyboardMarkup

story = ""

probability = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="10kk"), KeyboardButton(text="5kk"), KeyboardButton(text="1kk")],
    [KeyboardButton(text="500k"), KeyboardButton(text="100k"), KeyboardButton(text="10k")],
    [KeyboardButton(text="1k"), KeyboardButton(text="500"), KeyboardButton(text="100")]
])