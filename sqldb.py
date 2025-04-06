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

async def sql_show_all_result(message: Message):
    users_result = cur.execute('SELECT iterr_amount, vin, lose FROM list').fetchall()
    if users_result:
        text = "\n".join([f"Итераций: {row[0]}, Побед: {row[1]}%, Поражений: {row[2]}%" for row in users_result])
    else:
        text = "База данных пуста."
    await bot.send_message(message.from_user.id, text)

async def sql_show_user_result(user_id, message: Message):
    user_result = cur.execute('''SELECT iterr_amount, vin, lose 
                                 FROM list 
                                 WHERE user_id = ?''', (user_id,)).fetchone()
    if user_result:
        text = (f"Ваши результаты:\n"
                f"Итераций: {user_result[0]}\n"
                f"Процент побед: {user_result[1]}%\n"
                f"Процент поражений: {user_result[2]}%")
    else:
        text = "Результатов не найдено."
    await bot.send_message(message.from_user.id, text)

async def sql_show_full_db(message: Message): #TODO admin only
    show_all_list = cur.execute('SELECT * FROM list').fetchall()
    if show_all_list:
        text = "\n\n".join([
            f"ID: {row[0]}\nUser ID: {row[1]}\nИтераций: {row[2]}\nПобед: {row[3]}%\nПоражений: {row[4]}%"
            for row in show_all_list
        ])
    else:
        text = "База данных пуста."
    await bot.send_message(message.from_user.id, text)
    base.commit()

def clear_table():
    cur.execute('DELETE FROM list')
    base.commit()




