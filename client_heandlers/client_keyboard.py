from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

story = ""

client_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Проверка на практике"), KeyboardButton(text="История Проверок")],
    [KeyboardButton(text="READ.ME"), KeyboardButton(text="Теория")],
])

client_theory = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Кто такой Монти Холл"), KeyboardButton(text="Условие задачи")],
    [KeyboardButton(text="Простые объяснения"), KeyboardButton(text="Почему это парадокс")],
    [KeyboardButton(text="Почему это важно"), KeyboardButton(text="Где приминяется")],
    [KeyboardButton(text="Почему люди ошибаются"), KeyboardButton(text="Доп. материалы")],
    [KeyboardButton(text="Смешные случаи"), KeyboardButton(text="🔙Назад")]
])

simple_explanations = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Объяснение 1")],
    [KeyboardButton(text="Объяснение 2")],
    [KeyboardButton(text="Объяснение 3")],
    [KeyboardButton(text="🔙 Назад")]
])

passe = ""

funny_momants_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Тысячи писем"), KeyboardButton(text="Монти не понял")],
    [KeyboardButton(text="Студент математического факультета"), KeyboardButton(text="Один айтишник написал скрипт")],
    [KeyboardButton(text="Девочка в начальной школе"), KeyboardButton(text="Холл как метафора")],
    [KeyboardButton(text="🔙 Назад")]
])


simple_explanation_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Простое объяснение 1")],
    [KeyboardButton(text="Простое объяснение 2")],
    [KeyboardButton(text="Простое объяснение 3")],
    [KeyboardButton(text="🔙 Назад")]
])


additional_materials_btn = InlineKeyboardMarkup(inline_keyboard=[
    [InlineKeyboardButton(text=passe, url=''), InlineKeyboardButton(text=passe, url='')],
    [InlineKeyboardButton(text=passe, url=''), InlineKeyboardButton(text=passe, url='')],
    [InlineKeyboardButton(text=passe, url=''), InlineKeyboardButton(text=passe, url='')],
    [InlineKeyboardButton(text=passe, url=''), InlineKeyboardButton(text=passe, url='')],
    [InlineKeyboardButton(text=passe, url=''), InlineKeyboardButton(text=passe, url='')]
])
