from telegram import Update, ReplyKeyboardMarkup
from telegram.ext import (
    ApplicationBuilder,
    CommandHandler,
    MessageHandler,
    ContextTypes,
    filters
)

from config import API_TOKEN
import logic


MAIN_KEYBOARD = ReplyKeyboardMarkup(
    [
        ["🏆 Топ 100 фильмов"],
        ["🎲 Случайный фильм"],
        ["⭐ >9", "⭐ >8", "⭐ >7"],
        ["⭐ >6", "⭐ >5", "⭐ >4"],
        ["⭐ >3", "⭐ >2", "⭐ >1"],
    ],
    resize_keyboard=True
)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    print("START WORKED")  # ← для проверки
    await update.message.reply_text(
        "🎬 Привет! Выбери команду 👇",
        reply_markup=MAIN_KEYBOARD
    )


async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    text = update.message.text.strip()

    print(f"RECEIVED: {repr(text)}")  # ← важно для отладки

    if text.startswith("🏆"):
        movies = logic.get_top_100_movies()
        response = "🏆 Топ 100 фильмов:\n\n"

        for i, (title, rating) in enumerate(movies, 1):
            response += f"{i}. {title} — ⭐ {rating}\n"

        await update.message.reply_text(response[:4096])
        return

    if text.startswith("🎲"):
        movie = logic.get_random_movie()
        if movie:
            title, overview, rating = movie
            await update.message.reply_text(
                f"🎬 {title}\n"
                f"⭐ Рейтинг: {rating}\n\n"
                f"{overview or 'Описание отсутствует'}"
            )
        return

    if text.startswith("⭐"):
        min_rating = float(text.replace("⭐", "").replace(">", "").strip())
        movie = logic.get_random_movie(min_rating)

        if movie:
            title, overview, rating = movie
            await update.message.reply_text(
                f"🎬 {title}\n"
                f"⭐ Рейтинг: {rating}\n\n"
                f"{overview or 'Описание отсутствует'}"
            )
        else:
            await update.message.reply_text("Фильм не найден 😢")



def main():
    app = ApplicationBuilder().token(API_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, handle_message)
    )

    print("🤖 Бот запущен")
    app.run_polling()


if __name__ == "__main__":
    main()
