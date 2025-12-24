import asyncio
import feedparser
from aiogram import Bot

# --- НАСТРОЙКИ ---
BOT_TOKEN = "7959916740:AAGIku1JqjU6KT-qH6osgYyGUrxlHLAi2ko"
CHANNEL_ID = "@demiurge_work"
YOUTUBE_CHANNEL_ID = "UCUNZyP57rzcQvAotUwYxdxA" # ID твоего канала
CHECK_INTERVAL = 300 # Проверка каждые 5 минут

bot = Bot(token=BOT_TOKEN)

def get_latest_video():
    rss_url = f"https://www.youtube.com/feeds/videos.xml?channel_id={YOUTUBE_CHANNEL_ID}"
    feed = feedparser.parse(rss_url)
    
    if feed.entries:
        latest = feed.entries[0]
        return {
            "id": latest.yt_videoid,
            "title": latest.title,
            "link": latest.link,
            "description": latest.summary[:150] # Кусочек описания
        }
    return None

async def main():
    # Файл для хранения ID последнего видео, чтобы не было дублей после перезагрузки
    last_id_file = "last_video_id.txt"
    
    # Читаем ID из файла при старте
    try:
        with open(last_id_file, "r") as f:
            last_posted_id = f.read().strip()
    except FileNotFoundError:
        last_posted_id = ""

    print("Бот запущен...")

    while True:
        video = get_latest_video()
        
        if video and video["id"] != last_posted_id:
            # Формируем сообщение по твоему шаблону
            caption = (
                f"<b>{video['title']}</b>\n\n"
                f"{video['description']}...\n\n"
                f"Смотреть: (Или просто нажать на картинку)\n"
                f"{video['link']}"
            )
            
            try:
                await bot.send_message(CHANNEL_ID, caption, parse_mode="HTML")
                last_posted_id = video["id"]
                
                # Сохраняем новый ID в файл
                with open(last_id_file, "w") as f:
                    f.write(last_posted_id)
                print(f"Пост опубликован: {video['title']}")
            except Exception as e:
                print(f"Ошибка при отправке: {e}")

        await asyncio.sleep(CHECK_INTERVAL)

if __name__ == "__main__":
    asyncio.run(main())
