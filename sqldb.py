import sqlite3 as sq
from create_bot import dp, bot
from aiogram.types import Message


def sql_start():
    global base, cur
    base = sq.connect('monty.db')
    cur = base.cursor()
    if base:
        print('Data base connect success')
    base.execute('''CREATE TABLE IF NOT EXISTS list(
  	operation_id INT PRIMARY KEY,
    user_id INT, 
    iterr_amount INT, 
    vin VARCHAR(5), 
    lose VARCHAR(5)
    );''')
    base.commit()


async def sql_add(state):
    async with state.proxy() as data:
        cur.execute('INSERT INTO list VALUES (?, ?, ?, ?, ?)', tuple(data.values()))
        base.commit()

async def sql_show_all_result():
    users_result = cur.execute('SELECT iterr_amount AS "Количество иттераций", vin AS "Процент победы", lose AS "Процент поражения" FROM list')

async def sql_show_user_result(user_id, message: Message):
    user_result = cur.execute(f'''SELECT iterr_amount AS "Количество иттераций", vin AS "Процент победы", lose AS "Процент поражения" 
    FROM list
    WHERE user_id = {user_id};''')
    #bot.send_message(message.from_user.id, text="")
    if not user_result:
        bot.send_message(message.from_user.id, text="Пусто")

async def sql_show_full_db(message: Message): #TODO admin only
    show_all_list = cur.execute('SELECT * FROM list;')
    if not show_all_list:
        bot.send_message(message.from_user.id, text="БД пуста")





