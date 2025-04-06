import sqlite3 as sq
from create_bot import dp, bot
from aiogram.types import Message
"""
game_id    user_id    win_door    pleyer_choice    open_door    final_choice    win_lose
1          839494     1           2                3            1               Win
"""

def sql_game_start():
    global game_base, game_cur
    game_base = sq.connect('game.db')
    game_cur = game_base.cursor()
    if game_base:
        print('Data base connect success')
    game_base.execute('''CREATE TABLE IF NOT EXISTS game(
  	game_id INTEGER PRIMARY KEY,
    user_id INT, 
    win_door INT, 
    player_choice INT, 
    open_door INT,
    final_choice INT,
    win_lose TEXT
    );''')
    game_base.commit()

async def sql_game_add(state):
    async with state.proxy() as data:
        game_cur.execute('INSERT INTO game VALUES (?, ?, ?, ?, ?, ?, ?)', tuple(data.values()))
        game_base.commit()

async def sql_show_all_result_game(message: Message):
    users_result = game_cur.execute('SELECT win_door, player_choice, open_door, final_choice, win_lose FROM game').fetchall()
    if users_result:
        text = "\n".join([f"Выигрышная дверь: {row[0]}\nВыбор игрока: {row[1]}\nОткрыли дверь: {row[2]}\nФинальный выбор: {row[3]}\n{row[4]}" for row in users_result])
    else:
        text = "База данных пуста."
    await bot.send_message(message.from_user.id, text)

async def sql_show_user_result_game(user_id, message: Message):
    user_result = game_cur.execute('''SELECT win_door, player_choice, open_door, final_choice, win_lose 
                                 FROM game 
                                 WHERE user_id = ?''', (user_id,)).fetchone()
    if user_result:
        text = (f"Ваши результаты:\n"
                f"Выигрышная дверь: {user_result[0]}\n"
                f"Выбор игрока: {user_result[1]}\n"
                f"Открыли дверь: {user_result[2]}\n"
                f"Финальный выбор: {user_result[3]}\n"
                f"{user_result[4]}")
    else:
        text = "Результатов не найдено."
    await bot.send_message(message.from_user.id, text)

async def sql_show_full_game_db(message: Message): #TODO admin only
    show_all_list = game_cur.execute('SELECT * FROM game').fetchall()
    if show_all_list:
        text = "\n\n".join([
            f"""ID: {row[0]}\nUser ID: {row[1]}\n
            Выигрышная дверь: {row[2]}, Выбор игрока: {row[3]}, Открыли дверь: {row[4]}\nФинальный выбор: {row[5]}, {row[6]}"""
            for row in show_all_list
        ])
    else:
        text = "База данных пуста."
    await bot.send_message(message.from_user.id, text)

def sql_insert_game_result(user_id, game_state: dict, win: bool):
    win_lose = "Win" if win else "Lose"
    game_cur.execute(
        'INSERT INTO game (user_id, win_door, player_choice, open_door, final_choice, win_lose) VALUES (?, ?, ?, ?, ?, ?)',
        (
            user_id,
            game_state['win_door'],
            game_state['player_choice'],
            game_state['open_door'],
            game_state['final_choice'],
            win_lose
        )
    )
    game_base.commit()


def clear_table_game():
    game_cur.execute('DELETE FROM game')
    game_base.commit()
    game_base.commit()




