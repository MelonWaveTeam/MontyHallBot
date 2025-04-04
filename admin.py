from aiogram.types import ReplyKeyboardMarkup, KeyboardButton, Message
from create_bot import dp, bot, admin_list
import sqldb
from client_heandlers.client_keyboard import client_menu


admin_menu = ReplyKeyboardMarkup(keyboard=[
    [KeyboardButton(text='Вывести БД')],
    [KeyboardButton(text='🔙Назад в клиентскую часть')]
])


@dp.message_handler(commands=['admin'])
async def admin(message: Message):
    if message.from_user.id in admin_list:
        await bot.send_message(message.from_user.id, text="admin", reply_markup=admin_menu)
        await message.delete()
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text=='Вывести БД')
async def show_sql_admin(message: Message):
    if message.from_user.id in admin_list:
        await sqldb.sql_show_full_db(message)
    else:
        await bot.send_message(message.from_user.id, text="Не хватает прав доступа")

@dp.message_handler(lambda message: message.text=="🔙Назад в клиентскую часть")
async def return_to_client(message: Message):
    await bot.send_message(message.from_user.id, text="Переход в клиентскую часть", reply_markup=client_menu)
    await message.delete()