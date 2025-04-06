from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message, InputFile
from create_bot import dp, bot, admin_list
import sqldb
from client_heandlers.client_keyboard import client_menu
from game import game_sql



admin_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Вывести БД игры')],
    [KeyboardButton(text='Вывести БД итераций')],
    [KeyboardButton(text='🔙Назад в клиентскую часть')],
    [KeyboardButton(text='Удалить БД')]
])

delete_db_btn = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Удалить БД игры')],
    [KeyboardButton(text='Удалить БД итераций')],
    [KeyboardButton(text='Отмена')],
])


@dp.message_handler(commands=['admin'])
async def admin(message: Message):
    if message.from_user.id in admin_list:
        await bot.send_message(message.from_user.id, text="admin", reply_markup=admin_menu)
        await message.delete()
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text=='Вывести БД итераций')
async def show_sql_admin(message: Message):
    if message.from_user.id in admin_list:
        await sqldb.sql_show_full_db(message)
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text=='Вывести БД игры')
async def show_game_sql_admin(message: Message):
    if message.from_user.id in admin_list:
        await game_sql.sql_show_full_game_db(message)
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text=='Удалить БД')
async def show_game_sql_admin(message: Message):
    if message.from_user.id in admin_list:
        await bot.send_message(message.from_user.id, text="Удаление БД", reply_markup=delete_db_btn)
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text == "Удалить БД итераций")
async def clear_game_send_kapcha(message: Message):
    if message.from_user.id in admin_list:
        img = f"photo/db.png"
        photo = InputFile(img)
        await bot.send_photo(message.from_user.id, photo=photo, caption="Введите капчу")
    else:
        await message.answer("Не говорите таких вещей, да и доступа к вас нет.")

@dp.message_handler(lambda message: message.text == "Удалить БД игры")
async def clear_game_send_kapcha(message: Message):
    if message.from_user.id in admin_list:
        img = f"photo/game.png"
        photo = InputFile(img)
        await bot.send_photo(message.from_user.id, photo=photo, caption="Введите капчу")
    else:
        await message.answer("Не говорите таких вещей, да и доступа к вас нет.")

@dp.message_handler(lambda message: message.text == "deletegamedb")
async def clear_game_db(message: Message):
    if message.from_user.id in admin_list:
        game_sql.clear_table_game()
        await message.answer("База данных игры очищена.")
    else:
        await message.answer("Не говорите таких вещей, да и доступа к вас нет.")

@dp.message_handler(lambda message: message.text == "deletedatabase")
async def clear_iter_db(message: Message):
    if message.from_user.id in admin_list:
        sqldb.clear_table()
        await message.answer("База данных итераций очищена.")
    else:
        await message.answer("Не говорите таких вещей, да и доступа к вас нет.")

@dp.message_handler(lambda message: message.text=="🔙Назад в клиентскую часть")
async def return_to_client(message: Message):
    await bot.send_message(message.from_user.id, text="Переход в клиентскую часть", reply_markup=client_menu)
    await message.delete()

@dp.message_handler(lambda message: message.text=='Отмена')
async def cencel_delete(message: Message):
    if message.from_user.id in admin_list:
        await bot.send_message(message.from_user.id, text="Отмена", reply_markup=admin_menu)
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")