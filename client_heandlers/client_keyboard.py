from aiogram.types import KeyboardButton, ReplyKeyboardMarkup
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


client_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Проверка на практике"), KeyboardButton(text="История Проверок")],
    [KeyboardButton(text="Игра"), KeyboardButton(text="Теория")],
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
    [InlineKeyboardButton(text="Логика", url='https://youtu.be/U6Gc1IIa5GM?si=gDiYcdmm2A89MUMT'), InlineKeyboardButton(text="21", url='https://youtu.be/xgENddTR_5s?si=xRH9FwpmDjd9HMcE')],
    [InlineKeyboardButton(text="Разрушители Легенд", url='https://youtu.be/8IUGY6T0x_c?si=lJKRL4Zeu3meOfcd'), InlineKeyboardButton(text="Вики", url='https://ru.m.wikipedia.org/wiki/Парадокс_Монти_Холла')],
    [InlineKeyboardButton(text="Пикабу", url='https://pikabu.ru/story/paradoks_monti_kholla_1169636'), InlineKeyboardButton(text="Мальчик какой-то", url='https://youtu.be/Ecz3mbJrNuE?si=bXuN4xbCZ_TDl_7z')]
])

sql_client_bt = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text="Посмотреть свои результаты игры")],
    [KeyboardButton(text="Посмотреть все результаты игры")],
    [KeyboardButton(text="Посмотреть свои результаты итераций")],
    [KeyboardButton(text="Посмотреть все результаты итераций")],
    [KeyboardButton(text="🔙Назад")]
])


