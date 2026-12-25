import os

import sqlite3

import asyncio

from aiogram import Bot, Dispatcher, types

from aiogram.filters import CommandStart

from aiogram.utils.keyboard import InlineKeyboardBuilder

TOKEN = os.getenv("BOT_TOKEN")

ADMIN_ID = int(os.getenv("ADMIN_ID", "0"))

bot = Bot(token=TOKEN)

dp = Dispatcher()

db = sqlite3.connect("votes.db")

db.execute("""

CREATE TABLE IF NOT EXISTS votes (

    user_id INTEGER PRIMARY KEY,

    candidate TEXT

)

""")

db.commit()

# Nomzodlarni faqat admin boshqaradi

candidates = []

@dp.message(CommandStart())

async def start(message: types.Message):

    kb = InlineKeyboardBuilder()

    for name in candidates:

        kb.button(text=name, callback_data=f"vote:{name}")

    kb.adjust(1)

    await message.answer(

        "🏆 Yilning eng faol Telegram adminini tanlang!",

        reply_markup=kb.as_markup()

    )

@dp.callback_query(lambda c: c.data.startswith("vote:"))

async def vote(call: types.CallbackQuery):

    name = call.data[5:]

    try:

        db.execute(

            "INSERT INTO votes VALUES (?, ?)",

            (call.from_user.id, name)

        )

        db.commit()

        await call.answer("Ovozingiz qabul qilindi!", show_alert=True)

    except sqlite3.IntegrityError:

        await call.answer("Siz avval ovoz bergansiz!", show_alert=True)

@dp.message(CommandStart())

async def admin_start(message: types.Message):

    pass

async def main():

    await dp.start_polling(bot)

if __name__ == "__main__":

    asyncio.run(main())
