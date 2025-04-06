from aiogram.types import Message
from client_heandlers.info import *
from create_bot import bot, dp
from client_heandlers import client_keyboard
import sqldb
import game.game_sql as game_sql


@dp.message_handler(commands=["start"])
async def start(message: Message) -> None:
    await bot.send_message(message.from_user.id, text=start_text, reply_markup=client_keyboard.client_menu)
    await message.delete()

#========= sql client ==========
@dp.message_handler(lambda message: message.text=="История Проверок")
async def history_client(message: Message):
    await bot.send_message(message.from_user.id, text="История Проверок", reply_markup=client_keyboard.sql_client_bt)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Посмотреть все результаты игры")
async def show_all_results_game(message: Message):
    await game_sql.sql_show_all_result_game(message)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Посмотреть свои результаты игры")
async def show_user_results_game(message: Message):
    await game_sql.sql_show_user_result_game(user_id=message.from_user.id, message=message)
    await message.delete()
@dp.message_handler(lambda message: message.text=="Посмотреть все результаты итераций")
async def show_all_results(message: Message):
    await sqldb.sql_show_all_result(message)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Посмотреть свои результаты итераций")
async def show_user_results(message: Message):
    await sqldb.sql_show_user_result(user_id=message.from_user.id, message=message)
    await message.delete()

#======= theory ======
@dp.message_handler(commands=['show_id'])
async def teory_client(message: Message):
    await bot.send_message(message.from_user.id, text=message.from_user.id)
    await message.delete()

@dp.message_handler(lambda message: message.text in ("Теория", "🔙 Назад"))
async def teory_client(message: Message):
    await bot.send_message(message.from_user.id, text="Теория", reply_markup=client_keyboard.client_theory)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Кто такой Монти Холл")
async def who_is_monty(message: Message):
    chat_id = message.chat.id
    with open("photo/mh_photo1.webp", "rb") as photo:
        await bot.send_photo(chat_id, photo=photo)
    await bot.send_message(message.from_user.id, text=mh_biography)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Условие задачи")
async def problem_statement(message: Message):
    await bot.send_message(message.from_user.id, text=problem_statemen_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему это парадокс")
async def why_paradox(message: Message):
    await bot.send_message(message.from_user.id, text=why_paradox_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему это важно")
async def why_important(message: Message):
    await bot.send_message(message.from_user.id, text=why_important_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Где приминяется")
async def where_applied(message: Message):
    await bot.send_message(message.from_user.id, text=where_applied_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Почему люди ошибаются")
async def why_are_they_wrong(message: Message):
    await bot.send_message(message.from_user.id, text=why_are_they_wrong_info)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Доп. материалы")
async def additional_materials(message: Message):
    await bot.send_message(message.from_user.id, text="Вот еще материалы, которые могут вам помочь", reply_markup=client_keyboard.additional_materials_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Смешные случаи")
async def funny_moments(message: Message):
    await bot.send_message(message.from_user.id, text="Несколько забавных случаев", reply_markup=client_keyboard.funny_momants_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Простые объяснения")
async def simple_explanation(message: Message):
    await bot.send_message(message.from_user.id, text="Простые объяснения", reply_markup=client_keyboard.simple_explanation_btn)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Простое объяснение 1")
async def simple_explanation_1(message: Message):
    await bot.send_message(message.from_user.id, text=simple_explanation_info1)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Простое объяснение 2")
async def simple_explanation_2(message: Message):
    await bot.send_message(message.from_user.id, text=simple_explanation_info2)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Простое объяснение 3")
async def simple_explanation_3(message: Message):
    chat_id = message.chat.id
    with open("photo/mh_table.png", "rb") as photo:
        await bot.send_photo(chat_id, photo=photo)
    await bot.send_message(message.from_user.id, text=simple_explanation_info3)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Тысячи писем")
async def funny_moments1(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info1)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Монти не понял")
async def funny_moments2(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info2)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Студент математического факультета")
async def funny_moments3(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info3)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Один айтишник написал скрипт")
async def funny_moments4(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info4)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Девочка в начальной школе")
async def funny_moments5(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info5)
    await message.delete()

@dp.message_handler(lambda message: message.text=="Холл как метафора")
async def funny_moments6(message: Message):
    await bot.send_message(message.from_user.id, text=funny_momentsBTN_info6)
    await message.delete()

@dp.message_handler(lambda message: message.text=="🔙Назад")
async def exit_to_main_menu(message: Message):
    await bot.send_message(message.from_user.id, text="Переход в главное меню", reply_markup=client_keyboard.client_menu)
    await message.delete()


