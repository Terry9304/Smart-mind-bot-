import asyncio
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.memory import MemoryStorage
from fastapi import FastAPI
from aiogram.types import Update
from config import settings
from handlers.start import router as start_router
from handlers.menu import router as menu_router
from handlers.payments import router as pay_router
bot = Bot(token=settings.BOT_TOKEN, parse_mode='HTML')
dp = Dispatcher(storage=MemoryStorage())
dp.include_router(start_router)
dp.include_router(menu_router)
dp.include_router(pay_router)
app = FastAPI()
@app.get("/")
def root():
    return {"ok": True, "service": "smart-mind-bot"}
@app.post("/webhook")
async def telegram_webhook(update: dict):
    await dp.feed_update(bot, Update.model_validate(update))
    return {"ok": True}
if __name__ == "__main__":
    asyncio.run(dp.start_polling(bot))
