from aiogram.types import ReplyKeyboardMarkup, KeyboardButton
def main_menu(t):
    return ReplyKeyboardMarkup(keyboard=[
        [KeyboardButton(text=t['btn_smart']), KeyboardButton(text=t['btn_resume'])],
        [KeyboardButton(text=t['btn_insta']), KeyboardButton(text=t['btn_lang'])],
        [KeyboardButton(text=t['btn_pdf'])],
        [KeyboardButton(text=t['btn_pricing']), KeyboardButton(text=t['btn_profile'])]
    ], resize_keyboard=True)
